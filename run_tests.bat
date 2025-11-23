@echo off
REM Test Runner Script for Windows
REM Quick shortcut to run tests

echo.
echo ================================
echo   Personal Finance Tracker
echo   Test Suite Runner
echo ================================
echo.

REM Check if virtual environment exists
if exist ".venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call .venv\Scripts\activate.bat
) else (
    echo Warning: Virtual environment not found
    echo Using system Python
    echo.
)

REM Check if server is running
echo.
echo Make sure app_rbac.py is running before starting tests!
echo.
set /p CONFIRM="Is the server running? (Y/N): "

if /i not "%CONFIRM%"=="Y" (
    echo.
    echo Please start the server first:
    echo    python app_rbac.py
    echo.
    pause
    exit /b 1
)

REM Run tests
echo.
echo Starting test suite...
echo.

python run_tests.py %*

pause
