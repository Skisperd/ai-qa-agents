# 📚 Exemplos Práticos de Uso

## 🎯 Cenários Reais

### 1. Criar Testes Cypress do Zero

**Prompt:**
```
Create a comprehensive Cypress test suite for a login page with the following:
- Email and password input fields
- Remember me checkbox
- Forgot password link
- Social login buttons (Google, Facebook)
- Test both success and error scenarios
```

**O que o agente fará:**
1. 📖 Verificar estrutura existente do Cypress
2. 📝 Criar arquivo `cypress/e2e/login.cy.js`
3. ✅ Incluir testes para todos os cenários
4. 🎨 Usar page objects pattern
5. 📊 Executar os testes para validar

---

### 2. Converter Collection do Postman para Playwright

**Prompt:**
```
Switch to apidog-playwright-expert.
I have a Postman collection exported as JSON in postman-collection.json.
Convert it to Playwright API tests with proper assertions and error handling.
```

**Agente:**
```
/switch apidog-playwright-expert
[Paste prompt above]
```

**Resultado:**
- Lê o JSON
- Cria estrutura Playwright
- Gera testes com validações
- Adiciona retry logic
- Cria helpers reutilizáveis

---

### 3. Code Review Automatizado

**Prompt:**
```
Review all test files in the tests/ directory and:
1. Find anti-patterns and bad practices
2. Identify missing test coverage
3. Suggest refactoring opportunities
4. Check for flaky tests patterns
Create a report file with findings.
```

**Agente (qa-reviewer):**
1. 🔍 Escaneia todos os arquivos de teste
2. 📋 Analisa cada arquivo
3. ✍️ Cria `test-review-report.md`
4. 📊 Lista problemas priorizados

---

### 4. Debugging de Teste Flaky

**Prompt:**
```
The test "user can complete checkout" in tests/e2e/checkout.spec.js is flaky.
Find the issue and fix it.
```

**Processo do Agente:**
1. 📖 Lê o arquivo de teste
2. 🔍 Identifica: waits inadequados, seletores frágeis, race conditions
3. 🔧 Aplica correções (explicit waits, retry logic)
4. ✅ Valida executando o teste

---

### 5. Gerar Cenários BDD a partir de User Story

**Prompt:**
```
Switch to scenario-generator.

User Story:
"As a user, I want to reset my password so that I can regain access to my account if I forget it"

Acceptance Criteria:
- User receives email with reset link
- Link expires after 24 hours
- User can set new password
- Old password no longer works

Generate comprehensive BDD scenarios.
```

**Resultado:**
```gherkin
Feature: Password Reset

  Scenario: Successful password reset
    Given I am on the forgot password page
    When I enter my registered email
    And I click "Send Reset Link"
    Then I should see a confirmation message
    And I should receive a reset email

  Scenario: Reset link expires after 24 hours
    Given I received a password reset email 25 hours ago
    When I click the reset link
    Then I should see "Link expired" message
    And I should be able to request a new link

  # ... mais cenários
```

---

### 6. Adicionar Testes de API para Endpoint Existente

**Prompt:**
```
Switch to api-expert.

Add comprehensive API tests for the POST /api/users endpoint.
The endpoint expects: { name, email, password }
Returns: 201 with { id, name, email, createdAt }

Include tests for:
- Valid creation
- Duplicate email
- Missing required fields
- Invalid email format
- Weak password
- SQL injection attempts
```

**Agente cria:**
```javascript
describe('POST /api/users', () => {
  test('should create user with valid data', async () => {
    const response = await request(app)
      .post('/api/users')
      .send({
        name: 'John Doe',
        email: 'john@example.com',
        password: 'SecurePass123!'
      });

    expect(response.status).toBe(201);
    expect(response.body).toMatchObject({
      name: 'John Doe',
      email: 'john@example.com'
    });
    expect(response.body.id).toBeDefined();
  });

  test('should reject duplicate email', async () => {
    // ... implementação
  });

  // ... mais testes
});
```

