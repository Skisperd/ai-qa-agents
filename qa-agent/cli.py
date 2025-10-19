"""
Interactive CLI for QA Agent
"""

import sys
import os
from pathlib import Path
from agent import QAAgent
import argparse


class Colors:
    """ANSI color codes"""
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_banner():
    """Print welcome banner"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║         🤖  QA AUTONOMOUS AGENT  🤖                      ║
║                                                           ║
║         Powered by Ollama + Local AI Models              ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}
"""
    print(banner)


def print_help():
    """Print available commands"""
    help_text = f"""
{Colors.YELLOW}{Colors.BOLD}Available Commands:{Colors.END}

  {Colors.GREEN}/help{Colors.END}          - Show this help message
  {Colors.GREEN}/agents{Colors.END}        - List available specialized agents
  {Colors.GREEN}/switch <name>{Colors.END} - Switch to a different agent
  {Colors.GREEN}/status{Colors.END}        - Show current agent status
  {Colors.GREEN}/reset{Colors.END}         - Reset conversation history
  {Colors.GREEN}/clear{Colors.END}         - Clear screen
  {Colors.GREEN}/exit{Colors.END}          - Exit the agent
  {Colors.GREEN}/quit{Colors.END}          - Exit the agent

{Colors.YELLOW}{Colors.BOLD}Memory Management:{Colors.END}

  {Colors.GREEN}#add memory <text>{Colors.END}     - Add persistent instruction/preference
  {Colors.GREEN}#list memories{Colors.END}         - List all stored memories
  {Colors.GREEN}#remove memory <id>{Colors.END}    - Remove a specific memory
  {Colors.GREEN}#clear memories{Colors.END}        - Clear all memories
  {Colors.GREEN}#help memories{Colors.END}         - Show detailed memory help

{Colors.YELLOW}{Colors.BOLD}Available Agents:{Colors.END}
  • robot-expert           - Robot Framework specialist
  • cypress-expert         - Cypress/E2E testing expert
  • api-expert             - API testing specialist
  • scenario-generator     - BDD/Gherkin scenario creator
  • qa-reviewer            - Code review for tests
  • apidog-playwright-expert - Apidog to Playwright converter

{Colors.YELLOW}{Colors.BOLD}Example Usage:{Colors.END}
  > #add memory never use emojis in responses
  > Create a Cypress test for login page
  > Read the file tests/auth.spec.js and add error handling
  > Run npm test and fix any failures
  > Generate BDD scenarios for user registration
"""
    print(help_text)


def print_agents():
    """Print available agents"""
    agents = [
        ("robot-expert", "Robot Framework specialist"),
        ("cypress-expert", "Cypress/E2E testing expert"),
        ("api-expert", "API testing specialist"),
        ("scenario-generator", "BDD/Gherkin scenario creator"),
        ("qa-reviewer", "Code review for tests"),
        ("apidog-playwright-expert", "Apidog to Playwright converter")
    ]

    print(f"\n{Colors.CYAN}{Colors.BOLD}Available Agents:{Colors.END}\n")
    for name, desc in agents:
        print(f"  {Colors.GREEN}•{Colors.END} {Colors.BOLD}{name}{Colors.END}")
        print(f"    {desc}\n")


def print_status(agent: QAAgent):
    """Print agent status"""
    status = agent.get_status()
    memory_stats = agent.memory.get_stats()

    print(f"\n{Colors.CYAN}{Colors.BOLD}Agent Status:{Colors.END}\n")
    print(f"  {Colors.BOLD}Current Model:{Colors.END} {Colors.GREEN}{status['model']}{Colors.END}")
    print(f"  {Colors.BOLD}Workspace:{Colors.END} {status['workspace']}")
    print(f"  {Colors.BOLD}Conversation Length:{Colors.END} {status['conversation_length']} messages")
    print(f"  {Colors.BOLD}Commands Executed:{Colors.END} {status['commands_executed']}")
    print(f"  {Colors.BOLD}Active Memories:{Colors.END} {Colors.YELLOW}{memory_stats['active_memories']}{Colors.END}")
    print()


