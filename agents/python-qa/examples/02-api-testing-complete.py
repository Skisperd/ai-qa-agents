"""
Exemplo 2: Criar testes de API completos (REST + validações)
Demonstra como testar APIs com diversos cenários
"""

from agent import QAAgent

def main():
    agent = QAAgent(
        model="api-expert",
        workspace_dir="./api-tests",
        max_iterations=20
    )

    print("=" * 70)
    print("EXEMPLO 2: Suite Completa de Testes de API")
    print("=" * 70)

    task = """
    Create comprehensive API tests for a User Management API with these endpoints:

    ENDPOINTS:

    1. POST /api/users (Create User)
       Request: { name, email, password }
       Response 201: { id, name, email, createdAt, token }

    2. GET /api/users/:id (Get User)
       Response 200: { id, name, email, createdAt }

    3. PUT /api/users/:id (Update User)
       Request: { name?, email? }
       Response 200: { id, name, email, updatedAt }

    4. DELETE /api/users/:id (Delete User)
       Response 204: (no content)

    5. POST /api/auth/login (Login)
       Request: { email, password }
       Response 200: { token, user }

    TEST SCENARIOS TO CREATE:

    For POST /api/users:
    ✅ Valid user creation
    ❌ Duplicate email (409)
    ❌ Missing required fields (400)
    ❌ Invalid email format (400)
    ❌ Weak password (400)
    ❌ SQL injection attempts (400)
    ❌ XSS in name field (400)
    ✅ Special characters in name

    For GET /api/users/:id:
    ✅ Get existing user
    ❌ Non-existent ID (404)
    ❌ Invalid ID format (400)
    ❌ Unauthorized access (401)

    For PUT /api/users/:id:
    ✅ Update name only
    ✅ Update email only
    ✅ Update both fields
    ❌ Update to existing email (409)
    ❌ Unauthorized (401)
    ❌ Update other user (403)

    For DELETE /api/users/:id:
    ✅ Delete own user
    ❌ Delete other user (403)
    ❌ Non-existent user (404)

    For POST /api/auth/login:
    ✅ Valid credentials
    ❌ Wrong password (401)
    ❌ Non-existent email (401)
    ❌ Missing fields (400)

    TECHNICAL REQUIREMENTS:

    1. Use Supertest + Jest
    2. Create helper functions for:
       - Creating test users
       - Generating auth tokens
       - Cleanup after tests

    3. Schema validation using Joi or Zod
    4. Test data in separate fixtures
    5. Environment variables for API URL
    6. Proper async/await handling
    7. Before/After hooks for setup/teardown
    8. Group tests by endpoint
    9. Add response time assertions (<200ms)
    10. Include integration tests for flows:
        - Register → Login → Update Profile → Delete

    FILE STRUCTURE:
    tests/
      api/
        users.test.js
        auth.test.js
        integration.test.js
      helpers/
        api-client.js
        test-data.js
      fixtures/
        users.json
      schemas/
        user-schema.js

    Use this base URL: http://localhost:3000
    """

    print("\n[AGENT] Creating comprehensive API tests...\n")

    response = agent.chat(task, verbose=True)

    print("\n" + "=" * 70)
    print("RESULTADO")
    print("=" * 70)
    print(response)

    print("\n" + "=" * 70)
    print("COMO EXECUTAR")
    print("=" * 70)
    print("cd api-tests")
    print("npm install supertest jest")
    print("npm test")

if __name__ == "__main__":
    main()
