#!/bin/bash

# Prompt Generator - Linux/Mac Run Script

echo "============================================================================"
echo "Prompt Generator - Starting Application"
echo "============================================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating Python virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

# Install requirements
echo ""
echo "Checking dependencies..."
pip install -q -r requirements.txt
if [ $? -ne 0 ]; then
    echo "WARNING: Some dependencies may not have installed correctly"
fi

# Check if Ollama is running
echo ""
echo "Checking Ollama connection..."
python3 -c "import requests; requests.get('http://localhost:11434/api/tags', timeout=2)" > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo ""
    echo "WARNING: Ollama is not running!"
    echo ""
    echo "Please start Ollama in another terminal:"
    echo "  ollama serve"
    echo ""
    echo "For model availability, run:"
    echo "  ollama list"
    echo ""
    echo "To pull llama3.1:latest, run:"
    echo "  ollama pull llama3.1:latest"
    echo ""
fi

# Start Streamlit application
echo ""
echo "============================================================================"
echo "Starting Streamlit application..."
echo "Opening: http://localhost:8501"
echo "============================================================================"
echo ""
streamlit run src/app.py
