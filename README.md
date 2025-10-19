# AI QA Agents

> Autonomous QA automation agents powered by local LLM models (Ollama)

A complete framework for creating AI-powered QA automation agents with persistent memory, supporting multiple programming languages and test frameworks.

## Features

- **Autonomous Agents** - AI agents that can read, write, edit files and execute commands
- **Persistent Memory** - Claude Code-like memory system (`#add memory`, `#list memories`)
- **Multi-Language Support** - Templates for Python, C#, and Java
- **Local AI Models** - 100% local using Ollama (no API costs)
- **Specialized Agents** - 6 pre-configured expert agents for different QA tasks
- **RAG Support** - ChromaDB integration for code context
- **Easy Extension** - Simple framework to add new agents

## Quick Start

### Prerequisites

- Docker and Docker Compose
- NVIDIA GPU (optional, but recommended)
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ai-qa-agents.git
cd ai-qa-agents

# 2. Start services
docker-compose up -d

# 3. Wait for Ollama to be ready
docker logs -f ollama

# 4. Create specialized agents
./scripts/create-all-agents.ps1  # Windows
# or
./scripts/create-custom-agent.sh  # Linux/Mac

# 5. Test the Python agent
cd qa-agent
python cli.py
```

## Available Agents

### 6 Specialized QA Agents

| Agent | Base Model | Specialization |
|-------|-----------|----------------|
| **robot-expert** | codellama:13b | Robot Framework, Selenium, Page Objects |
| **cypress-expert** | codellama:13b | Cypress, E2E testing, TypeScript |
| **api-expert** | llama3.1:8b | REST/GraphQL/gRPC API testing |
| **scenario-generator** | llama3.1:8b | BDD/Gherkin scenarios |
| **qa-reviewer** | codellama:13b | Code review for test quality |
| **apidog-playwright-expert** | codellama:13b | Apidog to Playwright conversion |

## Memory System

All agents support persistent memory similar to Claude Code:

```bash
# Add preferences
#add memory never use emojis
#add memory always use Page Object Model
#add memory prefer async/await

# List memories
#list memories

# Remove memory
#remove memory 2

# Clear all
#clear memories
```

Memories are automatically injected into the agent's system prompt for all future interactions.

## Project Structure

```
ai-qa-agents/
├── agents/                    # All agents organized by type
│   ├── python-qa/            # Python agent (complete)
│   ├── csharp-automation/    # C# agent (ready for development)
│   ├── java-selenium/        # Java agent (ready for development)
│   └── _templates/           # Reusable templates
├── ollama-models/             # Custom Modelfiles
├── scripts/                   # Automation scripts
├── docs/                      # Documentation
│   └── HOW-TO-ADD-NEW-AGENT.md  # Complete guide
└── docker-compose.yml         # Service orchestration
```

## Services

Access the services at:

- **Ollama API**: http://localhost:11434
- **Open WebUI**: http://localhost:3000
- **ChromaDB**: http://localhost:8000

## Creating New Agents

### Using Templates

#### Python Agent
```bash
cp -r agents/python-qa agents/my-new-agent
cd agents/my-new-agent
# Edit agent.py, tools.py, memory.py
python cli.py
```

#### C# Agent
```bash
cp -r agents/_templates/csharp-template agents/csharp-agent
cd agents/csharp-agent
# Edit Agent.cs, Tools.cs
dotnet build
dotnet run
```

#### Java Agent
```bash
mkdir -p agents/java-agent/src/main/java/com/qa/agents
cp agents/_templates/java-template/Agent.java agents/java-agent/src/main/java/com/qa/agents/
# Create pom.xml, implement classes
mvn clean package
```

### Complete Guide

See **[docs/HOW-TO-ADD-NEW-AGENT.md](docs/HOW-TO-ADD-NEW-AGENT.md)** for a comprehensive step-by-step guide (800+ lines).

## Documentation

- **[Quick Start](QUICK-START.md)** - Get started in 5 minutes
- **[How to Add New Agents](docs/HOW-TO-ADD-NEW-AGENT.md)** - Complete guide with examples
- **[Templates Guide](agents/_templates/README.md)** - How to use templates
- **[Agents Overview](agents/README.md)** - All agents documentation
- **[Changelog](CHANGELOG-REFACTORING.md)** - Recent improvements

## Architecture

### Agent Components

Every agent consists of:

1. **Agent Core** - Main orchestration logic (LLM + Tools)
2. **Tools Executor** - File operations, command execution
3. **Memory Manager** - Persistent preferences system
4. **CLI Interface** - Interactive command-line interface (optional)

### Tool System

All agents implement these core tools:

- `read_file` - Read file contents
- `write_file` - Create/overwrite files
- `edit_file` - Replace text in files
- `run_command` - Execute shell commands
- `list_directory` - List directory contents
- `search_files` - Search for patterns in files

### Security

- **Workspace Isolation** - Agents only access files within their workspace
- **Path Validation** - Prevents directory traversal attacks
- **Command Sanitization** - Safe command execution

## Usage Examples

### Example 1: Create Cypress Test

```bash
cd qa-agent
python cli.py

