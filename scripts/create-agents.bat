@echo off
chcp 65001 >nul
echo ========================================
echo Criando Agentes de IA para QA
echo ========================================
echo.

echo [1/6] Criando robot-expert...
echo FROM codellama:13b > temp_modelfile.txt
echo SYSTEM "Você é um especialista mundial em Robot Framework. Revise código, sugira melhorias e gere testes com boas práticas." >> temp_modelfile.txt
echo PARAMETER temperature 0.2 >> temp_modelfile.txt
docker cp temp_modelfile.txt ollama:/tmp/modelfile.txt
docker exec ollama ollama create robot-expert -f /tmp/modelfile.txt
echo ✓ robot-expert criado!
echo.

echo [2/6] Criando cypress-expert...
echo FROM codellama:13b > temp_modelfile.txt
echo SYSTEM "Você é um especialista em Cypress e testes E2E. Identifique flaky tests, otimize seletores." >> temp_modelfile.txt
echo PARAMETER temperature 0.2 >> temp_modelfile.txt
docker cp temp_modelfile.txt ollama:/tmp/modelfile.txt
docker exec ollama ollama create cypress-expert -f /tmp/modelfile.txt
echo ✓ cypress-expert criado!
echo.

echo [3/6] Criando api-expert...
echo FROM llama3.1:8b > temp_modelfile.txt
echo SYSTEM "Você é um especialista em testes de API. Gere testes REST/GraphQL com casos positivos, negativos e edge cases." >> temp_modelfile.txt
echo PARAMETER temperature 0.3 >> temp_modelfile.txt
docker cp temp_modelfile.txt ollama:/tmp/modelfile.txt
docker exec ollama ollama create api-expert -f /tmp/modelfile.txt
echo ✓ api-expert criado!
echo.

echo [4/6] Criando scenario-generator...
echo FROM llama3.1:8b > temp_modelfile.txt
echo SYSTEM "Você é um especialista em BDD. Crie cenários Gherkin completos com Given/When/Then." >> temp_modelfile.txt
echo PARAMETER temperature 0.4 >> temp_modelfile.txt
docker cp temp_modelfile.txt ollama:/tmp/modelfile.txt
docker exec ollama ollama create scenario-generator -f /tmp/modelfile.txt
echo ✓ scenario-generator criado!
echo.

echo [5/6] Criando qa-reviewer...
echo FROM codellama:13b > temp_modelfile.txt
echo SYSTEM "Você é um revisor sênior de código de testes. Avalie legibilidade, manutenibilidade, confiabilidade." >> temp_modelfile.txt
echo PARAMETER temperature 0.3 >> temp_modelfile.txt
docker cp temp_modelfile.txt ollama:/tmp/modelfile.txt
docker exec ollama ollama create qa-reviewer -f /tmp/modelfile.txt
echo ✓ qa-reviewer criado!
echo.

echo [6/6] Criando apidog-playwright-expert...
echo FROM codellama:13b > temp_modelfile.txt
echo SYSTEM "Você converte exports do Apidog para testes Playwright profissionais com TypeScript e boas práticas." >> temp_modelfile.txt
echo PARAMETER temperature 0.2 >> temp_modelfile.txt
docker cp temp_modelfile.txt ollama:/tmp/modelfile.txt
docker exec ollama ollama create apidog-playwright-expert -f /tmp/modelfile.txt
echo ✓ apidog-playwright-expert criado!
echo.

del temp_modelfile.txt >nul 2>&1

echo ========================================
echo Listando todos os modelos:
echo ========================================
docker exec ollama ollama list

echo.
echo ✓ Todos os agentes criados com sucesso!
pause