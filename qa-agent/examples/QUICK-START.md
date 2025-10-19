# ⚡ Quick Start - Comece em 5 Minutos

## 🎯 Teste Agora (Copy & Paste)

### Teste 1: Criar um Teste Simples

```bash
cd D:\ai-qa-agents\qa-agent
python -c "
from agent import QAAgent

agent = QAAgent(model='cypress-expert', workspace_dir='./demo')

result = agent.chat('''
Create a simple Cypress test file: demo-login.cy.js
Test should:
1. Visit /login
2. Enter email and password
3. Click submit
4. Verify redirect to /dashboard
''', verbose=False)

print(result)
"
```

### Teste 2: Listar Seus Arquivos de Teste

```bash
python -c "
from agent import QAAgent

agent = QAAgent(model='qa-reviewer', workspace_dir='../tests')

result = agent.chat('List all test files in this directory', verbose=False)
print(result)
"
```

### Teste 3: Gerar Cenários BDD

```bash
python -c "
from agent import QAAgent

agent = QAAgent(model='scenario-generator', workspace_dir='./features')

result = agent.chat('''
Generate Gherkin scenarios for a login feature:
- Valid login
- Invalid password
- Locked account
''', verbose=False)

print(result)
"
```

---

## 🚀 Casos de Uso Imediatos

### Caso 1: Adicionar Testes para Nova Feature

**Situação:** Você desenvolveu uma feature de "Forgot Password"

```bash
cd D:\ai-qa-agents\qa-agent\examples
python 01-create-cypress-login-test.py
```

**Edite** `01-create-cypress-login-test.py` e mude a task para:
```python
task = """
Create Cypress tests for Forgot Password feature:
- Click "Forgot Password" link
- Enter email
- Verify reset email sent message
- Check that reset link works
- Verify old password no longer works
"""
```

**Execute:** `python 01-create-cypress-login-test.py`

---

### Caso 2: Seus Testes Quebraram Após Merge

**Situação:** CI/CD falhou, testes quebrados

```bash
cd D:\ai-qa-agents\qa-agent
python cli.py -a qa-reviewer
```

Dentro do CLI:
```
You > Run npm test and analyze failures
You > Fix the failing tests
You > Run tests again to verify fixes
```

Ou automatizado:
```bash
cd examples
python 03-fix-failing-tests.py
```

---

### Caso 3: Code Review Antes de PR

**Situação:** Quer verificar qualidade dos seus testes

```bash
cd examples
python 06-code-review-automation.py
```

**Resultado:** Arquivo `code-review-report.md` com:
- Anti-patterns identificados
- Sugestões de melhoria
- Score de qualidade
- Refactorings recomendados

---

### Caso 4: Planning de Sprint - Gerar Acceptance Criteria

**Situação:** PO descreveu User Story, você precisa criar cenários

```bash
cd examples
python 04-generate-bdd-scenarios.py
```

**Customizar** a User Story no arquivo e executar

**Resultado:** Arquivo `.feature` completo com cenários

---

### Caso 5: Testar Nova API

**Situação:** Backend criou novos endpoints

```bash
cd examples
python 02-api-testing-complete.py
```

**Editar** os endpoints na task

**Resultado:** Suite completa de testes de API

---

## 🎨 Templates Prontos

### Template: Teste Cypress Básico

```python
from agent import QAAgent

agent = QAAgent(
    model="cypress-expert",
    workspace_dir="./cypress/e2e"
)

agent.chat("""
Create Cypress test: [NOME].cy.js

Scenarios:
- [Cenário 1]
- [Cenário 2]
- [Cenário 3]

Use:
- Page Object Model
- Custom commands
- Proper waits
""")
```

### Template: Teste de API

```python
from agent import QAAgent

agent = QAAgent(
    model="api-expert",
    workspace_dir="./tests/api"
)

agent.chat("""
Create API tests for:
- Endpoint: [URL]
- Method: [GET/POST/PUT/DELETE]
- Request: [body structure]
- Response: [expected structure]

Test:
✅ Happy path
❌ Missing fields
❌ Invalid data
❌ Unauthorized access
""")
```

### Template: Cenários BDD

```python
from agent import QAAgent

agent = QAAgent(
    model="scenario-generator",
    workspace_dir="./features"
)

agent.chat("""
Generate BDD scenarios for:

Feature: [Nome da Feature]
User Story: [User story aqui]

Acceptance Criteria:
- [Critério 1]
- [Critério 2]
- [Critério 3]

Include:
- Happy path
- Error scenarios
- Edge cases
""")
```

---

## 🔥 Comandos Rápidos

### Modo Interativo - Explorar e Iterar

```bash
cd D:\ai-qa-agents\qa-agent
python cli.py
```

Comandos úteis:
```
/agents              # Ver agentes disponíveis
/switch api-expert   # Trocar agente
/status              # Ver estatísticas
You > [sua pergunta]
```

### Modo Single-Shot - Tarefa Específica

```bash
# Criar teste
python cli.py -a cypress-expert -m "Create login test"

# Gerar BDD
python cli.py -a scenario-generator -m "Generate checkout scenarios"

# Review código
python cli.py -a qa-reviewer -m "Review tests in ./tests/"
```

---

## 💊 Receitas Prontas

### Receita 1: Setup Completo de Projeto Cypress

