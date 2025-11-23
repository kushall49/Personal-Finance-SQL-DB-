@echo off
REM TestSpirit Runner - Windows Batch Version
REM Usage: testspirit-run.bat

setlocal enabledelayedexpansion

set "PROJECT_ROOT=%~dp0"
set "LOG_DIR=%PROJECT_ROOT%logs"
set "LOG_FILE=%LOG_DIR%testspirit.log"

REM Create log directory
if not exist "!LOG_DIR!" mkdir "!LOG_DIR!"

REM Initialize log
echo =========================================================== > "!LOG_FILE!"
echo TestSpirit Run - %date% %time% >> "!LOG_FILE!"
echo =========================================================== >> "!LOG_FILE!"
echo. >> "!LOG_FILE!"

REM Detect project type
set "PROJECT_TYPE=unknown"
if exist "%PROJECT_ROOT%package.json" set "PROJECT_TYPE=node"
if exist "%PROJECT_ROOT%requirements.txt" set "PROJECT_TYPE=python"
if exist "%PROJECT_ROOT%pytest.ini" set "PROJECT_TYPE=python"
if exist "%PROJECT_ROOT%pom.xml" set "PROJECT_TYPE=java"
if exist "%PROJECT_ROOT%build.gradle" set "PROJECT_TYPE=java"

echo [TestSpirit] Detected project type: !PROJECT_TYPE!
echo Project Type: !PROJECT_TYPE! >> "!LOG_FILE!"
echo. >> "!LOG_FILE!"

set "EXIT_CODE=0"

if "%PROJECT_TYPE%"=="python" goto :run_python
if "%PROJECT_TYPE%"=="node" goto :run_node
if "%PROJECT_TYPE%"=="java" goto :run_java
goto :unknown

:run_python
echo [TestSpirit] Running Python tests...
echo Running Python tests... >> "!LOG_FILE!"

REM Run pytest
if exist "!PROJECT_ROOT!.venv\Scripts\python.exe" (
    "!PROJECT_ROOT!.venv\Scripts\python.exe" -m pytest -v --tb=short --maxfail=5 >> "!LOG_FILE!" 2>&1
) else (
    python -m pytest -v --tb=short --maxfail=5 >> "!LOG_FILE!" 2>&1
)
if errorlevel 1 set "EXIT_CODE=1"

REM Run flake8
echo. >> "!LOG_FILE!"
echo Running flake8 linting... >> "!LOG_FILE!"
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics >> "!LOG_FILE!" 2>&1

REM Run mypy
echo. >> "!LOG_FILE!"
echo Running mypy type checking... >> "!LOG_FILE!"
mypy . --ignore-missing-imports >> "!LOG_FILE!" 2>&1

goto :summary

:run_node
echo [TestSpirit] Running Node.js tests...
echo Running Node.js tests... >> "!LOG_FILE!"
npm test >> "!LOG_FILE!" 2>&1
if errorlevel 1 set "EXIT_CODE=1"
npm run lint >> "!LOG_FILE!" 2>&1
goto :summary

:run_java
echo [TestSpirit] Running Java tests...
echo Running Java tests... >> "!LOG_FILE!"
if exist "!PROJECT_ROOT!pom.xml" (
    mvn test >> "!LOG_FILE!" 2>&1
) else (
    gradlew test >> "!LOG_FILE!" 2>&1
)
if errorlevel 1 set "EXIT_CODE=1"
goto :summary

:unknown
echo [TestSpirit] Unknown project type. Cannot run tests.
echo ERROR: Unknown project type >> "!LOG_FILE!"
set "EXIT_CODE=1"
goto :summary

:summary
echo. >> "!LOG_FILE!"
echo =========================================================== >> "!LOG_FILE!"
echo TestSpirit Run Complete - %date% %time% >> "!LOG_FILE!"
echo Exit Code: !EXIT_CODE! >> "!LOG_FILE!"
echo =========================================================== >> "!LOG_FILE!"

if "!EXIT_CODE!"=="0" (
    echo [TestSpirit] All tests passed! ✓
    echo [TestSpirit] Log saved to: !LOG_FILE!
) else (
    echo [TestSpirit] Tests failed! ✗
    echo [TestSpirit] Check log for details: !LOG_FILE!
)

exit /b !EXIT_CODE!
