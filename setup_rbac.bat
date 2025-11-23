@echo off
REM Setup Script for Personal Finance Tracker with RBAC
REM This script installs dependencies and runs the enhanced application

echo ========================================
echo Personal Finance Tracker - RBAC Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/4] Creating virtual environment...
if not exist ".venv" (
    python -m venv .venv
    echo Virtual environment created successfully
) else (
    echo Virtual environment already exists
)
echo.

echo [2/4] Activating virtual environment...
call .venv\Scripts\activate.bat
echo.

echo [3/4] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
echo.

echo [4/4] Installation complete!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application:
echo   1. Run: run_rbac.bat
echo   2. Open browser: http://localhost:5000/templates/login.html
echo.
echo Demo Credentials:
echo   Admin: admin / Admin123!
echo   User:  john_doe / Student123!
echo.
pause
