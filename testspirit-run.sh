#!/bin/bash
# TestSpirit Runner - Automated test execution and error detection
# Usage: ./testspirit-run.sh

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Configuration
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$PROJECT_ROOT/logs"
LOG_FILE="$LOG_DIR/testspirit.log"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

# Create log directory
mkdir -p "$LOG_DIR"

# Initialize log
echo "===========================================================" > "$LOG_FILE"
echo "TestSpirit Run - $TIMESTAMP" >> "$LOG_FILE"
echo "===========================================================" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"

# Detect project type
detect_project_type() {
    if [ -f "$PROJECT_ROOT/package.json" ]; then
        echo "node"
    elif [ -f "$PROJECT_ROOT/requirements.txt" ] || [ -f "$PROJECT_ROOT/pytest.ini" ]; then
        echo "python"
    elif [ -f "$PROJECT_ROOT/pom.xml" ] || [ -f "$PROJECT_ROOT/build.gradle" ]; then
        echo "java"
    else
        echo "unknown"
    fi
}

PROJECT_TYPE=$(detect_project_type)

echo -e "${YELLOW}[TestSpirit]${NC} Detected project type: $PROJECT_TYPE"
echo "Project Type: $PROJECT_TYPE" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"

# Function to run Node.js tests
run_node_tests() {
    echo -e "${YELLOW}[TestSpirit]${NC} Running Node.js tests..."
    echo "Running Node.js tests..." >> "$LOG_FILE"
    
    if [ -f "$PROJECT_ROOT/package.json" ]; then
        npm test >> "$LOG_FILE" 2>&1
        npm run lint >> "$LOG_FILE" 2>&1 || true
    fi
}

# Function to run Python tests
run_python_tests() {
    echo -e "${YELLOW}[TestSpirit]${NC} Running Python tests..."
    echo "Running Python tests..." >> "$LOG_FILE"
    
    # Run pytest
    if command -v pytest &> /dev/null; then
        pytest -v --tb=short --maxfail=5 >> "$LOG_FILE" 2>&1
    elif [ -f "$PROJECT_ROOT/.venv/Scripts/python.exe" ]; then
        "$PROJECT_ROOT/.venv/Scripts/python.exe" -m pytest -v --tb=short --maxfail=5 >> "$LOG_FILE" 2>&1
    else
        python -m pytest -v --tb=short --maxfail=5 >> "$LOG_FILE" 2>&1
    fi
    
    # Run flake8 linting
    if command -v flake8 &> /dev/null; then
        echo "" >> "$LOG_FILE"
        echo "Running flake8 linting..." >> "$LOG_FILE"
        flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics >> "$LOG_FILE" 2>&1 || true
    fi
    
    # Run mypy type checking
    if command -v mypy &> /dev/null; then
        echo "" >> "$LOG_FILE"
        echo "Running mypy type checking..." >> "$LOG_FILE"
        mypy . --ignore-missing-imports >> "$LOG_FILE" 2>&1 || true
    fi
}

# Function to run Java tests
run_java_tests() {
    echo -e "${YELLOW}[TestSpirit]${NC} Running Java tests..."
    echo "Running Java tests..." >> "$LOG_FILE"
    
    if [ -f "$PROJECT_ROOT/pom.xml" ]; then
        mvn test >> "$LOG_FILE" 2>&1
    elif [ -f "$PROJECT_ROOT/build.gradle" ]; then
        ./gradlew test >> "$LOG_FILE" 2>&1
    fi
}

# Run tests based on project type
EXIT_CODE=0

case $PROJECT_TYPE in
    node)
        run_node_tests || EXIT_CODE=$?
        ;;
    python)
        run_python_tests || EXIT_CODE=$?
        ;;
    java)
        run_java_tests || EXIT_CODE=$?
        ;;
    *)
        echo -e "${RED}[TestSpirit]${NC} Unknown project type. Cannot run tests."
        echo "ERROR: Unknown project type" >> "$LOG_FILE"
        EXIT_CODE=1
        ;;
esac

# Summary
echo "" >> "$LOG_FILE"
echo "===========================================================" >> "$LOG_FILE"
echo "TestSpirit Run Complete - $(date '+%Y-%m-%d %H:%M:%S')" >> "$LOG_FILE"
echo "Exit Code: $EXIT_CODE" >> "$LOG_FILE"
echo "===========================================================" >> "$LOG_FILE"

if [ $EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}[TestSpirit]${NC} All tests passed! ✓"
    echo -e "${GREEN}[TestSpirit]${NC} Log saved to: $LOG_FILE"
else
    echo -e "${RED}[TestSpirit]${NC} Tests failed! ✗"
    echo -e "${RED}[TestSpirit]${NC} Check log for details: $LOG_FILE"
fi

exit $EXIT_CODE
