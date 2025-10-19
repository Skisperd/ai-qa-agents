# 🤖 QA Autonomous Agent

Um agente de IA autônomo que pode **codificar sozinho**, executar comandos, ler e editar arquivos - igual ao Claude Code, mas rodando 100% local com seus modelos Ollama!

## ✨ Funcionalidades

- ✅ **Executa ações autonomamente** - Não apenas responde, MAS AGE!
- ✅ **Lê e edita arquivos** - Pode modificar seu código
- ✅ **Executa comandos** - Roda testes, npm, git, etc
- ✅ **Busca em arquivos** - Encontra código específico
- ✅ **6 Agentes especializados** - Cada um expert em sua área
- ✅ **100% Local e Privado** - Seus dados não saem da máquina
- ✅ **Interface CLI interativa** - Conversa natural com o agente

## 🎯 Agentes Disponíveis

| Agente | Especialidade |
|--------|---------------|
| `robot-expert` | Robot Framework - Criação e manutenção de testes |
| `cypress-expert` | Cypress/E2E - Testes end-to-end modernos |
| `api-expert` | API Testing - REST, GraphQL, validações |
| `scenario-generator` | BDD/Gherkin - Geração de cenários de teste |
| `qa-reviewer` | Code Review - Revisão de testes automatizados |
| `apidog-playwright-expert` | Conversão Apidog → Playwright |

## 🚀 Instalação Rápida

```powershell
# 1. Instalar dependências Python
pip install -r requirements.txt

# 2. Verificar que Ollama está rodando
docker ps | grep ollama

# 3. Iniciar o agente
python cli.py
```

## 💻 Como Usar

### Modo Interativo (Recomendado)

```powershell
# Iniciar com agente padrão (robot-expert)
python cli.py

# Iniciar com agente específico
python cli.py --agent cypress-expert

# Iniciar em diretório específico
python cli.py --workspace "D:\meu-projeto"
```

### Modo Single-Shot

```powershell
# Executar uma única tarefa
python cli.py -m "Create a Cypress test for login page"

# Com agente específico
python cli.py -a api-expert -m "Generate API tests for /users endpoint"
```

## 📝 Exemplos de Uso

### Exemplo 1: Criar um teste Cypress

```
You > Create a Cypress test for the login page with email and password fields

🤖 Agent is thinking...

🔧 Executing tool: read_file
   Arguments: {'file_path': 'cypress/e2e'}
   Reasoning: Check existing test structure

✅ Success

🔧 Executing tool: write_file
   Arguments: {'file_path': 'cypress/e2e/login.cy.js', 'content': '...'}
   Reasoning: Creating new login test

✅ Success

Agent Response:
DONE: Created cypress/e2e/login.cy.js with comprehensive login tests including:
- Valid login flow
- Invalid credentials handling
- Empty field validation
- Password visibility toggle
```

### Exemplo 2: Corrigir testes que falharam

```
You > Run the tests and fix any failures

🔧 Executing tool: run_command
   Arguments: {'command': 'npm test'}

❌ Error: Tests failed

🔧 Executing tool: read_file
   Arguments: {'file_path': 'tests/auth.test.js'}

✅ Success

🔧 Executing tool: edit_file
   Arguments: {'old_text': '...', 'new_text': '...'}
   Reasoning: Fixing async/await issue

✅ Success

DONE: Fixed timing issue in auth.test.js. All tests now passing.
```

### Exemplo 3: Gerar cenários BDD

```
You > Generate BDD scenarios for user registration feature

🤖 Agent: scenario-generator

Agent Response:
DONE: Created feature file with 8 scenarios:

Feature: User Registration
  Scenario: Successful registration with valid data
    Given I am on the registration page
    When I enter valid user details
    And I submit the form
    Then I should see a success message
    And I should receive a confirmation email

  Scenario: Registration with existing email
    ...
```

## 🎮 Comandos Disponíveis

Dentro do CLI interativo:

| Comando | Descrição |
|---------|-----------|
| `/help` | Mostrar ajuda |
| `/agents` | Listar agentes disponíveis |
| `/switch <nome>` | Trocar de agente |
| `/status` | Ver status atual |
| `/reset` | Resetar conversa |
| `/clear` | Limpar tela |
| `/exit` | Sair |

## 🛠️ Ferramentas Disponíveis

O agente tem acesso a estas ferramentas:

### 📄 Operações com Arquivos

- **`read_file`** - Ler conteúdo de arquivos
  ```
  read_file(file_path='tests/login.spec.js')
  ```

- **`write_file`** - Criar/sobrescrever arquivos
  ```
  write_file(file_path='tests/new_test.js', content='...')
  ```

- **`edit_file`** - Editar arquivo (substituir texto)
  ```
  edit_file(file_path='test.js', old_text='...', new_text='...')
  ```

