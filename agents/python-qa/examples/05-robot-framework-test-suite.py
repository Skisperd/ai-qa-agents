"""
Exemplo 5: Criar suite completa de Robot Framework
Para automação de testes web com Selenium
"""

from agent import QAAgent

def main():
    agent = QAAgent(
        model="robot-expert",
        workspace_dir="./robot-tests",
        max_iterations=20
    )

    print("=" * 70)
    print("EXEMPLO 5: Suite Completa Robot Framework")
    print("=" * 70)

    task = """
    Create a complete Robot Framework test suite for an E-commerce application.

    APPLICATION UNDER TEST:
    URL: https://demo.ecommerce.com
    Features: Product browsing, cart management, checkout

    REQUIREMENTS:

    1. TEST SUITE STRUCTURE:
    robot-tests/
      Tests/
        01_Home.robot
        02_ProductCatalog.robot
        03_ShoppingCart.robot
        04_Checkout.robot
      Resources/
        common.robot
        variables.robot
      PageObjects/
        HomePage.robot
        ProductPage.robot
        CartPage.robot
        CheckoutPage.robot
      Data/
        test_data.csv
        users.txt

    2. CREATE CUSTOM KEYWORDS:

    Navigation Keywords:
    - Open Application
    - Login As User
    - Logout
    - Navigate To Section

    Product Keywords:
    - Search For Product
    - Add Product To Cart
    - Remove Product From Cart
    - Get Product Price
    - Verify Product Details

    Cart Keywords:
    - Verify Cart Item Count
    - Calculate Cart Total
    - Apply Discount Code
    - Clear Cart

    Checkout Keywords:
    - Fill Shipping Information
    - Select Payment Method
    - Complete Purchase
    - Verify Order Confirmation

    3. TEST CASES FOR EACH FILE:

    01_Home.robot:
    - TC001: Verify homepage loads successfully
    - TC002: Verify main navigation menu
    - TC003: Verify search functionality
    - TC004: Verify featured products display
    - TC005: Verify footer links

    02_ProductCatalog.robot:
    - TC006: Browse products by category
    - TC007: Filter products by price range
    - TC008: Sort products by name/price
    - TC009: View product details
    - TC010: Add product from catalog to cart

    03_ShoppingCart.robot:
    - TC011: Add single item to cart
    - TC012: Add multiple items to cart
    - TC013: Update item quantity
    - TC014: Remove item from cart
    - TC015: Verify cart total calculation
    - TC016: Apply valid discount code
    - TC017: Apply invalid discount code
    - TC018: Clear entire cart

    04_Checkout.robot:
    - TC019: Complete checkout as guest
    - TC020: Complete checkout as registered user
    - TC021: Use saved payment method
    - TC022: Use saved shipping address
    - TC023: Checkout validation (empty fields)
    - TC024: Payment failure handling
    - TC025: Order confirmation email

    4. CONFIGURATION:

    Variables (variables.robot):
    ${URL}              https://demo.ecommerce.com
    ${BROWSER}          Chrome
    ${TIMEOUT}          10s
    ${VALID_USER}       test@example.com
    ${VALID_PASSWORD}   Test123!

    5. TECHNICAL DETAILS:

    - Use SeleniumLibrary
    - Implement Page Object Model
    - Use data-driven testing with CSV
    - Add setup and teardown (Suite & Test level)
    - Include tags: @smoke, @regression, @cart, @checkout
    - Add screenshots on failure
    - Generate HTML report
    - Use variables for all selectors
    - Implement explicit waits
    - Add logging for debugging

    6. SAMPLE TEST CASE FORMAT:

    *** Test Cases ***
    TC001: Verify Homepage Loads Successfully
        [Documentation]    Verify that the homepage loads and displays correctly
        [Tags]    smoke    home
        [Setup]    Open Application
        Page Should Contain Element    ${HOME_LOGO}
        Page Should Contain    Welcome
        Title Should Be    Demo E-commerce - Home
        [Teardown]    Close Browser

    7. CREATE ALSO:

    - requirements.txt with all dependencies
    - run_tests.bat for easy execution
    - README.md with setup instructions
    """

    print("\n[AGENT] Creating Robot Framework suite...\n")

    response = agent.chat(task, verbose=True)

    print("\n" + "=" * 70)
    print("RESULTADO")
    print("=" * 70)
    print(response)

    print("\n" + "=" * 70)
    print("COMO EXECUTAR")
    print("=" * 70)
    print("pip install robotframework robotframework-seleniumlibrary")
    print("robot -d results Tests/")

if __name__ == "__main__":
    main()