---

### 7. Migração de Framework

**Prompt:**
```
I have Robot Framework tests in tests/login.robot.
Help me migrate them to Cypress while maintaining the same test coverage.
```

**O que acontece:**
1. 📖 Lê `tests/login.robot`
2. 🔄 Analisa cada test case
3. 📝 Cria equivalentes em Cypress
4. 🎯 Mapeia keywords para commands
5. ✅ Valida que cobertura está mantida

---

### 8. Automatizar Casos de Teste Manuais

**Prompt:**
```
I have manual test cases in test-cases.md.
Automate them as Playwright tests.
```

**test-cases.md:**
```
Test Case 1: Login with valid credentials
Steps:
1. Navigate to login page
2. Enter email: test@example.com
3. Enter password: Test123!
4. Click Login button
Expected: User dashboard is displayed

Test Case 2: Login with invalid password
...
```

**Agente:**
1. 📖 Lê casos de teste
2. 🤖 Converte para Playwright
3. 📝 Cria `tests/login.spec.ts`
4. ✅ Adiciona assertions baseadas nos "Expected"

---

### 9. Encontrar e Corrigir Testes Quebrados

**Prompt:**
```
Run all tests with "npm test" and fix any failures you find.
```

**Processo:**
1. ⚡ Executa `npm test`
2. 📊 Analisa output de erros
3. 🔍 Para cada erro:
   - Identifica arquivo
   - Lê código
   - Aplica correção
4. 🔄 Re-executa até passar
5. 📝 Gera relatório do que foi corrigido

---

### 10. Setup Completo de Projeto de Testes

**Prompt:**
```
Set up a complete Cypress testing project with:
- TypeScript configuration
- Page Object Model structure
- Custom commands
- CI/CD ready (GitHub Actions)
- ESLint configuration
- Reporting (Mochawesome)
```

**Agente cria:**
```
project/
├── cypress/
│   ├── e2e/
│   ├── support/
│   │   ├── commands.ts
│   │   └── e2e.ts
│   ├── fixtures/
│   └── page-objects/
├── cypress.config.ts
├── tsconfig.json
├── .eslintrc.js
├── .github/
│   └── workflows/
│       └── cypress.yml
└── package.json
```

---

## 💡 Dicas Avançadas

### Uso de Context

```
You > I'm working on an e-commerce project. The login is at /auth/login.

[Agente memoriza contexto]

You > Create login tests

[Agente usa o contexto: sabe que é /auth/login]
```

### Iteração Incremental

```
You > Create basic API tests for /products

[Agente cria testes básicos]

You > Now add authentication tests

[Agente adiciona aos testes existentes]

You > Add pagination tests

[Continua incrementando]
```

### Debugging Colaborativo

```
You > This test is failing: [paste error]

[Agente analisa]

You > I think it's a timing issue

[Agente foca em waits/timeouts]

You > Try increasing timeout to 5000ms

[Agente aplica sugestão]
```

---

## 🎓 Comandos Úteis

### Investigação
```
> List all test files in tests/
> Search for "TODO" in all test files
> Show me the structure of the cypress directory
```

### Análise
```
> How many test files do we have?
> What's the test coverage percentage?
> Are there any tests without assertions?
```

### Manutenção
```
> Remove all console.log from test files
> Update all imports to use path aliases
> Standardize test naming convention
```

---

## 🔥 Truques Ninja

### 1. Batch Operations
```
For each file in tests/api/:
  - Add error handling
  - Add timeout configuration
  - Add retry logic
```

### 2. Pattern Detection
```
Find all tests that don't follow AAA pattern (Arrange-Act-Assert) and refactor them
```

### 3. Documentation Generation
```
Generate a test summary document listing all test cases grouped by feature
```

### 4. Smart Refactoring
```
Extract common setup code in tests/ to a shared fixture file
```

---

**Lembre-se:** O agente aprende com a conversa. Quanto mais contexto você der, melhores serão os resultados!
