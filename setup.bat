@echo off
echo ============================================================
echo   Personal Finance Tracker - Setup Script
echo ============================================================
echo.

echo Step 1: Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
echo ✓ Python is installed
echo.

echo Step 2: Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

echo Step 3: MySQL Database Setup
echo.
echo Please ensure MySQL is running and you have your credentials ready.
echo.
set /p DB_HOST="Enter MySQL host (default: localhost): " || set DB_HOST=localhost
set /p DB_USER="Enter MySQL username (default: root): " || set DB_USER=root
set /p DB_PASSWORD="Enter MySQL password: "
set /p DB_NAME="Enter database name (default: finance_tracker): " || set DB_NAME=finance_tracker
echo.

echo Creating database and tables...
echo.

rem Create database using MySQL command line
mysql -h %DB_HOST% -u %DB_USER% -p%DB_PASSWORD% -e "CREATE DATABASE IF NOT EXISTS %DB_NAME%;"

rem Import schema
mysql -h %DB_HOST% -u %DB_USER% -p%DB_PASSWORD% %DB_NAME% < database\schema.sql

rem Import seed data
mysql -h %DB_HOST% -u %DB_USER% -p%DB_PASSWORD% %DB_NAME% < database\seed_data.sql

rem Import procedures
mysql -h %DB_HOST% -u %DB_USER% -p%DB_PASSWORD% %DB_NAME% < database\procedures.sql

rem Import triggers
mysql -h %DB_HOST% -u %DB_USER% -p%DB_PASSWORD% %DB_NAME% < database\triggers.sql

echo ✓ Database setup complete
echo.

echo Step 4: Creating .env file...
(
echo DB_HOST=%DB_HOST%
echo DB_USER=%DB_USER%
echo DB_PASSWORD=%DB_PASSWORD%
echo DB_NAME=%DB_NAME%
echo FLASK_ENV=development
echo FLASK_DEBUG=True
) > .env
echo ✓ Environment file created
echo.

echo ============================================================
echo   Setup Complete!
echo ============================================================
echo.
echo Your Personal Finance Tracker is ready to use!
echo.
echo To start the application, run: run.bat
echo.
pause
