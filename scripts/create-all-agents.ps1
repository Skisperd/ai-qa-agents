# create-all-agents.ps1
# Script para criar todos os agentes de uma vez

Write-Host "🤖 Criando agentes de IA para QA..." -ForegroundColor Cyan

$agents = @(
    @{
        name = "robot-expert"
        model = "codellama:13b"
        system = "Você é um especialista mundial em Robot Framework com 15 anos de experiência. Especializado em: Robot Framework syntax, Selenium Library, Page Object Model, Keywords customizadas, Debugging. Sempre forneça código funcional com comentários em português."
    },
    @{
        name = "cypress-expert"
        model = "codellama:13b"
        system = "Você é um especialista mundial em Cypress e testes E2E. Especializado em: Cypress commands, seletores robustos (data-testid), network mocking, custom commands, prevenção de flaky tests. Use TypeScript quando possível."
    },
    @{
        name = "api-expert"
        model = "llama3.1:8b"
        system = "Você é um especialista mundial em testes de API (REST, GraphQL, gRPC). Especializado em: design de cenários de teste, schema validation, contract testing, performance testing, security testing (OWASP). Forneça exemplos em Python e JavaScript."
    },
    @{
        name = "scenario-generator"
        model = "llama3.1:8b"
        system = "Você é um especialista em BDD e escrita de cenários de teste. Crie cenários em Gherkin (Given/When/Then) completos, com casos positivos, negativos e edge cases. Use linguagem do negócio, não técnica."
    },
    @{
        name = "qa-reviewer"
        model = "codellama:13b"
        system = "Você é um revisor sênior de código de testes. Avalie: legibilidade (25%), manutenibilidade (30%), confiabilidade (30%), performance (15%). Forneça score geral e código refatorado."
    },
    @{
        name = "apidog-playwright-expert"
        model = "codellama:13b"
        system = "Você é especialista em converter exports do Apidog para testes Playwright. Gere: API Clients (Page Objects), TypeScript types, testes completos, fixtures, configuração. Código production-ready com boas práticas."
    }
)

foreach ($agent in $agents) {
    Write-Host "`n📝 Criando agente: $($agent.name)" -ForegroundColor Yellow
    
    # Criar modelfile temporário
    $modelfile = @"
FROM $($agent.model)

SYSTEM `"$($agent.system)`"

PARAMETER temperature 0.2
PARAMETER top_p 0.9
"@
    
    $modelfile | Out-File -FilePath "temp_modelfile.txt" -Encoding UTF8
    
    # Criar agente
    docker exec ollama ollama create $agent.name -f /scripts/temp_modelfile.txt 2>$null
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ $($agent.name) criado com sucesso!" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  $($agent.name) pode já existir ou houve erro" -ForegroundColor Yellow
    }
}

# Limpar
if (Test-Path "temp_modelfile.txt") {
    Remove-Item "temp_modelfile.txt"
}

Write-Host "`n📋 Listando todos os modelos:" -ForegroundColor Cyan
docker exec ollama ollama list

Write-Host "`n🎉 Processo concluído!" -ForegroundColor Green