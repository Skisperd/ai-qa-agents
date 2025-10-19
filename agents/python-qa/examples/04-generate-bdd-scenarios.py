"""
Exemplo 4: Gerar cenários BDD completos a partir de User Stories
Converte requisitos em Gherkin executável
"""

from agent import QAAgent

def main():
    agent = QAAgent(
        model="scenario-generator",
        workspace_dir="./features",
        max_iterations=15
    )

    print("=" * 70)
    print("EXEMPLO 4: Geração de Cenários BDD (Gherkin)")
    print("=" * 70)

    task = """
    Generate comprehensive BDD scenarios for an E-commerce Checkout feature.

    USER STORY:
    "As a customer, I want to complete my purchase by going through a checkout process
    so that I can receive my ordered items."

    ACCEPTANCE CRITERIA:

    1. Shopping Cart Review
       - User can see all items in cart
       - User can see quantities and prices
       - User can see total price
       - User can remove items
       - User can update quantities

    2. Shipping Information
       - User must provide: Name, Address, City, ZIP, Country
       - Address validation (no PO Boxes for certain items)
       - Multiple addresses (shipping vs billing)
       - Save address for future use

    3. Payment Method
       - Credit Card (Visa, Mastercard, Amex)
       - PayPal
       - Bank Transfer
       - Card validation (number, CVV, expiry)
       - Save card for future use (tokenized)

    4. Order Review
       - Review all information before confirming
       - See itemized pricing (subtotal, tax, shipping)
       - Apply discount code
       - Terms and conditions acceptance

    5. Order Confirmation
       - Order number generated
       - Confirmation email sent
       - Redirect to order tracking page

    EDGE CASES TO COVER:
    - Empty cart
    - Out of stock during checkout
    - Payment failure
    - Network error during submission
    - Invalid discount code
    - Expired credit card
    - Insufficient inventory
    - International shipping restrictions
    - Tax calculation errors
    - Multiple payment methods in one order

    GENERATE:

    1. Feature file: checkout.feature
       - Background section (common setup)
       - Happy path scenario
       - Error scenarios (at least 8)
       - Scenario Outlines for data-driven tests

    2. Feature file: discount-codes.feature
       - Valid discount codes
       - Expired codes
       - Already used codes
       - Minimum purchase requirements
       - Product-specific codes

    3. Feature file: payment-processing.feature
       - Different payment methods
       - Payment failures
       - Partial payments
       - Refunds

    FORMAT:
    - Use proper Gherkin syntax
    - Include tags (@smoke, @regression, @payment, etc)
    - Add comments explaining complex scenarios
    - Use Scenario Outline for similar scenarios with different data
    - Keep steps atomic and reusable

    EXAMPLE FORMAT:

    Feature: Checkout Process
      As a customer
      I want to complete my purchase
      So that I can receive my items

      Background:
        Given the user is logged in
        And the shopping cart has 2 items

      @smoke @happy-path
      Scenario: Successful checkout with credit card
        Given I am on the checkout page
        When I enter valid shipping information
        And I select "Credit Card" as payment method
        And I enter valid card details
        And I review and confirm the order
        Then I should see order confirmation
        And I should receive a confirmation email
        And my order should have status "Processing"

      @error-handling
      Scenario: Checkout fails with expired card
        ...
    """

    print("\n[AGENT] Generating BDD scenarios...\n")

    response = agent.chat(task, verbose=True)

    print("\n" + "=" * 70)
    print("RESULTADO")
    print("=" * 70)
    print(response)

    print("\n" + "=" * 70)
    print("PRÓXIMOS PASSOS")
    print("=" * 70)
    print("1. Revisar features/*.feature")
    print("2. Implementar step definitions")
    print("3. Executar: npx cucumber-js")

if __name__ == "__main__":
    main()