### 📁 Navegação

- **`list_directory`** - Listar arquivos
  ```
  list_directory(directory='tests', pattern='*.spec.js')
  ```

- **`search_files`** - Buscar texto em arquivos
  ```
  search_files(pattern='describe(', file_pattern='*.js')
  ```

### ⚡ Execução

- **`run_command`** - Executar comandos shell
  ```
  run_command(command='npm test')
  ```

## 🔒 Segurança

- ✅ **Workspace isolado** - Agente só acessa arquivos dentro do workspace
- ✅ **Sem acesso externo** - Não faz chamadas para APIs externas
- ✅ **Dados locais** - Tudo roda na sua máquina
- ⚠️ **Comandos perigosos** - Cuidado com comandos destrutivos (rm, format, etc)

## 🎯 Casos de Uso

### 1. Criação de Testes
```
> Create comprehensive API tests for the /users endpoint
> Add error handling tests for the payment flow
> Generate unit tests for the UserService class
```

### 2. Manutenção de Testes
```
> Fix the flaky test in auth.spec.js
> Refactor duplicated code in the test suite
> Add missing assertions to login tests
```

### 3. Code Review
```
> Review the test coverage in tests/ directory
> Check for anti-patterns in Cypress tests
> Suggest improvements for the API test suite
```

### 4. Conversão de Testes
```
> Convert this Postman collection to Playwright tests
> Migrate Jest tests to Vitest
> Transform manual test cases to automated Robot Framework tests
```

### 5. Debugging
```
> Run the tests and identify why login test is failing
> Find all TODO comments in test files
> Check which tests are missing error scenarios
```

## ⚙️ Configuração Avançada

### Variáveis de Ambiente

```powershell
# URL do Ollama
$env:OLLAMA_URL = "http://localhost:11434"

# Workspace padrão
$env:QA_AGENT_WORKSPACE = "D:\projetos"
```

### Customizar System Prompt

Edite `agent.py` na função `_build_system_prompt()` para customizar o comportamento do agente.

### Adicionar Novos Agentes

1. Baixe o modelo base:
   ```bash
   docker exec ollama ollama pull codellama:13b
   ```

2. Crie um Modelfile customizado
3. Execute `docker exec ollama ollama create meu-agente -f Modelfile`
4. Use: `python cli.py --agent meu-agente`

## 🐛 Troubleshooting

### Erro: "Cannot connect to Ollama"
```powershell
# Verificar se Ollama está rodando
docker ps | grep ollama

# Iniciar se necessário
docker-compose up -d ollama
```

### Agente não encontrado
```powershell
# Listar modelos disponíveis
docker exec ollama ollama list

# Criar agentes
.\scripts\create-agents.bat
```

### Timeout nas respostas
```powershell
# Aumentar max iterations
python cli.py --max-iterations 20
```

## 📊 Comparação: QA Agent vs Claude Code

| Feature | QA Agent | Claude Code |
|---------|----------|-------------|
| **Executa ações** | ✅ | ✅ |
| **Edita arquivos** | ✅ | ✅ |
| **Roda comandos** | ✅ | ✅ |
| **100% Local** | ✅ | ❌ |
| **Grátis** | ✅ | ❌ (€18/mês) |
| **Privacidade total** | ✅ | ❌ |
| **Especialistas QA** | ✅ 6 agentes | ❌ |
| **Qualidade** | 🟡 Boa | 🟢 Excelente |
| **Velocidade** | 🟡 Média | 🟢 Rápida |

## 🎓 Dicas de Uso

1. **Seja específico** - Quanto mais detalhes, melhor o resultado
   ```
   ❌ "Create a test"
   ✅ "Create a Cypress test for login with email/password validation"
   ```

2. **Deixe o agente explorar** - Ele vai ler arquivos existentes primeiro
   ```
   ✅ "Add tests to the auth module"
   (Agente vai ler arquivos existentes antes de criar novos)
   ```

3. **Use agentes especializados** - Troque conforme necessário
   ```
   /switch api-expert
   > Generate REST API tests for /products
   ```

4. **Revise as mudanças** - Sempre verifique o código gerado
   ```
   > Show me what you changed in that file
   ```

## 🚀 Próximos Passos

- [ ] Adicionar suporte a múltiplos arquivos simultâneos
- [ ] Integração com Git (commits automáticos)
- [ ] Web UI (alternativa ao CLI)
- [ ] Suporte a mais ferramentas (Docker, K8s, etc)
- [ ] RAG sobre documentação de frameworks
- [ ] Modo "watch" para testes contínuos

## 📄 Licença

MIT - Use livremente!

## 🤝 Contribuindo

Sugestões e melhorias são bem-vindas! Este é um projeto open-source.

---

**Feito com ❤️ para a comunidade QA**

*Automatize tudo, teste sempre!* 🧪
