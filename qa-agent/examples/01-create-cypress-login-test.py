"""
Exemplo 1: Criar testes Cypress completos para login
Este exemplo mostra como usar o agente para criar testes E2E profissionais
"""

from agent import QAAgent

def main():
    # Inicializar agente especializado em Cypress
    agent = QAAgent(
        model="cypress-expert",
        workspace_dir="./test-project",  # Seu diretório de projeto
        max_iterations=15
    )

    print("=" * 70)
    print("EXEMPLO 1: Criando Suite Completa de Testes Cypress para Login")
    print("=" * 70)

    # Tarefa complexa e realista
    task = """
    Create a complete Cypress test suite for a login page with these requirements:

    Page Structure:
    - Email input field (id: email)
    - Password input field (id: password)
    - "Remember me" checkbox (id: remember)
    - Login button (id: login-btn)
    - "Forgot password?" link
    - Error message container (class: error-msg)

    Test Scenarios to Cover:
    1. Successful login with valid credentials
       - Navigate to /login
       - Enter valid email/password
       - Click login
       - Verify redirect to /dashboard
       - Verify user name displayed in header

    2. Failed login with invalid password
       - Enter valid email but wrong password
       - Verify error message "Invalid credentials"
       - Verify user stays on login page

    3. Failed login with non-existent email
       - Enter email that doesn't exist
       - Verify appropriate error message

    4. Empty fields validation
       - Try to submit with empty email
       - Try to submit with empty password
       - Verify validation messages

    5. Remember me functionality
       - Login with "remember me" checked
       - Close browser
       - Reopen - verify still logged in

    6. Forgot password flow
       - Click forgot password link
       - Verify redirect to /forgot-password
       - Enter email
       - Verify confirmation message

    Technical Requirements:
    - Use Page Object Model pattern
    - Add custom commands for login
    - Include proper waits and assertions
    - Add data-testid selectors
    - Include before/after hooks
    - Use fixtures for test data
    - Add proper error handling

    File Structure:
    cypress/
      e2e/
        login.cy.js
      support/
        commands.js
        page-objects/
          LoginPage.js
      fixtures/
        users.json
    """

    print("\n[AGENT] Starting task...\n")

    # Executar tarefa
    response = agent.chat(task, verbose=True)

    print("\n" + "=" * 70)
    print("RESULTADO FINAL")
    print("=" * 70)
    print(response)

    # Mostrar estatísticas
    print("\n" + "=" * 70)
    print("ESTATÍSTICAS")
    print("=" * 70)
    status = agent.get_status()
    print(f"Comandos executados: {status['commands_executed']}")
    print(f"Mensagens trocadas: {status['conversation_length']}")
    print(f"Workspace: {status['workspace']}")

    print("\n" + "=" * 70)
    print("PRÓXIMOS PASSOS")
    print("=" * 70)
    print("1. Revisar os arquivos criados em test-project/cypress/")
    print("2. Ajustar seletores conforme sua aplicação real")
    print("3. Rodar: npx cypress run --spec cypress/e2e/login.cy.js")
    print("4. Integrar no CI/CD pipeline")

if __name__ == "__main__":
    main()
