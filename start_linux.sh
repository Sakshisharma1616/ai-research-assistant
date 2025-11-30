#!/bin/bash

echo "🔬 AI Research Assistant - Linux Startup"
echo "========================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Please install Python 3.10+"
    echo "Run: sudo apt update && sudo apt install python3 python3-pip"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.10"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "❌ Python $PYTHON_VERSION found. Python 3.10+ required."
    exit 1
fi

echo "✅ Python $PYTHON_VERSION found"

# Check if requirements are installed
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "📦 Installing requirements..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install requirements"
        exit 1
    fi
fi

echo "✅ Dependencies installed"

# Check for API key
if [ ! -f ".env" ]; then
    echo ""
    echo "🔑 Google AI API Key Setup"
    echo "=========================="
    echo "For enhanced AI features, you need a Google AI API key."
    echo "Get it from: https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Enter your Google AI API key (or press Enter to skip): " api_key
    
    if [ ! -z "$api_key" ]; then
        echo "GOOGLE_API_KEY=$api_key" > .env
        echo "✅ API key saved to .env file"
    else
        echo "⚠️  Running without API key (limited features)"
    fi
fi

echo ""
echo "🚀 Starting AI Research Assistant..."
echo "Access at: http://localhost:8501"
echo "Press Ctrl+C to stop"
echo ""

# Start Streamlit
python3 -m streamlit run ui/streamlit_app.py --server.headless true
