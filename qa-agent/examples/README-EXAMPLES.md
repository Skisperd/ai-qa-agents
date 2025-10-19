# 🎯 Exemplos Práticos - QA Agent

Esta pasta contém **6 exemplos prontos para usar** com casos de uso reais de QA automation.

## 📚 Lista de Exemplos

### 1️⃣ Criar Suite Cypress Completa
**Arquivo:** `01-create-cypress-login-test.py`

**O que faz:**
- Cria testes E2E completos para login
- Implementa Page Object Model
- Adiciona custom commands
- Inclui fixtures de dados
- Cobre 6+ cenários (success, errors, edge cases)

**Quando usar:**
- Iniciar novo projeto Cypress
- Adicionar testes para nova feature
- Padronizar estrutura de testes

**Executar:**
```bash
cd D:\ai-qa-agents\qa-agent\examples
python 01-create-cypress-login-test.py
```

---

### 2️⃣ Testes de API Completos
**Arquivo:** `02-api-testing-complete.py`

**O que faz:**
- Cria testes para API REST completa
- Testa todos os endpoints (CRUD)
- Valida schemas JSON
- Testa security (SQL injection, XSS)
- Inclui testes de integração

**Quando usar:**
- Testar nova API
- Aumentar cobertura de API tests
- Validar contratos de API

**Executar:**
```bash
python 02-api-testing-complete.py
```

---

### 3️⃣ Debugging Automático de Testes
**Arquivo:** `03-fix-failing-tests.py`

**O que faz:**
- Roda suite de testes
- Identifica testes falhando
- Analisa causas raiz
- Aplica correções automaticamente
- Gera relatório do que foi corrigido

**Quando usar:**
- Após merge que quebrou testes
- Após refactoring do app
- Manutenção regular de testes

**Executar:**
```bash
python 03-fix-failing-tests.py
```

---

### 4️⃣ Geração de Cenários BDD
**Arquivo:** `04-generate-bdd-scenarios.py`

**O que faz:**
- Converte User Stories em Gherkin
- Gera cenários happy path + errors
- Cria Scenario Outlines
- Adiciona tags apropriadas
- Cobre edge cases

**Quando usar:**
- Início de sprint (planning)
- Documentação de features
- Criar acceptance tests

**Executar:**
```bash
python 04-generate-bdd-scenarios.py
```

---

### 5️⃣ Suite Robot Framework Completa
**Arquivo:** `05-robot-framework-test-suite.py`

**O que faz:**
- Cria suite completa Robot Framework
- Implementa Page Objects
- Custom keywords reutilizáveis
- Data-driven tests
- Setup de CI/CD

**Quando usar:**
- Migrar para Robot Framework
- Criar automação web
- Testes de aceitação

**Executar:**
```bash
python 05-robot-framework-test-suite.py
```

---

### 6️⃣ Code Review Automatizado
**Arquivo:** `06-code-review-automation.py`

**O que faz:**
- Analisa todos os testes do projeto
- Identifica anti-patterns
- Detecta code smells
- Sugere refactorings
- Gera relatório completo

**Quando usar:**
- Code review regular
- Antes de releases
- Auditoria de qualidade
- Onboarding de novos devs

**Executar:**
```bash
python 06-code-review-automation.py
```

---

## 🚀 Como Usar os Exemplos

### Pré-requisitos

1. **Ollama rodando:**
```bash
docker ps | grep ollama
```

2. **Agentes criados:**
```bash
docker exec ollama ollama list
# Deve mostrar: robot-expert, cypress-expert, etc
```

3. **Dependências Python:**
```bash
cd D:\ai-qa-agents\qa-agent
pip install -r requirements.txt
```

### Execução Básica

```bash
# 1. Navegar para pasta de exemplos
cd D:\ai-qa-agents\qa-agent\examples

# 2. Executar qualquer exemplo
python 01-create-cypress-login-test.py
```

### Customizar Exemplos

Cada exemplo pode ser customizado editando:

```python
# Mudar workspace (onde criar os arquivos)
agent = QAAgent(
    workspace_dir="./meu-projeto",  # 👈 Seu projeto
    ...
)

# Mudar o prompt/task
task = """
    Sua tarefa customizada aqui...
"""
```

---

## 💡 Dicas de Uso

### 1. Começar Pequeno
Primeiro teste com exemplo simples:
```bash
python 01-create-cypress-login-test.py
```
Depois revise os arquivos gerados antes de usar em produção.

