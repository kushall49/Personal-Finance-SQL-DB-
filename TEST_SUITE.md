# 🧪 Test Suite - Personal Finance Tracker

Comprehensive pytest-based test suite with full coverage of authentication, authorization, API endpoints, and end-to-end workflows.

## 📋 Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Test Structure](#test-structure)
- [Running Tests](#running-tests)
- [Test Coverage](#test-coverage)
- [CI/CD Integration](#cicd-integration)
- [Writing New Tests](#writing-new-tests)

## ✨ Features

- **100+ Test Cases** covering all major functionality
- **Pytest Framework** with fixtures and markers
- **Coverage Reports** (HTML, Terminal, JSON)
- **Test Categories**: Smoke, Auth, User, Admin, RBAC, Integration, Security
- **Automated Test Runner** with interactive menu
- **Fast Execution** with session-scoped fixtures
- **Detailed Reports** in multiple formats

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Install test dependencies
pip install -r requirements.txt
```

Dependencies installed:
- `pytest` - Test framework
- `pytest-cov` - Coverage reporting
- `pytest-html` - HTML reports
- `pytest-json-report` - JSON results
- `requests` - API testing
- `faker` - Test data generation

### 2. Start the Server

```bash
# Start the application in a separate terminal
python app_rbac.py
```

**Important**: Tests require the server to be running!

### 3. Run Tests

**Interactive Menu (Recommended)**:
```bash
python run_tests.py
```

**Command Line**:
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test type
pytest -m smoke        # Quick smoke tests
pytest -m auth         # Authentication tests
pytest -m user         # User API tests
pytest -m admin        # Admin API tests
pytest -m rbac         # Authorization tests
pytest -m integration  # End-to-end tests
```

**Windows Batch File**:
```bash
run_tests.bat
```

## 📁 Test Structure

```
tests/
├── __init__.py              # Test package initialization
├── conftest.py              # Pytest fixtures and configuration
├── test_auth.py             # Authentication tests (28 tests)
│   ├── Login (admin, user, invalid credentials)
│   ├── Registration (password validation)
│   └── JWT Token handling
├── test_user_api.py         # User endpoint tests (25 tests)
│   ├── User dashboard
│   ├── Transactions (CRUD)
│   ├── Accounts management
│   ├── Budgets tracking
│   └── Categories
├── test_admin_api.py        # Admin endpoint tests (20 tests)
│   ├── Admin dashboard
│   ├── User management (create, update, delete)
│   └── System statistics
├── test_authorization.py    # RBAC tests (22 tests)
│   ├── Role-based access control
│   ├── Permission enforcement
│   ├── Data isolation
│   └── Invalid token handling
└── test_integration.py      # Integration tests (15 tests)
    ├── Complete user workflows
    ├── Budget tracking
    ├── Transaction flows
    └── Data consistency
```

**Total: 110+ Test Cases**

## 🎯 Test Categories (Markers)

Tests are organized with pytest markers for easy filtering:

| Marker | Description | Count | Run With |
|--------|-------------|-------|----------|
| `smoke` | Critical functionality tests | 15 | `pytest -m smoke` |
| `auth` | Authentication tests | 28 | `pytest -m auth` |
| `user` | User API tests | 25 | `pytest -m user` |
| `admin` | Admin API tests | 20 | `pytest -m admin` |
| `rbac` | Authorization/RBAC tests | 22 | `pytest -m rbac` |
| `integration` | End-to-end tests | 15 | `pytest -m integration` |
| `security` | Security-related tests | 18 | `pytest -m security` |
| `slow` | Tests taking >5 seconds | 8 | `pytest -m "not slow"` |

## 📊 Running Tests

### Using the Test Runner (Recommended)

```bash
python run_tests.py
```

Interactive menu:
```
Select test type:
  1) All Tests
  2) Smoke Tests (Quick - Critical functionality)
  3) Authentication Tests
  4) User API Tests
  5) Admin API Tests
  6) RBAC/Authorization Tests
  7) Integration Tests (Slow)
  8) Security Tests
  9) All Tests with Coverage
  0) Exit
```

### Command Line Examples

```bash
# Quick smoke tests (fastest)
pytest -m smoke -v

# Authentication tests only
pytest tests/test_auth.py -v

# All tests with coverage
pytest --cov=. --cov-report=html --cov-report=term-missing -v

# Generate HTML report
pytest --html=test_report.html --self-contained-html

# Run tests matching pattern
pytest -k "dashboard" -v

# Show print statements
pytest -v -s

# Stop on first failure
pytest -x

# Run last failed tests only
pytest --lf

# Parallel execution (requires pytest-xdist)
pytest -n auto
```

### Windows Quick Run

```bash
# Run interactive test menu
run_tests.bat

# Run specific tests
pytest -m smoke
```

## 📈 Test Coverage

Generate coverage reports:

```bash
# Terminal report
pytest --cov=. --cov-report=term-missing

# HTML report (opens in browser)
pytest --cov=. --cov-report=html
# View: htmlcov/index.html

# JSON report
pytest --cov=. --cov-report=json
```

**Expected Coverage**:
- **app_rbac.py**: 85-90%
- **auth.py**: 90-95%
- **Overall**: 80-85%

## 🔧 Configuration

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
markers =
    smoke: Quick smoke tests
    auth: Authentication tests
    user: User API tests
    admin: Admin API tests
    rbac: RBAC tests
    integration: Integration tests
    slow: Slow tests
    security: Security tests
```

### Environment Variables

Tests use `.env` configuration automatically:

```env
# Test Configuration
API_BASE_URL=http://localhost:5000
FLASK_ENV=development

# Test Credentials (default)
ADMIN_USERNAME=admin
ADMIN_PASSWORD=Admin123!
USER_USERNAME=john_doe
USER_PASSWORD=Student123!
```

## 🔌 CI/CD Integration

### GitHub Actions

```yaml
name: Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      
      - name: Start server
        run: |
          python app_rbac.py &
          sleep 5
      
      - name: Run tests
        run: |
          pytest --cov=. --cov-report=xml --cov-report=term
      
      - name: Upload coverage
        uses: codecov/codecov-action@v2
```

### GitLab CI

```yaml
test:
  script:
    - pip install -r requirements.txt
    - python app_rbac.py &
    - sleep 5
    - pytest --cov=. --cov-report=xml
  coverage: '/TOTAL.*\s+(\d+%)$/'
```

## ✍️ Writing New Tests

### Basic Test Structure

```python
import pytest
import requests

@pytest.mark.user  # Add appropriate marker
class TestFeature:
    """Test description"""
    
    def test_something(self, api_base_url, user_headers):
        """Test specific behavior"""
        response = requests.get(
            f"{api_base_url}/endpoint",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
```

### Using Fixtures

Available fixtures in `conftest.py`:

```python
# API URLs
api_base_url          # http://localhost:5000/api
base_url              # http://localhost:5000

# Authentication
admin_token           # Admin JWT token
user_token            # User JWT token
admin_headers         # Headers with admin auth
user_headers          # Headers with user auth

# Test Data
test_user_data        # Random user data (faker)
test_transaction_data # Transaction data
test_account_data     # Account data
test_budget_data      # Budget data

# Utilities
check_server          # Verify server is running
cleanup_test_user     # Cleanup created users
isolated_test_user    # Create & cleanup user automatically
```

### Example: Testing New Endpoint

```python
@pytest.mark.user
@pytest.mark.api
class TestNewFeature:
    """Test new feature endpoint"""
    
    def test_get_feature(self, api_base_url, user_headers):
        """Test GET /api/user/feature"""
        response = requests.get(
            f"{api_base_url}/user/feature",
            headers=user_headers
        )
        
        assert response.status_code == 200
        assert response.json()["success"] is True
    
    def test_create_feature(self, api_base_url, user_headers):
        """Test POST /api/user/feature"""
        data = {"name": "Test", "value": 123}
        
        response = requests.post(
            f"{api_base_url}/user/feature",
            json=data,
            headers=user_headers
        )
        
        assert response.status_code == 201
        assert "feature_id" in response.json()["data"]
```

## 🐛 Debugging Tests

```bash
# Verbose output with print statements
pytest -v -s

# Only run failed tests
pytest --lf

# Drop into debugger on failure
pytest --pdb

# Show local variables on failure
pytest -l

# Show detailed traceback
pytest --tb=long
```

## 📝 Test Reports

After running tests, check:

1. **Terminal Output**: Real-time test results
2. **htmlcov/index.html**: Coverage report (if --cov used)
3. **test_report.html**: Test results HTML (if --html used)
4. **test_results.json**: Machine-readable results
5. **.pytest_cache/**: Pytest cache for faster reruns

## 🎓 Best Practices

1. **Always start server before tests**
2. **Use markers** to organize tests
3. **Write descriptive test names**: `test_user_cannot_delete_other_users`
4. **Test both success and failure cases**
5. **Use fixtures** for setup/teardown
6. **Keep tests independent** - no order dependencies
7. **Clean up test data** after tests
8. **Assert specific values**, not just truthiness

## 🚨 Troubleshooting

**Server not running**:
```
Error: Connection refused
Fix: Start app_rbac.py first
```

**Import errors**:
```
Fix: pip install -r requirements.txt
```

**Authentication failed**:
```
Fix: Check test credentials in conftest.py match database
```

**Tests hanging**:
```
Fix: Check if server is actually responding
     Try: curl http://localhost:5000/api/health
```

## 📚 Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest Fixtures](https://docs.pytest.org/en/stable/fixture.html)
- [Coverage.py](https://coverage.readthedocs.io/)
- [Requests Library](https://requests.readthedocs.io/)

---

**Happy Testing! 🎉**

For issues or questions, check the main [README.md](README.md) or open an issue.
