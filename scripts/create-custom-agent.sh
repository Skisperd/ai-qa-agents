#!/bin/bash
# Criar agente personalizado treinado no SEU código

# 1. Coletar exemplos do seu projeto
echo "Coletando exemplos de testes do seu projeto..."

# 2. Criar Modelfile com exemplos
cat > Modelfile.custom <<EOF
FROM cypress-expert

# Adicionar exemplos do SEU projeto como contexto
SYSTEM """
You are a Cypress expert specialized in this specific project.

PROJECT PATTERNS AND CONVENTIONS:
$(cat ../tests/examples/*.cy.js)

CUSTOM COMMANDS:
$(cat ../cypress/support/commands.js)

PAGE OBJECTS STRUCTURE:
$(cat ../cypress/page-objects/*.js)

Always follow these exact patterns when generating tests.
Use the custom commands defined above.
Follow the Page Object structure shown.
"""

PARAMETER temperature 0.7
PARAMETER top_p 0.9
EOF

# 3. Criar modelo customizado
echo "Criando modelo personalizado..."
docker exec ollama ollama create my-project-cypress-expert -f Modelfile.custom

echo "✅ Agente customizado criado: my-project-cypress-expert"
echo "Use no Continue.dev!"