def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def run_interactive(agent: QAAgent):
    """Run interactive CLI loop"""
    print_banner()
    print(f"{Colors.YELLOW}Type /help for available commands{Colors.END}\n")
    print(f"{Colors.CYAN}Current agent: {Colors.BOLD}{agent.model}{Colors.END}\n")

    while True:
        try:
            # Prompt
            user_input = input(f"{Colors.BOLD}{Colors.MAGENTA}You >{Colors.END} ").strip()

            if not user_input:
                continue

            # Handle commands
            if user_input.startswith('/'):
                command = user_input[1:].lower().split()

                if command[0] in ['exit', 'quit']:
                    print(f"\n{Colors.YELLOW}Goodbye! 👋{Colors.END}\n")
                    break

                elif command[0] == 'help':
                    print_help()

                elif command[0] == 'agents':
                    print_agents()

                elif command[0] == 'switch':
                    if len(command) < 2:
                        print(f"{Colors.RED}Usage: /switch <agent-name>{Colors.END}")
                        print_agents()
                    else:
                        result = agent.switch_agent(command[1])
                        print(f"\n{Colors.GREEN}✓{Colors.END} {result}\n")

                elif command[0] == 'status':
                    print_status(agent)

                elif command[0] == 'reset':
                    agent.reset_conversation()
                    print(f"\n{Colors.GREEN}✓{Colors.END} Conversation history reset\n")

                elif command[0] == 'clear':
                    clear_screen()
                    print_banner()

                else:
                    print(f"{Colors.RED}Unknown command: {command[0]}{Colors.END}")
                    print(f"Type {Colors.BOLD}/help{Colors.END} for available commands\n")

                continue

            # Regular chat message
            print(f"\n{Colors.CYAN}🤖 Agent is thinking...{Colors.END}\n")

            response = agent.chat(user_input, verbose=True)

            print(f"\n{Colors.GREEN}{Colors.BOLD}Agent Response:{Colors.END}")
            print(f"{response}\n")

        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}Use /exit to quit{Colors.END}\n")
            continue
        except Exception as e:
            print(f"\n{Colors.RED}Error: {str(e)}{Colors.END}\n")
            continue


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='QA Autonomous Agent')
    parser.add_argument('--agent', '-a', default='robot-expert',
                        help='Agent to use (default: robot-expert)')
    parser.add_argument('--workspace', '-w', default='.',
                        help='Workspace directory (default: current directory)')
    parser.add_argument('--ollama-url', default='http://localhost:11434',
                        help='Ollama API URL')
    parser.add_argument('--max-iterations', type=int, default=10,
                        help='Max iterations per task (default: 10)')
    parser.add_argument('--message', '-m',
                        help='Run single message (non-interactive mode)')

    args = parser.parse_args()

    # Initialize agent
    agent = QAAgent(
        model=args.agent,
        ollama_url=args.ollama_url,
        workspace_dir=args.workspace,
        max_iterations=args.max_iterations
    )

    # Check if Ollama is running
    try:
        import requests
        response = requests.get(f"{args.ollama_url}/api/tags", timeout=2)
        if response.status_code != 200:
            print(f"{Colors.RED}Error: Cannot connect to Ollama at {args.ollama_url}{Colors.END}")
            print(f"{Colors.YELLOW}Make sure Ollama is running: docker ps | grep ollama{Colors.END}")
            sys.exit(1)
    except Exception:
        print(f"{Colors.RED}Error: Cannot connect to Ollama at {args.ollama_url}{Colors.END}")
        print(f"{Colors.YELLOW}Make sure Ollama is running: docker ps | grep ollama{Colors.END}")
        sys.exit(1)

    # Run in appropriate mode
    if args.message:
        # Non-interactive mode
        response = agent.chat(args.message, verbose=True)
        print(f"\n{Colors.GREEN}{Colors.BOLD}Final Response:{Colors.END}")
        print(response)
    else:
        # Interactive mode
        run_interactive(agent)


if __name__ == '__main__':
    main()
