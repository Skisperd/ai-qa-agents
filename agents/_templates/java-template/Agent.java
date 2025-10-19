package com.qa.agents;

import com.google.gson.Gson;
import com.google.gson.JsonObject;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.URI;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * Main Agent class for QA automation
 */
public class Agent {
    private final String model;
    private final String ollamaUrl;
    private final String workspaceDir;
    private final int maxIterations;
    private final ToolExecutor tools;
    private final MemoryManager memory;
    private final List<Message> conversationHistory;
    private final HttpClient httpClient;
    private final Gson gson;

    public Agent(String model, String ollamaUrl, String workspaceDir, int maxIterations) {
        this.model = model != null ? model : "robot-expert";
        this.ollamaUrl = ollamaUrl != null ? ollamaUrl : "http://localhost:11434";
        this.workspaceDir = workspaceDir != null ? workspaceDir : ".";
        this.maxIterations = maxIterations > 0 ? maxIterations : 10;
        this.tools = new ToolExecutor(this.workspaceDir);
        this.memory = new MemoryManager(this.model);
        this.conversationHistory = new ArrayList<>();
        this.httpClient = HttpClient.newHttpClient();
        this.gson = new Gson();
    }

    public Agent() {
        this("robot-expert", "http://localhost:11434", ".", 10);
    }

    /**
     * Build system prompt with tool instructions and memories
     */
    private String buildSystemPrompt() {
        StringBuilder toolsDesc = new StringBuilder();
        for (ToolDefinition tool : tools.getAvailableTools()) {
            toolsDesc.append(String.format("- %s: %s\n  Usage: %s\n",
                    tool.name, tool.description, tool.usage));
        }

        String memoryContext = memory.getMemoriesAsContext();

        return String.format("""
You are an autonomous QA automation agent with the ability to execute actions.
%s

IMPORTANT: You can use tools to interact with the file system and execute commands.

AVAILABLE TOOLS:
%s

HOW TO USE TOOLS:
When you need to use a tool, respond ONLY with a JSON object in this exact format:
{
    "tool": "tool_name",
    "arguments": {
        "arg1": "value1",
        "arg2": "value2"
    },
    "reasoning": "Why you're using this tool"
}

IMPORTANT RULES:
- When using a tool, respond with ONLY the JSON tool call, no other text
- After receiving tool results, analyze them and decide next action
- If task is complete, respond with normal text starting with "DONE:"
- Always explain what you're doing and why

You are currently specialized in: %s
Workspace directory: %s
""", memoryContext, toolsDesc.toString(), model, workspaceDir);
    }

    /**
     * Main chat interface
     */
    public String chat(String userMessage, boolean verbose) throws Exception {
        // Handle memory commands
        if (userMessage.startsWith("#")) {
            return handleMemoryCommand(userMessage);
        }

        conversationHistory.add(new Message("user", userMessage));

        for (int iteration = 0; iteration < maxIterations; iteration++) {
            if (verbose) {
                System.out.println("\n" + "=".repeat(60));
                System.out.println(String.format("Iteration %d/%d", iteration + 1, maxIterations));
                System.out.println("=".repeat(60));
            }

            // Get LLM response
            String response = callOllama();

            if (verbose) {
                String preview = response.length() > 200 ? response.substring(0, 200) + "..." : response;
                System.out.println("\nAgent: " + preview);
            }

            // Check if response is a tool call
            ToolCall toolCall = parseToolCall(response);

            if (toolCall != null) {
                // Execute tool
                if (verbose) {
                    System.out.println(String.format("\n[TOOL] Executing: %s", toolCall.tool));
                    System.out.println(String.format("       Arguments: %s", gson.toJson(toolCall.arguments)));
                    System.out.println(String.format("       Reasoning: %s", toolCall.reasoning));
                }

                ToolResult result = tools.executeTool(toolCall.tool, toolCall.arguments);

                if (verbose) {
                    System.out.println(result.success ? "       [OK] Success" : "       [ERROR] " + result.error);
                }

                // Add to conversation
                conversationHistory.add(new Message("assistant", response));
                conversationHistory.add(new Message("user",
                        String.format("Tool: %s\nResult: %s", toolCall.tool, gson.toJson(result))));

            } else if (response.startsWith("DONE:")) {
                if (verbose) {
                    System.out.println("\n[COMPLETED] Task finished!");
                }
                return response.substring(5).trim();

            } else {
                conversationHistory.add(new Message("assistant", response));
                return response;
            }
        }

        return "[WARNING] Max iterations reached. Task may be incomplete.";
    }

    private String callOllama() throws Exception {
        try {
            List<Message> messages = new ArrayList<>();
            messages.add(new Message("system", buildSystemPrompt()));
            messages.addAll(conversationHistory);

            Map<String, Object> requestBody = new HashMap<>();
            requestBody.put("model", model);
            requestBody.put("messages", messages);
            requestBody.put("stream", false);

            Map<String, Object> options = new HashMap<>();
            options.put("temperature", 0.7);
            options.put("top_p", 0.9);
            requestBody.put("options", options);

            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(ollamaUrl + "/api/chat"))
                    .header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(gson.toJson(requestBody)))
                    .build();

            HttpResponse<String> response = httpClient.send(request,
                    HttpResponse.BodyHandlers.ofString());

            if (response.statusCode() == 200) {
                JsonObject jsonResponse = gson.fromJson(response.body(), JsonObject.class);
                return jsonResponse.getAsJsonObject("message").get("content").getAsString();
            } else {
                return "Error calling Ollama: " + response.statusCode();
            }
        } catch (Exception e) {
            return "Error: " + e.getMessage();
        }
    }

    private ToolCall parseToolCall(String response) {
        try {
            int jsonStart = response.indexOf('{');
            int jsonEnd = response.lastIndexOf('}');

            if (jsonStart >= 0 && jsonEnd > jsonStart) {
                String json = response.substring(jsonStart, jsonEnd + 1);
                ToolCall toolCall = gson.fromJson(json, ToolCall.class);

                if (toolCall.tool != null && toolCall.arguments != null) {
                    return toolCall;
                }
            }
        } catch (Exception e) {
            // Not a valid tool call
        }

        return null;
    }

    private String handleMemoryCommand(String command) {
        // TODO: Implement memory commands (#add memory, #list memories, etc)
        // See Python implementation for reference
        return "Memory commands not yet implemented in Java agent";
    }

    public void resetConversation() {
        conversationHistory.clear();
    }

    // Inner classes
    public static class Message {
        public String role;
        public String content;

        public Message(String role, String content) {
            this.role = role;
            this.content = content;
        }
    }

    public static class ToolCall {
        public String tool;
        public Map<String, Object> arguments;
        public String reasoning;
    }
}
