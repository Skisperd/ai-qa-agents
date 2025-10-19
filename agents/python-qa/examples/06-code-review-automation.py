"""
Exemplo 6: Code Review Automatizado de Testes
Identifica problemas, anti-patterns e sugere melhorias
"""

from agent import QAAgent

def main():
    agent = QAAgent(
        model="qa-reviewer",
        workspace_dir="../",  # Root do projeto
        max_iterations=30
    )

    print("=" * 70)
    print("EXEMPLO 6: Code Review Automatizado de Testes")
    print("=" * 70)

    task = """
    Perform a comprehensive code review of all test files in this project.

    SCOPE:
    - Search for all test files in: tests/, cypress/, __tests__/
    - Include: *.test.js, *.spec.js, *.test.ts, *.spec.ts, *.robot

    REVIEW CHECKLIST:

    1. ANTI-PATTERNS TO DETECT:

    Sleep/Fixed Waits:
    - Identify hardcoded sleeps (sleep, wait, delay)
    - Flag: "Use explicit waits instead of sleep(5000)"

    Flaky Tests:
    - Tests without proper waits
    - Race conditions
    - Non-deterministic assertions
    - Time-dependent tests

    Poor Selectors:
    - Generic selectors (.btn, .input)
    - Complex CSS paths
    - XPath with indices
    - Recommend: data-testid, semantic selectors

    Missing Assertions:
    - Tests without expect/assert
    - Tests that only check navigation
    - Missing error validations

    Code Duplication:
    - Repeated test setup
    - Duplicated helper functions
    - Copy-pasted test cases

    Bad Practices:
    - Console.log in tests
    - Commented out tests
    - No test descriptions
    - Magic numbers/strings
    - Tests depending on execution order
    - Shared state between tests

    2. CODE QUALITY CHECKS:

    Structure:
    ✓ AAA pattern (Arrange-Act-Assert)
    ✓ Single responsibility per test
    ✓ Descriptive test names
    ✓ Proper grouping (describe blocks)

    Error Handling:
    ✓ Try-catch where appropriate
    ✓ Cleanup in finally blocks
    ✓ Proper error messages

    Performance:
    ✓ Reasonable test timeouts
    ✓ No unnecessary waits
    ✓ Parallel execution safe

    Maintainability:
    ✓ DRY principle
    ✓ Clear variable names
    ✓ Helper functions extracted
    ✓ Page objects used

    3. COVERAGE ANALYSIS:

    Check for:
    - Happy path coverage
    - Error scenario coverage
    - Edge cases coverage
    - Boundary value testing
    - Security testing (XSS, SQL injection)

    4. DOCUMENTATION:

    Verify:
    - Test purpose documented
    - Complex logic commented
    - Setup/teardown explained
    - Data fixtures documented

    5. GENERATE COMPREHENSIVE REPORT:

    Create: code-review-report.md with:

    ## Executive Summary
    - Total files reviewed: X
    - Total tests: Y
    - Issues found: Z
    - Critical issues: N

    ## Critical Issues (Fix Immediately)
    1. [File:Line] Description
       Recommendation: ...

    ## High Priority Issues
    ...

    ## Medium Priority Issues
    ...

    ## Low Priority Issues
    ...

    ## Code Quality Score
    - Structure: 8/10
    - Maintainability: 7/10
    - Coverage: 6/10
    - Overall: 7/10

    ## Detailed Findings

    ### Anti-Patterns Found
    - sleep() usage: 15 occurrences
      Files: test1.js:45, test2.js:78...
      Fix: Use cy.wait('@apiCall') or waitFor()

    ### Missing Test Coverage
    - Error scenarios: 40% covered
    - Edge cases: 30% covered
    Recommendations: Add tests for...

    ### Refactoring Opportunities
    1. Extract common setup to beforeEach
       Affected files: [list]
       Example refactoring: [code]

    ### Security Concerns
    - No XSS validation tests
    - Missing authentication tests
    - SQL injection not tested

    ## Quick Wins (Easy fixes)
    1. Remove 23 console.log statements
    2. Enable 8 commented tests
    3. Add missing assertions (12 tests)

    ## Recommendations
    1. Implement Page Object Model
    2. Add pre-commit hooks
    3. Set up test coverage reporting
    4. Create testing guidelines doc

    ## Sample Refactoring

    Before:
    ```javascript
    test('login test', () => {
      cy.visit('/login')
      cy.get('.email').type('test@test.com')
      cy.get('.password').type('password')
      cy.get('.submit').click()
      cy.wait(3000) // Bad!
      cy.url().should('include', '/dashboard')
    })
    ```

    After:
    ```javascript
    test('should login successfully with valid credentials', () => {
      loginPage.visit()
      loginPage.enterEmail('test@test.com')
      loginPage.enterPassword('password')
      loginPage.submit()
      loginPage.waitForNavigation()
      expect(cy.url()).to.include('/dashboard')
      expect(dashboardPage.welcomeMessage).to.be.visible
    })
    ```

    IMPORTANT:
    - Be thorough but constructive
    - Prioritize issues by severity
    - Provide concrete examples
    - Include code snippets for fixes
    - Focus on actionable feedback
    """

    print("\n[AGENT] Performing comprehensive code review...\n")

    response = agent.chat(task, verbose=True)

    print("\n" + "=" * 70)
    print("RESULTADO")
    print("=" * 70)
    print(response)

    print("\n" + "=" * 70)
    print("RELATÓRIO GERADO")
    print("=" * 70)
    print("Verifique: code-review-report.md")
    print("\nPróximos passos:")
    print("1. Revisar issues críticos primeiro")
    print("2. Criar issues no backlog para melhorias")
    print("3. Implementar Quick Wins")
    print("4. Planejar refactoring gradual")

if __name__ == "__main__":
    main()
