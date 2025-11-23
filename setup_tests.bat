@echo off
REM Setup Test Environment
REM Installs all testing dependencies

echo.
echo ================================
echo   Test Suite Setup
echo   Personal Finance Tracker
echo ================================
echo.

REM Check if virtual environment exists
if exist ".venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call .venv\Scripts\activate.bat
    echo.
) else (
    echo Error: Virtual environment not found!
    echo Please run setup_rbac.bat first
    echo.
    pause
    exit /b 1
)

echo Installing test dependencies...
echo.

python -m pip install pytest==7.4.3 pytest-cov==4.1.0 pytest-html==4.1.1 pytest-json-report==1.5.0 requests==2.31.0 faker==20.1.0

if errorlevel 1 (
    echo.
    echo Error: Failed to install dependencies
    echo.
    pause
    exit /b 1
)

echo.
echo ================================
echo   Setup Complete!
echo ================================
echo.
echo Test suite is ready to use.
echo.
echo To run tests:
echo   1. Start the server: python app_rbac.py
echo   2. Run tests: python run_tests.py
echo.
echo Or use the quick command: run_tests.bat
echo.

pause
