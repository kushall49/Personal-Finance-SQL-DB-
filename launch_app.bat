@echo off
REM Launch Personal Finance Tracker in Browser

echo.
echo ========================================
echo   Personal Finance Tracker - RBAC
echo ========================================
echo.

REM Kill any existing Python processes
echo Stopping any existing server...
taskkill /F /IM python.exe /T >nul 2>&1

REM Install required dependencies if missing
echo Checking dependencies...
python -c "import jwt" 2>nul
if errorlevel 1 (
    echo Installing PyJWT...
    pip install PyJWT -q
)
python -c "import bcrypt" 2>nul
if errorlevel 1 (
    echo Installing bcrypt...
    pip install bcrypt -q
)

echo Starting server...
start "Finance Tracker Server" /MIN cmd /c "python app_rbac.py"

echo Waiting for server to initialize...
timeout /t 5 /nobreak >nul

echo Opening in browser...
start http://localhost:5000/login

echo.
echo ========================================
echo   Application is running!
echo ========================================
echo.
echo Server: http://localhost:5000
echo Login Page: http://localhost:5000/login
echo.
echo Demo Credentials:
echo.
echo   ADMIN (Teacher):
echo   Username: admin
echo   Password: Admin123!
echo.
echo   USER (Student):
echo   Username: john_doe
echo   Password: Student123!
echo.
echo Press any key to stop the server...
pause >nul

echo.
echo Stopping server...
taskkill /F /IM python.exe /T >nul 2>&1
echo Server stopped.
echo.
