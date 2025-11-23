@echo off
REM Start server and run tests

echo.
echo ================================
echo   Starting Test Environment
echo ================================
echo.

REM Kill any existing Python processes
taskkill /F /IM python.exe /T >nul 2>&1

echo Starting server...
start /B .\.venv\Scripts\python.exe app_rbac.py

echo Waiting for server to start...
timeout /t 5 /nobreak >nul

echo.
echo Server should be running now at http://localhost:5000
echo.
echo Press any key to run smoke tests...
pause >nul

echo.
echo Running smoke tests...
echo.

.\.venv\Scripts\python.exe -m pytest -m smoke -v --tb=short

echo.
pause
