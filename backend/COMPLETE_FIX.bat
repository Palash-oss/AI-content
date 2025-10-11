@echo off
cls
echo ============================================================
echo         COMPLETE FIX - REINSTALLING EVERYTHING
echo ============================================================
echo.

echo Uninstalling old google-generativeai...
pip uninstall google-generativeai -y

echo.
echo Installing latest version...
pip install google-generativeai==0.8.0

echo.
echo Installing all other requirements...
pip install -r requirements.txt

echo.
echo ============================================================
echo  TESTING GEMINI API
echo ============================================================
echo.

python test_gemini_direct.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================================
    echo  ✅ GEMINI API WORKING! Starting server...
    echo ============================================================
    echo.
    timeout /t 3
    python start.py
) else (
    echo.
    echo ============================================================
    echo  ❌ API KEY ISSUE
    echo ============================================================
    echo.
    echo Your API key might be invalid or expired.
    echo.
    echo Please get a NEW API key:
    echo 1. Go to: https://aistudio.google.com/app/apikey
    echo 2. Click "Create API key"
    echo 3. Copy the FULL key
    echo 4. Replace in backend\.env file
    echo 5. Run this script again
    echo.
    pause
)
