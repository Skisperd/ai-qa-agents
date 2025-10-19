using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Text.Json;
using System.Threading.Tasks;

namespace QA.Agents
{
    /// <summary>
    /// Main Agent class for QA automation
    /// </summary>
    public class Agent
    {
        private readonly string _model;
        private readonly string _ollamaUrl;
        private readonly string _workspaceDir;
        private readonly int _maxIterations;
        private readonly ToolExecutor _tools;
        private readonly MemoryManager _memory;
        private readonly List<Message> _conversationHistory;
        private readonly HttpClient _httpClient;

        public Agent(
            string model = "robot-expert",
            string ollamaUrl = "http://localhost:11434",
            string workspaceDir = ".",
            int maxIterations = 10)
        {
            _model = model;
            _ollamaUrl = ollamaUrl;
            _workspaceDir = workspaceDir;
            _maxIterations = maxIterations;
            _tools = new ToolExecutor(workspaceDir);
            _memory = new MemoryManager(agentName: model);
            _conversationHistory = new List<Message>();
            _httpClient = new HttpClient();
        }

        /// <summary>
        /// Build system prompt with tool instructions and memories
        /// </summary>
        private string BuildSystemPrompt()
        {
            var toolsDesc = string.Join("\n", _tools.GetAvailableTools()
                .Select(t => $"- {t.Name}: {t.Description}\n  Usage: {t.Usage}"));

            var memoryContext = _memory.GetMemoriesAsContext();

            return $@"You are an autonomous QA automation agent with the ability to execute actions.
{memoryContext}

IMPORTANT: You can use tools to interact with the file system and execute commands.

AVAILABLE TOOLS:
{toolsDesc}

HOW TO USE TOOLS:
When you need to use a tool, respond ONLY with a JSON object in this exact format:
{{
    ""tool"": ""tool_name"",
    ""arguments"": {{
        ""arg1"": ""value1"",
        ""arg2"": ""value2""
    }},
    ""reasoning"": ""Why you're using this tool""
}}

IMPORTANT RULES:
- When using a tool, respond with ONLY the JSON tool call, no other text
- After receiving tool results, analyze them and decide next action
- If task is complete, respond with normal text starting with ""DONE:""
- Always explain what you're doing and why

You are currently specialized in: {_model}
Workspace directory: {_workspaceDir}
";
        }

        /// <summary>
        /// Main chat interface
        /// </summary>
        public async Task<string> ChatAsync(string userMessage, bool verbose = true)
        {
            // Handle memory commands
            if (userMessage.StartsWith("#"))
            {
                return HandleMemoryCommand(userMessage);
            }

            _conversationHistory.Add(new Message { Role = "user", Content = userMessage });

            for (int iteration = 0; iteration < _maxIterations; iteration++)
            {
                if (verbose)
                {
                    Console.WriteLine($"\n{"=".PadRight(60, '=')}");
                    Console.WriteLine($"Iteration {iteration + 1}/{_maxIterations}");
                    Console.WriteLine($"{"=".PadRight(60, '=')}");
                }

                // Get LLM response
                var response = await CallOllamaAsync();

                if (verbose)
                {
                    var preview = response.Length > 200 ? response.Substring(0, 200) + "..." : response;
                    Console.WriteLine($"\nAgent: {preview}");
                }

                // Check if response is a tool call
                var toolCall = ParseToolCall(response);

                if (toolCall != null)
                {
                    // Execute tool
                    if (verbose)
                    {
                        Console.WriteLine($"\n[TOOL] Executing: {toolCall.Tool}");
                        Console.WriteLine($"       Arguments: {JsonSerializer.Serialize(toolCall.Arguments)}");
                        Console.WriteLine($"       Reasoning: {toolCall.Reasoning}");
                    }

                    var result = _tools.ExecuteTool(toolCall.Tool, toolCall.Arguments);

                    if (verbose)
                    {
                        Console.WriteLine(result.Success ? "       [OK] Success" : $"       [ERROR] {result.Error}");
                    }

                    // Add to conversation
                    _conversationHistory.Add(new Message { Role = "assistant", Content = response });
                    _conversationHistory.Add(new Message
                    {
                        Role = "user",
                        Content = $"Tool: {toolCall.Tool}\nResult: {JsonSerializer.Serialize(result)}"
                    });
                }
                else if (response.StartsWith("DONE:"))
                {
                    if (verbose)
                    {
                        Console.WriteLine("\n[COMPLETED] Task finished!");
                    }
                    return response.Substring(5).Trim();
                }
                else
                {
                    _conversationHistory.Add(new Message { Role = "assistant", Content = response });
                    return response;
                }
            }

            return "[WARNING] Max iterations reached. Task may be incomplete.";
        }

        private async Task<string> CallOllamaAsync()
        {
            try
            {
                var messages = new List<Message>
                {
                    new Message { Role = "system", Content = BuildSystemPrompt() }
                };
                messages.AddRange(_conversationHistory);

                var request = new
                {
                    model = _model,
                    messages,
                    stream = false,
                    options = new { temperature = 0.7, top_p = 0.9 }
                };

                var response = await _httpClient.PostAsJsonAsync($"{_ollamaUrl}/api/chat", request);
                response.EnsureSuccessStatusCode();

                var result = await response.Content.ReadFromJsonAsync<OllamaResponse>();
                return result?.Message?.Content ?? "Error: No response";
            }
            catch (Exception ex)
            {
                return $"Error calling Ollama: {ex.Message}";
            }
        }

        private ToolCall ParseToolCall(string response)
        {
            try
            {
                // Try to extract JSON from response
                var jsonStart = response.IndexOf('{');
                var jsonEnd = response.LastIndexOf('}');

                if (jsonStart >= 0 && jsonEnd > jsonStart)
                {
                    var json = response.Substring(jsonStart, jsonEnd - jsonStart + 1);
                    var toolCall = JsonSerializer.Deserialize<ToolCall>(json, new JsonSerializerOptions
                    {
                        PropertyNameCaseInsensitive = true
                    });

                    if (toolCall?.Tool != null && toolCall.Arguments != null)
                    {
                        return toolCall;
                    }
                }
            }
            catch { }

            return null;
        }

        private string HandleMemoryCommand(string command)
        {
            // TODO: Implement memory commands (#add memory, #list memories, etc)
            // See Python implementation for reference
            return "Memory commands not yet implemented in C# agent";
        }

        public void ResetConversation()
        {
            _conversationHistory.Clear();
        }
    }

    public class Message
    {
        public string Role { get; set; }
        public string Content { get; set; }
    }

    public class ToolCall
    {
        public string Tool { get; set; }
        public Dictionary<string, object> Arguments { get; set; }
        public string Reasoning { get; set; }
    }

    public class OllamaResponse
    {
        public Message Message { get; set; }
    }
}
