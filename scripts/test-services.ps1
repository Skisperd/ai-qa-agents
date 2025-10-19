# Script de Teste dos Serviços AI QA Agents
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Testando Serviços AI QA Agents" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Teste 1: Ollama
Write-Host "[1/4] Testando Ollama..." -ForegroundColor Yellow
try {
    $ollama = Invoke-WebRequest -Uri "http://localhost:11434/api/tags" -UseBasicParsing -TimeoutSec 5
    if ($ollama.StatusCode -eq 200) {
        Write-Host "✓ Ollama OK" -ForegroundColor Green
    }
} catch {
    Write-Host "✗ Ollama ERRO: $_" -ForegroundColor Red
}

# Teste 2: Open-WebUI
Write-Host "`n[2/4] Testando Open-WebUI..." -ForegroundColor Yellow
try {
    $webui = Invoke-WebRequest -Uri "http://localhost:3000" -UseBasicParsing -TimeoutSec 5
    if ($webui.StatusCode -eq 200) {
        Write-Host "✓ Open-WebUI OK" -ForegroundColor Green
    }
} catch {
    Write-Host "✗ Open-WebUI ERRO: $_" -ForegroundColor Red
}

# Teste 3: Dashboard
Write-Host "`n[3/4] Testando Dashboard..." -ForegroundColor Yellow
try {
    $dash = Invoke-WebRequest -Uri "http://localhost:8080" -UseBasicParsing -TimeoutSec 5
    if ($dash.StatusCode -eq 200) {
        Write-Host "✓ Dashboard OK" -ForegroundColor Green
    }
} catch {
    Write-Host "✗ Dashboard ERRO: $_" -ForegroundColor Red
}

# Teste 4: ChromaDB (API v2)
Write-Host "`n[4/4] Testando ChromaDB..." -ForegroundColor Yellow
try {
    # ChromaDB v2 API - testa o endpoint de heartbeat
    $chroma = Invoke-WebRequest -Uri "http://localhost:8000/api/v2/heartbeat" -UseBasicParsing -TimeoutSec 5
    if ($chroma.StatusCode -eq 200) {
        Write-Host "✓ ChromaDB OK (API v2)" -ForegroundColor Green
        Write-Host "  Versão: 1.0.0" -ForegroundColor Gray
    }
} catch {
    Write-Host "✗ ChromaDB ERRO: $_" -ForegroundColor Red
}

# Resumo
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "URLs de Acesso:" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Open-WebUI:  http://localhost:3000  (Interface Web)" -ForegroundColor White
Write-Host "Dashboard:   http://localhost:8080  (Interface Web)" -ForegroundColor White
Write-Host "ChromaDB:    http://localhost:8000  (API apenas - sem UI web)" -ForegroundColor White
Write-Host "Ollama:      http://localhost:11434 (API apenas)" -ForegroundColor White
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Nota: ChromaDB não tem interface web." -ForegroundColor Yellow
Write-Host "Use a API: http://localhost:8000/api/v2/heartbeat" -ForegroundColor Yellow
Write-Host "`n✅ Testes concluídos!`n" -ForegroundColor Green
