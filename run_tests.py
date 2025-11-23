"""
Test Runner Script
Easy-to-use script for running tests with different configurations
"""

import sys
import subprocess
import os
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output"""
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'


def print_header(text):
    """Print formatted header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}")
    print(f"{text}")
    print(f"{'='*70}{Colors.RESET}\n")


def print_info(text):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ{Colors.RESET} {text}")


def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✓{Colors.RESET} {text}")


def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}✗{Colors.RESET} {text}")


def check_dependencies():
    """Check if pytest is installed"""
    try:
        subprocess.run(
            ["pytest", "--version"],
            capture_output=True,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def install_dependencies():
    """Install test dependencies"""
    print_info("Installing test dependencies...")
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            check=True
        )
        print_success("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print_error("Failed to install dependencies")
        return False


def run_tests(test_type="all", coverage=False, html_report=False, markers=None, verbose=True):
    """
    Run tests with specified configuration
    
    Args:
        test_type: Type of tests to run (all, smoke, auth, user, admin, rbac, integration)
        coverage: Generate coverage report
        html_report: Generate HTML report
        markers: Custom pytest markers
        verbose: Verbose output
    """
    
    cmd = ["pytest"]
    
    # Test selection
    if test_type == "smoke":
        cmd.extend(["-m", "smoke"])
        print_header("Running Smoke Tests (Critical Functionality)")
    elif test_type == "auth":
        cmd.extend(["-m", "auth"])
        print_header("Running Authentication Tests")
    elif test_type == "user":
        cmd.extend(["-m", "user"])
        print_header("Running User API Tests")
    elif test_type == "admin":
        cmd.extend(["-m", "admin"])
        print_header("Running Admin API Tests")
    elif test_type == "rbac":
        cmd.extend(["-m", "rbac"])
        print_header("Running RBAC Tests")
    elif test_type == "integration":
        cmd.extend(["-m", "integration"])
        print_header("Running Integration Tests")
    elif test_type == "security":
        cmd.extend(["-m", "security"])
        print_header("Running Security Tests")
    else:
        print_header("Running All Tests")
    
    # Custom markers
    if markers:
        cmd.extend(["-m", markers])
    
    # Verbosity
    if verbose:
        cmd.append("-v")
    else:
        cmd.append("-q")
    
    # Coverage
    if coverage:
        cmd.extend([
            "--cov=.",
            "--cov-report=term-missing",
            "--cov-report=html:htmlcov"
        ])
        print_info("Coverage report will be generated")
    
    # HTML report
    if html_report:
        cmd.extend([
            "--html=test_report.html",
            "--self-contained-html"
        ])
        print_info("HTML report will be generated: test_report.html")
    
    # JSON report
    cmd.extend([
        "--json-report",
        "--json-report-file=test_results.json",
        "--json-report-indent=2"
    ])
    
    # Color output
    cmd.append("--color=yes")
    
    # Show summary
    cmd.append("-ra")
    
    print_info(f"Running command: {' '.join(cmd)}\n")
    
    try:
        result = subprocess.run(cmd)
        
        if result.returncode == 0:
            print_success("\nAll tests passed!")
        else:
            print_error(f"\nSome tests failed (exit code: {result.returncode})")
        
        # Show report locations
        if coverage:
            print_info(f"Coverage HTML report: {os.path.abspath('htmlcov/index.html')}")
        
        if html_report:
            print_info(f"Test HTML report: {os.path.abspath('test_report.html')}")
        
        print_info(f"JSON results: {os.path.abspath('test_results.json')}")
        
        return result.returncode
        
    except KeyboardInterrupt:
        print_error("\nTests interrupted by user")
        return 1
    except Exception as e:
        print_error(f"\nError running tests: {e}")
        return 1


def show_menu():
    """Show interactive menu"""
    print_header("🧪 Personal Finance Tracker - Test Suite")
    
    print("Select test type:")
    print(f"  {Colors.GREEN}1{Colors.RESET}) All Tests")
    print(f"  {Colors.YELLOW}2{Colors.RESET}) Smoke Tests (Quick - Critical functionality)")
    print(f"  {Colors.BLUE}3{Colors.RESET}) Authentication Tests")
    print(f"  {Colors.BLUE}4{Colors.RESET}) User API Tests")
    print(f"  {Colors.BLUE}5{Colors.RESET}) Admin API Tests")
    print(f"  {Colors.BLUE}6{Colors.RESET}) RBAC/Authorization Tests")
    print(f"  {Colors.BLUE}7{Colors.RESET}) Integration Tests (Slow)")
    print(f"  {Colors.BLUE}8{Colors.RESET}) Security Tests")
    print(f"  {Colors.RED}9{Colors.RESET}) All Tests with Coverage")
    print(f"  {Colors.RED}0{Colors.RESET}) Exit")
    
    choice = input(f"\n{Colors.BOLD}Enter choice (0-9): {Colors.RESET}").strip()
    
    test_map = {
        "1": ("all", False, False),
        "2": ("smoke", False, False),
        "3": ("auth", False, False),
        "4": ("user", False, False),
        "5": ("admin", False, False),
        "6": ("rbac", False, False),
        "7": ("integration", False, False),
        "8": ("security", False, False),
        "9": ("all", True, True),
        "0": None
    }
    
    if choice == "0":
        print("Goodbye!")
        sys.exit(0)
    
    if choice not in test_map:
        print_error("Invalid choice!")
        return show_menu()
    
    test_type, coverage, html_report = test_map[choice]
    return run_tests(test_type, coverage, html_report)


def main():
    """Main entry point"""
    # Change to project root
    os.chdir(Path(__file__).parent)
    
    # Check server
    print_header("🧪 Test Suite - Personal Finance Tracker")
    print_info("Make sure the application (app_rbac.py) is running before starting tests!")
    
    response = input(f"\n{Colors.BOLD}Is the server running? (y/n): {Colors.RESET}").strip().lower()
    
    if response != 'y':
        print_error("Please start the server first: python app_rbac.py")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print_error("pytest is not installed!")
        response = input(f"{Colors.BOLD}Install dependencies now? (y/n): {Colors.RESET}").strip().lower()
        
        if response == 'y':
            if not install_dependencies():
                sys.exit(1)
        else:
            print_error("Cannot run tests without pytest. Install with: pip install -r requirements.txt")
            sys.exit(1)
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        
        if arg in ["--help", "-h"]:
            print("\nUsage: python run_tests.py [TEST_TYPE] [OPTIONS]")
            print("\nTest Types:")
            print("  all          - Run all tests")
            print("  smoke        - Run smoke tests only")
            print("  auth         - Run authentication tests")
            print("  user         - Run user API tests")
            print("  admin        - Run admin API tests")
            print("  rbac         - Run RBAC tests")
            print("  integration  - Run integration tests")
            print("  security     - Run security tests")
            print("\nOptions:")
            print("  --coverage   - Generate coverage report")
            print("  --html       - Generate HTML report")
            print("\nExamples:")
            print("  python run_tests.py smoke")
            print("  python run_tests.py all --coverage")
            print("  python run_tests.py auth --html")
            sys.exit(0)
        
        test_type = arg
        coverage = "--coverage" in sys.argv
        html_report = "--html" in sys.argv
        
        return run_tests(test_type, coverage, html_report)
    
    # Interactive mode
    return show_menu()


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code if exit_code else 0)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Interrupted by user{Colors.RESET}")
        sys.exit(1)
