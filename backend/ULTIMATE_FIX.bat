@echo off
echo ============================================
echo  ULTIMATE FIX - Bcrypt Issue
echo ============================================
echo.

echo Step 1: Uninstalling old bcrypt packages...
pip uninstall passlib bcrypt -y

echo.
echo Step 2: Installing fresh dependencies...
pip install -r requirements.txt

echo.
echo Step 3: Testing...
python test_backend.py

echo.
echo ============================================
echo  Press any key to start server
echo ============================================
pause

python start.py
