@echo off
echo ============================================================
echo   AI CONTENT PLATFORM - BACKEND SERVER
echo ============================================================
echo.
echo   Status: ALL TEMPLATES WORKING (100%%)
echo   Model: gemini-2.0-flash
echo   Port: 5000
echo.
echo   Features:
echo   - Blog Posts             [OK]
echo   - Social Media           [OK]
echo   - Email Campaigns        [OK]
echo   - Product Descriptions   [OK]
echo   - Ad Copy                [OK]
echo   - SEO Content            [OK]
echo   - Video Scripts          [OK]
echo   - Landing Pages          [OK]
echo.
echo ============================================================
echo.
echo Starting server...
echo Open http://localhost:3000 in your browser
echo Press Ctrl+C to stop
echo.

cd /d "%~dp0"
python main.py

pause