```bash
cd D:\ai-qa-agents\qa-agent
python cli.py -a cypress-expert -m "
Set up complete Cypress project structure:
- cypress.config.js with TypeScript
- Page Objects folder
- Custom commands
- Fixtures for test data
- GitHub Actions workflow
- ESLint configuration
"
```

### Receita 2: Migrar Testes Manuais para Automatizados

```bash
# 1. Copie casos de teste manuais para arquivo
# 2. Execute:
python cli.py -a cypress-expert -m "
Read test cases from manual-tests.md
Convert each test case to automated Cypress test
Use Page Object Model
"
```

### Receita 3: Encontrar e Corrigir Testes Flaky

```bash
python cli.py -a qa-reviewer -m "
Search for flaky test patterns:
- Fixed sleeps/waits
- Missing explicit waits
- Race conditions
- Time-dependent assertions

List all occurrences with file:line
Suggest fixes for each
"
```

### Receita 4: Aumentar Coverage de Testes

```bash
python cli.py -a qa-reviewer -m "
Analyze test coverage in tests/

Identify:
- Features without tests
- Missing error scenarios
- Missing edge cases

Generate list of tests to add
"
```

### Receita 5: Padronizar Naming Convention

```bash
python cli.py -a qa-reviewer -m "
Review all test names in tests/

Apply naming convention:
- should [expected behavior] when [condition]
- Example: 'should display error message when password is empty'

List all tests that need renaming
"
```

---

## 📦 Combos Poderosos

### Combo 1: Feature Completa (BDD → Cypress)

```bash
# Passo 1: Gerar BDD
python cli.py -a scenario-generator -m "Generate scenarios for login"

# Passo 2: Implementar
python cli.py -a cypress-expert -m "Implement scenarios from login.feature"

# Passo 3: Validar
python cli.py -a qa-reviewer -m "Review and suggest improvements"
```

### Combo 2: API Testing Completo

```bash
# Passo 1: Criar testes
cd examples && python 02-api-testing-complete.py

# Passo 2: Executar e corrigir
python 03-fix-failing-tests.py

# Passo 3: Code review
python 06-code-review-automation.py
```

### Combo 3: Manutenção Semanal

```bash
# Segunda: Code review
python 06-code-review-automation.py

# Terça: Corrigir issues
python 03-fix-failing-tests.py

# Quarta: Aumentar coverage
python cli.py -a qa-reviewer -m "Identify missing test coverage"

# Quinta: Refatorar
python cli.py -a qa-reviewer -m "Suggest refactoring for duplicated code"

# Sexta: Documentar
python cli.py -a qa-reviewer -m "Generate test summary documentation"
```

---

## 🎯 Cheat Sheet

### Comandos Essenciais

```bash
# Ver agentes disponíveis
docker exec ollama ollama list

# Iniciar agente interativo
cd D:\ai-qa-agents\qa-agent
python cli.py

# Executar tarefa única
python cli.py -m "sua tarefa"

# Trocar agente
python cli.py -a cypress-expert

# Workspace específico
python cli.py -w "D:\meu-projeto"
```

### Agentes por Tarefa

| Tarefa | Agente |
|--------|--------|
| Testes E2E | `cypress-expert` |
| Testes API | `api-expert` |
| Robot Framework | `robot-expert` |
| BDD/Gherkin | `scenario-generator` |
| Code Review | `qa-reviewer` |
| Apidog→Playwright | `apidog-playwright-expert` |

### Prompts Úteis

**Criar:**
```
Create [tipo] tests for [feature]
```

**Corrigir:**
```
Run tests and fix any failures
```

**Revisar:**
```
Review [files] and suggest improvements
```

**Refatorar:**
```
Refactor [file] to use Page Object Model
```

**Documentar:**
```
Generate documentation for test suite
```

---

## 🆘 Precisa de Ajuda?

### Problema: Agente não entende

**Solução:** Seja mais específico

❌ Ruim:
```
Create tests
```

✅ Bom:
```
Create Cypress tests for login page
Include: valid login, invalid password, empty fields
Use: Page Object Model, custom commands
File: cypress/e2e/login.cy.js
```

### Problema: Resultado não é o esperado

**Solução:** Itere

```python
# Primeira tentativa
result1 = agent.chat("Create login test")

# Refinar
result2 = agent.chat("Add error scenarios")

# Finalizar
result3 = agent.chat("Add Page Object Model")
```

### Problema: Muitas iterações

**Solução:** Aumente max_iterations

```python
agent = QAAgent(
    max_iterations=30  # Default: 10
)
```

---

## 🎓 Aprenda Fazendo

### Exercício 1: Seu Primeiro Teste (5 min)
1. `python cli.py`
2. `You > Create a simple test that adds 2+2`
3. Revise o arquivo gerado
4. Execute o teste

### Exercício 2: Code Review (10 min)
1. `cd examples`
2. `python 06-code-review-automation.py`
3. Leia `code-review-report.md`
4. Aplique 1 sugestão manualmente

### Exercício 3: Workflow Completo (20 min)
1. Gere cenários BDD
2. Implemente em Cypress
3. Execute testes
4. Corrija falhas
5. Faça code review

---

**Pronto para começar? Execute:**

```bash
cd D:\ai-qa-agents\qa-agent
python cli.py
```

**E digite:** `Create a simple hello world test`

🚀 **Boa automação!**