### 2. Iterar e Refinar
```python
# Primeira execução: estrutura básica
response1 = agent.chat("Create basic login test")

# Segunda execução: adicionar mais
response2 = agent.chat("Now add error scenarios")

# Terceira execução: refinar
response3 = agent.chat("Add data-driven tests")
```

### 3. Combinar Agentes
```python
# 1. Gerar cenários BDD
bdd_agent = QAAgent(model="scenario-generator")
scenarios = bdd_agent.chat("Generate checkout scenarios")

# 2. Implementar em Cypress
cypress_agent = QAAgent(model="cypress-expert")
cypress_agent.chat("Implement these scenarios in Cypress: " + scenarios)
```

### 4. Validar Sempre
```python
# Após geração, validar
agent.chat("Run the tests and check if they pass")
agent.chat("Fix any issues found")
```

---

## 📊 Workflow Recomendado

### Cenário: Nova Feature de Login

**Passo 1: Gerar Cenários BDD**
```bash
python 04-generate-bdd-scenarios.py
# Editar task para feature de login
# Output: features/login.feature
```

**Passo 2: Implementar Testes Cypress**
```bash
python 01-create-cypress-login-test.py
# Output: cypress/e2e/login.cy.js
```

**Passo 3: Criar Testes de API**
```bash
python 02-api-testing-complete.py
# Editar para endpoints de autenticação
# Output: tests/api/auth.test.js
```

**Passo 4: Code Review**
```bash
python 06-code-review-automation.py
# Output: code-review-report.md
# Revisar e aplicar sugestões
```

**Passo 5: Executar e Corrigir**
```bash
python 03-fix-failing-tests.py
# Corrige automaticamente falhas
```

---

## 🎯 Casos de Uso por Papel

### QA Engineer
- Exemplo 1: Criar testes E2E
- Exemplo 2: Criar testes de API
- Exemplo 3: Manutenção de testes

### QA Lead
- Exemplo 4: Definir cenários com PM
- Exemplo 6: Code review do time
- Exemplo 5: Padronizar framework

### Developer
- Exemplo 3: Corrigir testes quebrados
- Exemplo 6: Entender cobertura
- Exemplo 2: Testar suas APIs

### Automation Architect
- Exemplo 5: Setup de framework
- Exemplo 6: Auditoria de qualidade
- Todos: Avaliar padrões e estruturas

---

## 🔧 Troubleshooting

### Erro: "Cannot connect to Ollama"
```bash
# Verificar Ollama
docker ps | grep ollama

# Iniciar se necessário
cd D:\ai-qa-agents
docker-compose up -d ollama
```

### Erro: "Agent not found"
```bash
# Listar agentes disponíveis
docker exec ollama ollama list

# Criar agentes
cd D:\ai-qa-agents
.\scripts\create-agents.bat
```

### Timeout nas respostas
```python
# Aumentar max_iterations
agent = QAAgent(
    max_iterations=30,  # 👈 Aumentar
    ...
)
```

### Workspace permissions
```python
# Usar caminho absoluto
agent = QAAgent(
    workspace_dir="D:\\meu-projeto",  # 👈 Absoluto
    ...
)
```

---

## 📖 Próximos Passos

Após experimentar os exemplos:

1. **Adaptar para seu projeto**
   - Copiar exemplo relevante
   - Customizar workspace
   - Ajustar task para suas necessidades

2. **Criar seus próprios scripts**
   - Usar exemplos como template
   - Combinar múltiplos agentes
   - Automatizar seu workflow

3. **Integrar no CI/CD**
   - Rodar code review automaticamente
   - Fix failing tests em PRs
   - Gerar relatórios semanais

4. **Compartilhar com time**
   - Padronizar uso dos agentes
   - Criar library de prompts
   - Documentar best practices

---

## 🤝 Contribuindo

Tem um exemplo útil? Adicione aqui!

Formato:
```python
"""
Exemplo X: Título do Exemplo
Descrição breve do que faz
"""

from agent import QAAgent

def main():
    agent = QAAgent(
        model="agent-apropriado",
        workspace_dir="./output",
        max_iterations=15
    )

    task = """
    Tarefa detalhada aqui...
    """

    response = agent.chat(task, verbose=True)
    print(response)

if __name__ == "__main__":
    main()
```

---

**Feito com ❤️ para automatizar tudo em QA** 🧪
