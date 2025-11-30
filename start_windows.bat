@echo off
title AI Research Assistant - Windows Startup

echo 🔬 AI Research Assistant - Windows Startup
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.10+ from python.org
    pause
    exit /b 1
)

REM Check Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found

REM Check if requirements are installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing requirements...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install requirements
        pause
        exit /b 1
    )
)

echo ✅ Dependencies installed

REM Check for API key
if not exist ".env" (
    echo.
    echo 🔑 Google AI API Key Setup
    echo ==========================
    echo For enhanced AI features, you need a Google AI API key.
    echo Get it from: https://makersuite.google.com/app/apikey
    echo.
    set /p api_key="Enter your Google AI API key (or press Enter to skip): "
    
    if not "!api_key!"=="" (
        echo GOOGLE_API_KEY=!api_key! > .env
        echo ✅ API key saved to .env file
    ) else (
        echo ⚠️  Running without API key (limited features)
    )
)

echo.
echo 🚀 Starting AI Research Assistant...
echo Access at: http://localhost:8501
echo Press Ctrl+C to stop
echo.

REM Start Streamlit
python -m streamlit run ui/streamlit_app.py --server.headless true

pause
