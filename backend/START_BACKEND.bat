@echo off
echo ============================================================
echo   Starting AI Content Platform Backend
echo ============================================================
echo.
echo Model: gemini-2.5-flash
echo Port: 5000
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
python main.py

pause
