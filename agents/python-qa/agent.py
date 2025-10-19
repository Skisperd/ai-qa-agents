"""
QA Agent - Autonomous coding agent powered by Ollama
"""

import json
import re
import requests
from typing import Dict, Any, List, Optional
from tools import ToolExecutor
from memory import MemoryManager


class QAAgent:
    """Main agent class that orchestrates LLM + Tools"""

    def __init__(
        self,
        model: str = "robot-expert",
        ollama_url: str = "http://localhost:11434",
        workspace_dir: str = ".",
        max_iterations: int = 10,
        memory_dir: str = None
    ):
        self.model = model
        self.ollama_url = ollama_url
        self.workspace_dir = workspace_dir
        self.max_iterations = max_iterations
        self.tools = ToolExecutor(workspace_dir)
        self.memory = MemoryManager(memory_dir=memory_dir, agent_name=model)
        self.conversation_history = []
        self.system_prompt = self._build_system_prompt()

    def _build_system_prompt(self) -> str:
        """Build the system prompt with tool instructions"""
        tools_desc = "\n".join([
            f"- {tool['name']}: {tool['description']}\n  Usage: {tool['usage']}"
            for tool in self.tools.get_available_tools()
        ])

        # Get memory context
        memory_context = self.memory.get_memories_as_context()

        return f"""You are an autonomous QA automation agent with the ability to execute actions.
{memory_context}

IMPORTANT: You can use tools to interact with the file system and execute commands.

AVAILABLE TOOLS:
{tools_desc}

HOW TO USE TOOLS:
When you need to use a tool, respond ONLY with a JSON object in this exact format:
{{
    "tool": "tool_name",
    "arguments": {{
        "arg1": "value1",
        "arg2": "value2"
    }},
    "reasoning": "Why you're using this tool"
}}

WORKFLOW:
1. User gives you a task
2. Think about what you need to do
3. If you need to read a file, search code, or execute a command, use the appropriate tool
4. Based on the tool result, decide next steps
5. Continue until task is complete
6. Provide a final summary to the user

IMPORTANT RULES:
- When using a tool, respond with ONLY the JSON tool call, no other text
- After receiving tool results, analyze them and decide next action
- If task is complete, respond with normal text starting with "DONE:"
- Always explain what you're doing and why
- For coding tasks: read existing code first, then make changes
- Test your changes when possible

Example interaction:
User: "Add a test for the login function"
You: {{"tool": "read_file", "arguments": {{"file_path": "tests/test_auth.py"}}, "reasoning": "Need to see existing tests first"}}
[Tool executes and returns results]
You: {{"tool": "edit_file", "arguments": {{"file_path": "tests/test_auth.py", "old_text": "...", "new_text": "..."}}, "reasoning": "Adding new test case"}}
[Tool executes]
You: "DONE: Added test_login_success() to tests/test_auth.py. The test covers valid credentials, session creation, and redirect."

You are currently specialized in: {self.model}
Workspace directory: {self.workspace_dir}
"""

    def chat(self, user_message: str, verbose: bool = True) -> str:
        """
        Main chat interface - handles conversation with tool execution

        Args:
            user_message: The user's message
            verbose: Whether to print progress

        Returns:
            Final agent response
        """
        # Handle memory commands
        if user_message.startswith("#"):
            return self._handle_memory_command(user_message)

        self.conversation_history.append({"role": "user", "content": user_message})

        iteration = 0
        while iteration < self.max_iterations:
            iteration += 1

            if verbose:
                print(f"\n{'='*60}")
                print(f"Iteration {iteration}/{self.max_iterations}")
                print(f"{'='*60}")

            # Get LLM response
            response = self._call_ollama()

            if verbose:
                preview = response[:200] if len(response) > 200 else response
                print(f"\nAgent: {preview}...")

            # Check if response is a tool call
            tool_call = self._parse_tool_call(response)

            if tool_call:
                # Execute tool
                if verbose:
                    print(f"\n[TOOL] Executing: {tool_call['tool']}")
                    print(f"       Arguments: {tool_call['arguments']}")
                    print(f"       Reasoning: {tool_call['reasoning']}")

                result = self.tools.execute_tool(
                    tool_call['tool'],
                    **tool_call['arguments']
                )

                if verbose:
                    if result.get('success'):
                        print(f"       [OK] Success")
                    else:
                        print(f"       [ERROR] {result.get('error')}")

                # Add tool result to conversation
                tool_result_msg = f"Tool: {tool_call['tool']}\nResult: {json.dumps(result, indent=2)}"
                self.conversation_history.append({
                    "role": "assistant",
                    "content": response
                })
                self.conversation_history.append({
                    "role": "user",
                    "content": tool_result_msg
                })

            elif response.startswith("DONE:"):
                # Task complete
                if verbose:
                    print(f"\n[COMPLETED] Task finished!")
                return response[5:].strip()

            else:
                # Regular response (asking for clarification or providing info)
                self.conversation_history.append({
                    "role": "assistant",
                    "content": response
                })
                return response

        return "[WARNING] Max iterations reached. Task may be incomplete."

    def _call_ollama(self) -> str:
        """Call Ollama API to get LLM response"""
        try:
            # Build messages with system prompt
            messages = [
                {"role": "system", "content": self.system_prompt}
            ] + self.conversation_history

            response = requests.post(
                f"{self.ollama_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9
                    }
                },
                timeout=120
            )

            if response.status_code == 200:
                data = response.json()
                return data['message']['content']
            else:
                return f"Error calling Ollama: {response.status_code}"

        except requests.exceptions.ConnectionError:
            return "Error: Cannot connect to Ollama. Is it running on http://localhost:11434?"
        except Exception as e:
            return f"Error: {str(e)}"

    def _parse_tool_call(self, response: str) -> Optional[Dict[str, Any]]:
        """
        Parse response to detect tool calls

        Returns:
            Dict with tool, arguments, and reasoning if valid tool call
            None if not a tool call
        """
        # Try to extract JSON from response
        # Look for JSON object pattern
        json_pattern = r'\{[\s\S]*"tool"[\s\S]*"arguments"[\s\S]*\}'
        match = re.search(json_pattern, response)

        if not match:
            return None

        try:
            tool_call = json.loads(match.group(0))

            # Validate structure
            if "tool" in tool_call and "arguments" in tool_call:
                return {
                    "tool": tool_call["tool"],
                    "arguments": tool_call.get("arguments", {}),
                    "reasoning": tool_call.get("reasoning", "")
                }
        except json.JSONDecodeError:
            return None

        return None

    def _handle_memory_command(self, command: str) -> str:
        """
        Handle memory management commands

        Args:
            command: Memory command (e.g., #add memory, #list memories)

        Returns:
            Result message
        """
        command = command.strip()

        # #add memory <content>
        if command.startswith("#add memory "):
            content = command[12:].strip()  # Remove "#add memory "
            result = self.memory.add_memory(content)

            if result["success"]:
                # Rebuild system prompt with new memory
                self.system_prompt = self._build_system_prompt()
                return f"✓ {result['message']}\nMemory will be applied to all future interactions."
            else:
                return f"✗ Error: {result['error']}"

        # #list memories
        elif command == "#list memories" or command == "#memories":
            memories = self.memory.list_memories(active_only=True)

            if not memories:
                return "No memories stored. Use '#add memory <content>' to add one."

            output = f"\n{'='*60}\nSTORED MEMORIES ({len(memories)}):\n{'='*60}\n"
            for mem in memories:
                tags_str = f" [{', '.join(mem['tags'])}]" if mem.get('tags') else ""
                output += f"\n#{mem['id']}: {mem['content']}{tags_str}\n"

            stats = self.memory.get_stats()
            output += f"\n{'='*60}\n"
            output += f"Storage: {stats['storage_location']}\n"
            output += f"Active: {stats['active_memories']} | Total: {stats['total_memories']}\n"

            return output

        # #remove memory <id>
        elif command.startswith("#remove memory "):
            try:
                memory_id = int(command[15:].strip())
                result = self.memory.remove_memory(memory_id)

                if result["success"]:
                    # Rebuild system prompt
                    self.system_prompt = self._build_system_prompt()
                    return f"✓ {result['message']}"
                else:
                    return f"✗ Error: {result['error']}"
            except ValueError:
                return "✗ Error: Invalid memory ID. Use '#remove memory <id>'"

        # #clear memories
        elif command == "#clear memories":
            result = self.memory.clear_all_memories()
            # Rebuild system prompt
            self.system_prompt = self._build_system_prompt()
            return f"✓ {result['message']}"

        # #search memories <query>
        elif command.startswith("#search memories "):
            query = command[17:].strip()
            results = self.memory.search_memories(query)

            if not results:
                return f"No memories found matching '{query}'"

            output = f"\nFound {len(results)} matching memories:\n"
            for mem in results:
                output += f"\n#{mem['id']}: {mem['content']}\n"

            return output

        # #help memories
        elif command == "#help memories" or command == "#help":
            return """
╔══════════════════════════════════════════════════════════════╗
║               MEMORY MANAGEMENT COMMANDS                      ║
╠══════════════════════════════════════════════════════════════╣
║                                                               ║
║  #add memory <content>    - Add a new persistent memory       ║
║     Example: #add memory never use emojis                     ║
║                                                               ║
║  #list memories           - List all stored memories          ║
║  #memories                - Alias for #list memories          ║
║                                                               ║
║  #remove memory <id>      - Remove a specific memory          ║
║     Example: #remove memory 3                                 ║
║                                                               ║
║  #clear memories          - Clear all memories                ║
║                                                               ║
║  #search memories <query> - Search memories by content        ║
║     Example: #search memories emoji                           ║
║                                                               ║
║  #help memories           - Show this help                    ║
║  #help                    - Alias for #help memories          ║
║                                                               ║
╚══════════════════════════════════════════════════════════════╝

Memories are persistent preferences and instructions that the
agent will ALWAYS follow in all future interactions.

Examples of useful memories:
  - #add memory never use emojis in responses
  - #add memory always write tests in pytest format
  - #add memory prefer functional programming style
  - #add memory use tabs instead of spaces for indentation
"""

        else:
            return f"Unknown command: {command}\nUse '#help memories' for available commands."

    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []

    def switch_agent(self, agent_name: str):
        """Switch to a different specialized agent"""
        available_agents = [
            "robot-expert",
            "cypress-expert",
            "api-expert",
            "scenario-generator",
            "qa-reviewer",
            "apidog-playwright-expert"
        ]

        if agent_name in available_agents:
            self.model = agent_name
            self.system_prompt = self._build_system_prompt()
            self.reset_conversation()
            return f"Switched to {agent_name}"
        else:
            return f"Agent not found. Available: {', '.join(available_agents)}"

    def get_status(self) -> Dict[str, Any]:
        """Get current agent status"""
        return {
            "model": self.model,
            "workspace": self.workspace_dir,
            "conversation_length": len(self.conversation_history),
            "commands_executed": len(self.tools.command_history)
        }
