@echo off
REM Prompt Generator - Windows Run Script

echo ============================================================================
echo Prompt Generator - Starting Application
echo ============================================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    echo.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo.
    echo Creating Python virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Install requirements
echo.
echo Checking dependencies...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo WARNING: Some dependencies may not have installed correctly
)

REM Check if Ollama is running
echo.
echo Checking Ollama connection...
python -c "import requests; requests.get('http://localhost:11434/api/tags', timeout=2)" >nul 2>&1
if errorlevel 1 (
    echo.
    echo WARNING: Ollama is not running!
    echo.
    echo Please start Ollama in another terminal:
    echo   ollama serve
    echo.
    echo For model availability, run:
    echo   ollama list
    echo.
    echo To pull llama3.1:latest, run:
    echo   ollama pull llama3.1:latest
    echo.
    pause
)

REM Start Streamlit application
echo.
echo ============================================================================
echo Starting Streamlit application...
echo Opening: http://localhost:8501
echo ============================================================================
echo.
streamlit run src\app.py

pause
