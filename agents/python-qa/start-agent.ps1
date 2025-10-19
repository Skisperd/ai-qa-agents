# PowerShell launcher for QA Agent

Write-Host "========================================"  -ForegroundColor Cyan
Write-Host "   QA Autonomous Agent Launcher" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Check Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found! Install Python 3.8+" -ForegroundColor Red
    exit 1
}

# Check dependencies
try {
    python -c "import requests" 2>$null
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} catch {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
}

# Check Ollama
Write-Host "`nChecking Ollama connection..." -ForegroundColor Yellow
$ollamaRunning = docker ps | Select-String "ollama"

if (-not $ollamaRunning) {
    Write-Host "⚠ Ollama not running. Starting..." -ForegroundColor Yellow
    Set-Location ..
    docker-compose up -d ollama
    Set-Location qa-agent
    Start-Sleep -Seconds 5
    Write-Host "✓ Ollama started" -ForegroundColor Green
} else {
    Write-Host "✓ Ollama is running" -ForegroundColor Green
}

# Start agent
Write-Host "`nStarting QA Agent...`n" -ForegroundColor Cyan
python cli.py $args
