"""
Exemplo 3: Debugar e corrigir testes que estão falhando
Caso de uso real: testes quebraram após mudanças no código
"""

from agent import QAAgent

def main():
    agent = QAAgent(
        model="qa-reviewer",
        workspace_dir="../tests",  # Diretório com seus testes reais
        max_iterations=25
    )

    print("=" * 70)
    print("EXEMPLO 3: Debugging e Correção Automática de Testes")
    print("=" * 70)

    task = """
    Help me fix failing tests in this project. Follow this process:

    STEP 1: RUN TESTS
    Execute the test suite using: npm test
    Capture the full output including error messages and stack traces.

    STEP 2: ANALYZE FAILURES
    For each failing test:
    - Identify the test file
    - Read the test code
    - Analyze the error message
    - Classify the error type:
      • Timing issue (async/await, promises)
      • Selector changed (DOM elements)
      • API response changed
      • Assertion incorrect
      • Test data issue
      • Environment issue

    STEP 3: READ RELATED CODE
    For each failure:
    - Read the test file
    - Read any page objects or helpers used
    - Check fixture data if applicable

    STEP 4: APPLY FIXES
    Fix each issue using appropriate strategy:

    Timing Issues:
    - Add proper async/await
    - Add explicit waits
    - Increase timeouts if needed

    Selector Issues:
    - Update selectors to match new DOM
    - Use data-testid if available
    - Make selectors more robust

    API Changes:
    - Update request/response assertions
    - Update mock data
    - Adjust schema validations

    Assertion Issues:
    - Fix expected values
    - Update matchers
    - Add missing assertions

    STEP 5: VERIFY FIXES
    After fixing, run tests again: npm test
    Ensure all tests pass.

    STEP 6: GENERATE REPORT
    Create a file called 'test-fix-report.md' with:
    - Total tests before: X
    - Failing tests: Y
    - Fixed tests: Z
    - Remaining issues: W
    - List of changes made
    - Recommendations for preventing similar issues

    IMPORTANT:
    - Make minimal changes - only fix what's broken
    - Don't refactor working code
    - Preserve test coverage
    - Keep test intent the same
    - Add comments explaining non-obvious fixes
    """

    print("\n[AGENT] Analyzing and fixing tests...\n")

    response = agent.chat(task, verbose=True)

    print("\n" + "=" * 70)
    print("RESULTADO")
    print("=" * 70)
    print(response)

    print("\n" + "=" * 70)
    print("ARQUIVOS MODIFICADOS")
    print("=" * 70)
    print("Verifique:")
    print("- ../tests/ (arquivos de teste corrigidos)")
    print("- test-fix-report.md (relatório detalhado)")

if __name__ == "__main__":
    main()
