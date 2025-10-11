@echo off
echo ============================================================
echo   Gemini API Model Fix Script
echo ============================================================
echo.
echo This script will:
echo 1. Update to use valid Gemini model (gemini-2.5-flash)
echo 2. Install required dependencies
echo 3. Test your API key
echo 4. Start the backend server
echo.
pause

cd /d "%~dp0"

echo.
echo [Step 1] Testing API key and listing available models...
echo ============================================================
python list_models.py
if errorlevel 1 (
    echo.
    echo [ERROR] Failed to list models. Your API key may be invalid!
    echo Get a new key at: https://aistudio.google.com/app/apikey
    echo.
    pause
    exit /b 1
)

echo.
echo [Step 2] Installing dependencies...
echo ============================================================
pip install --upgrade google-generativeai
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies!
    pause
    exit /b 1
)

echo.
echo [Step 3] Starting backend server...
echo ============================================================
echo Backend will start on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python main.py

pause
