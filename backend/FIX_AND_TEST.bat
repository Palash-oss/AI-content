@echo off
echo ============================================
echo  COMPLETE FIX - Registration Issue
echo ============================================
echo.

echo Step 1: Installing ALL dependencies...
pip install -r requirements.txt
pip install requests

echo.
echo Step 2: Testing backend...
echo.
python test_backend.py

echo.
echo ============================================
echo If test passed, press any key to start server
echo ============================================
pause

echo.
echo Starting server...
python start.py
