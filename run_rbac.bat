@echo off
REM Run Script for Personal Finance Tracker with RBAC

echo ========================================
echo Personal Finance Tracker with RBAC
echo ========================================
echo.

REM Activate virtual environment
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found
    echo Please run setup_rbac.bat first
    pause
    exit /b 1
)

echo Starting Flask server with RBAC...
echo.
echo Server will be available at: http://localhost:5000
echo Login page: http://localhost:5000/templates/login.html
echo.
echo Demo Credentials:
echo   Admin (Teacher): admin / Admin123!
echo   User (Student):  john_doe / Student123!
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app_rbac.py

pause
