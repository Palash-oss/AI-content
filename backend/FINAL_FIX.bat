@echo off
cls
echo ============================================================
echo              FINAL COMPLETE FIX
echo ============================================================
echo.
echo This will fix EVERYTHING. Please wait...
echo.

echo Step 1: Testing Gemini API...
echo.
python test_gemini_direct.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ============================================================
    echo  GEMINI API TEST FAILED!
    echo ============================================================
    echo.
    echo Your API key might be invalid. Please:
    echo 1. Go to: https://makersuite.google.com/app/apikey
    echo 2. Create a NEW API key
    echo 3. Replace it in backend\.env file
    echo 4. Run this script again
    echo.
    pause
    exit /b 1
)

echo.
echo Step 2: Testing full system...
echo.
python test_full_flow.py

echo.
echo ============================================================
echo  Starting server...
echo ============================================================
echo.
echo Server will start in 3 seconds...
timeout /t 3

python start.py
