@echo off
REM Quick launcher for QA Agent

echo ========================================
echo     QA Autonomous Agent Launcher
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found! Please install Python 3.8+
    pause
    exit /b 1
)

REM Check if requirements are installed
python -c "import requests" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Check if Ollama is running
echo Checking Ollama connection...
docker ps | findstr ollama >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Ollama container not found!
    echo Starting Ollama...
    cd ..
    docker-compose up -d ollama
    cd qa-agent
    timeout /t 5 /nobreak >nul
)

echo.
echo Starting QA Agent...
echo.

REM Start the agent
python cli.py %*
