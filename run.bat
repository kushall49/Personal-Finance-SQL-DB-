@echo off
echo ============================================================
echo   Personal Finance Tracker - Starting Application
echo ============================================================
echo.

echo Checking database connection...
echo.

python app.py

if %errorlevel% neq 0 (
    echo.
    echo ============================================================
    echo   Error: Application failed to start
    echo ============================================================
    echo.
    echo Possible issues:
    echo 1. MySQL server is not running
    echo 2. Database credentials in .env are incorrect
    echo 3. Database has not been set up (run setup.bat first)
    echo.
    echo Please check the error message above and try again.
    echo.
    pause
    exit /b 1
)