> Create a Cypress test for login page with email and password fields
[Agent will create test file with Page Object Model]

> Run the test and fix any errors
[Agent will execute and debug the test]
```

### Example 2: Generate BDD Scenarios

```bash
python cli.py --agent scenario-generator

> Generate BDD scenarios for user registration feature
[Agent will create comprehensive Gherkin scenarios]
```

### Example 3: Code Review

```bash
python cli.py --agent qa-reviewer

> Review the test file tests/login.spec.js
[Agent will analyze and provide detailed feedback]
```

## Configuration

### Environment Variables

Create a `.env` file (see `.env.example`):

```env
OLLAMA_URL=http://localhost:11434
DEFAULT_MODEL=robot-expert
WORKSPACE_DIR=.
MAX_ITERATIONS=10
```

### Custom Models

Create custom Modelfiles in `ollama-models/`:

```
FROM codellama:13b

SYSTEM "Your custom expert instructions here"

PARAMETER temperature 0.2
PARAMETER top_p 0.9
```

Then create the model:

```bash
docker exec ollama ollama create my-agent -f /models/my-agent.modelfile
```

## Troubleshooting

### Ollama not connecting

```bash
# Check if running
docker ps | grep ollama

# Check logs
docker logs ollama

# Test API
curl http://localhost:11434/api/tags
```

### Agent errors

```bash
# Check logs
python cli.py --verbose

# Reset conversation
> /reset

# Clear memories
> #clear memories
```

### Memory not persisting

Memories are stored in `agents/[agent-name]/memories/*.json`. Ensure:
- Directory has write permissions
- Files are not corrupted

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Follow the coding standards in existing agents
4. Add tests for new functionality
5. Update documentation
6. Submit a pull request

## Roadmap

- [x] Python agent with memory system
- [x] C# templates
- [x] Java templates
- [x] Complete documentation
- [ ] C# agent implementation
- [ ] Java agent implementation
- [ ] TypeScript/Playwright agent
- [ ] Web UI for agent management
- [ ] Fine-tuned models

## License

MIT License - see LICENSE file for details

## Acknowledgments

- [Ollama](https://ollama.ai/) - Local LLM runtime
- [Open WebUI](https://github.com/open-webui/open-webui) - Web interface
- [ChromaDB](https://www.trychroma.com/) - Vector database
- Inspired by [Claude Code](https://claude.ai/claude-code)

## Statistics

- **6 Specialized Agents** for different QA tasks
- **3 Language Templates** (Python, C#, Java)
- **800+ Lines** of documentation
- **100% Local** - No API costs
- **Zero Telemetry** - Complete privacy

---

**Made with ❤️ for the QA community**

**Star ⭐ this repo if you find it useful!**
