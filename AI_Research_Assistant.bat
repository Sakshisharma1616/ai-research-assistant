@echo off
setlocal enabledelayedexpansion
title AI Research Assistant

echo 🔬 AI Research Assistant
echo =======================

REM Change to script directory
cd /d "%~dp0"

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Install from python.org
    pause
    exit /b 1
)

REM Install requirements if needed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing...
    pip install -r requirements.txt
)

REM Check API key
if not exist ".env" (
    echo.
    echo 🔑 API Key Setup (Optional)
    set /p api_key="Google AI API Key (Enter to skip): "
    if not "!api_key!"=="" (
        echo GOOGLE_API_KEY=!api_key! > .env
    )
)

echo.
echo 🚀 Starting... Access: http://localhost:8501
python -m streamlit run ui/streamlit_app.py

pause
