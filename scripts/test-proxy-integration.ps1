# Script de Teste de Integracao do Proxy
# Verifica se dashboard captura requisicoes do Continue.dev

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "TESTE DE INTEGRACAO PROXY + DASHBOARD" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Teste 1: Proxy esta respondendo?
Write-Host "[1/5] Testando proxy..." -ForegroundColor Yellow
try {
    $proxyTest = Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -TimeoutSec 5
    Write-Host "    OK Proxy respondendo" -ForegroundColor Green
    Write-Host "    Modelos: $($proxyTest.models.Count)" -ForegroundColor Gray
}
catch {
    Write-Host "    ERRO Proxy nao responde" -ForegroundColor Red
    Write-Host "    Erro: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Teste 2: Dashboard esta respondendo?
Write-Host "[2/5] Testando dashboard..." -ForegroundColor Yellow
try {
    $dashTest = Invoke-WebRequest -Uri "http://localhost:8080" -TimeoutSec 5
    Write-Host "    OK Dashboard respondendo" -ForegroundColor Green
}
catch {
    Write-Host "    ERRO Dashboard nao responde" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Teste 3: Fazer requisicao via proxy (simula Continue.dev)
Write-Host "[3/5] Simulando requisicao do Continue.dev..." -ForegroundColor Yellow

$body = @{
    model = "cypress-expert"
    prompt = "Responda apenas: OK"
    stream = $false
} | ConvertTo-Json

try {
    $requestStart = Get-Date
    $response = Invoke-RestMethod -Uri "http://localhost:11434/api/generate" -Method POST -ContentType "application/json" -Body $body -TimeoutSec 30

    $elapsed = (Get-Date) - $requestStart
    Write-Host "    OK Requisicao completada" -ForegroundColor Green
    Write-Host "    Tempo: $($elapsed.TotalSeconds)s" -ForegroundColor Gray
    Write-Host "    Resposta: $($response.response)" -ForegroundColor Gray
}
catch {
    Write-Host "    ERRO na requisicao" -ForegroundColor Red
    Write-Host "    $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Teste 4: Verificar se proxy salvou stats
Write-Host "[4/5] Verificando stats no proxy..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

try {
    $statsContent = docker exec ollama-proxy cat /app/stats.json 2>$null | Out-String
    if ($statsContent -and $statsContent.Trim()) {
        $stats = $statsContent | ConvertFrom-Json
        if ($stats.'cypress-expert') {
            $cypressStats = $stats.'cypress-expert'
            Write-Host "    OK Stats salvas!" -ForegroundColor Green
            Write-Host "    Total requests: $($cypressStats.total_requests)" -ForegroundColor Gray
            Write-Host "    Total tokens: $($cypressStats.total_tokens)" -ForegroundColor Gray
            Write-Host "    Avg time: $($cypressStats.avg_response_time)s" -ForegroundColor Gray
        }
        else {
            Write-Host "    AVISO Stats vazias (pode levar alguns segundos)" -ForegroundColor Yellow
        }
    }
    else {
        Write-Host "    AVISO Arquivo de stats nao existe ainda" -ForegroundColor Yellow
    }
}
catch {
    Write-Host "    AVISO Erro ao ler stats: $_" -ForegroundColor Yellow
}

Write-Host ""

# Teste 5: Dashboard consegue ler stats?
Write-Host "[5/5] Verificando se dashboard le stats..." -ForegroundColor Yellow
try {
    $dashboardAgents = Invoke-RestMethod -Uri "http://localhost:8080/api/agents" -TimeoutSec 5

    $cypressAgent = $dashboardAgents | Where-Object { $_.name -eq "cypress-expert" }

    if ($cypressAgent -and $cypressAgent.total_requests -gt 0) {
        Write-Host "    OK Dashboard lendo stats corretamente!" -ForegroundColor Green
        Write-Host "    Requests visiveis: $($cypressAgent.total_requests)" -ForegroundColor Gray
        Write-Host "    Tokens: $($cypressAgent.total_tokens)" -ForegroundColor Gray
        Write-Host "    Tempo medio: $($cypressAgent.avg_response_time)s" -ForegroundColor Gray
    }
    else {
        Write-Host "    AVISO Dashboard ainda nao mostrou stats" -ForegroundColor Yellow
        Write-Host "    Tente recarregar: docker-compose restart dashboard" -ForegroundColor Yellow
    }
}
catch {
    Write-Host "    ERRO ao buscar stats do dashboard" -ForegroundColor Red
    Write-Host "    $_" -ForegroundColor Red
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "TESTE CONCLUIDO!" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Proximos passos:" -ForegroundColor Yellow
Write-Host "1. Abra http://localhost:8080 no navegador" -ForegroundColor White
Write-Host "2. Use Continue.dev no VS Code (Ctrl+L)" -ForegroundColor White
Write-Host "3. Veja as estatisticas aparecerem no dashboard!" -ForegroundColor White
Write-Host ""
Write-Host "Logs uteis:" -ForegroundColor Yellow
Write-Host "  docker logs ollama-proxy --tail 50" -ForegroundColor Gray
Write-Host "  docker logs qa-dashboard --tail 50" -ForegroundColor Gray
