# 🧪 Quick Test Guide

## Setup (One Time)

```bash
# 1. Install test dependencies
setup_tests.bat
# OR
pip install -r requirements.txt
```

## Running Tests

### Quick Start (Easiest)
```bash
# 1. Start server (separate terminal)
python app_rbac.py

# 2. Run tests (interactive menu)
run_tests.bat
# OR
python run_tests.py
```

### Command Line

```bash
# All tests
pytest -v

# Smoke tests (fastest - 2 minutes)
pytest -m smoke -v

# Authentication tests
pytest -m auth -v

# User API tests
pytest -m user -v

# Admin API tests
pytest -m admin -v

# RBAC/Authorization tests
pytest -m rbac -v

# Integration tests (slower)
pytest -m integration -v

# All tests with coverage
pytest --cov=. --cov-report=html --cov-report=term -v
```

## Test Categories

| Category | Tests | Duration | Command |
|----------|-------|----------|---------|
| **Smoke** | 15 | 1-2 min | `pytest -m smoke` |
| **Auth** | 28 | 3-4 min | `pytest -m auth` |
| **User API** | 25 | 3-4 min | `pytest -m user` |
| **Admin API** | 20 | 3-4 min | `pytest -m admin` |
| **RBAC** | 22 | 2-3 min | `pytest -m rbac` |
| **Integration** | 15 | 5-7 min | `pytest -m integration` |
| **All Tests** | 110+ | 10-15 min | `pytest` |

## What Gets Tested

✅ **Authentication**
- Admin & user login
- Invalid credentials handling
- Password strength validation
- JWT token management

✅ **Authorization (RBAC)**
- Role-based access control
- Permission enforcement
- Data isolation between users
- Invalid token handling

✅ **User API**
- Dashboard data
- Transactions (create, read, filter)
- Accounts management
- Budget tracking
- Categories

✅ **Admin API**
- Admin dashboard
- User management (CRUD)
- System statistics
- User search & filtering

✅ **Integration**
- Complete user workflows
- Transaction impact on balances
- Budget tracking accuracy
- Data consistency across endpoints

## Coverage Reports

```bash
# Generate coverage report
pytest --cov=. --cov-report=html

# View report
# Open: htmlcov/index.html
```

## Common Commands

```bash
# Run specific test file
pytest tests/test_auth.py -v

# Run specific test
pytest tests/test_auth.py::TestLogin::test_admin_login_success -v

# Run tests matching pattern
pytest -k "dashboard" -v

# Stop on first failure
pytest -x

# Show print statements
pytest -v -s

# Run last failed tests
pytest --lf
```

## Troubleshooting

**"Connection refused"**
→ Start the server: `python app_rbac.py`

**"pytest not found"**
→ Install: `pip install -r requirements.txt`

**"Login failed"**
→ Check database has default users (run `setup_rbac.bat`)

**Tests hanging**
→ Check server is responding: `curl http://localhost:5000/api/health`

## Test Results

After running tests, check:
- **Terminal**: Real-time results
- **htmlcov/index.html**: Coverage report (with --cov)
- **test_report.html**: HTML report (with --html)
- **test_results.json**: JSON results

## Quick Examples

### Run smoke tests (fastest)
```bash
python run_tests.py
# Select: 2) Smoke Tests
```

### Run all tests with coverage
```bash
pytest --cov=. --cov-report=html --cov-report=term -v
```

### Run specific category
```bash
pytest -m auth -v  # Authentication only
```

---

**Full documentation**: See [TEST_SUITE.md](TEST_SUITE.md)
