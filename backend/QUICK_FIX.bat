@echo off
echo ============================================
echo  QUICK FIX - Installing Missing Dependencies
echo ============================================
echo.

echo Step 1: Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Step 2: Starting FastAPI server...
echo.
echo ============================================
echo  Server Starting...
echo ============================================
echo.

python start.py
