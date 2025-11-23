"""
Pytest Configuration and Fixtures
Shared test fixtures for all test modules
"""

import pytest
import requests
import os
from dotenv import load_dotenv
from datetime import datetime
from faker import Faker

# Load environment variables
load_dotenv()

# Test configuration
BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:5000')
API_URL = f"{BASE_URL}/api"

# Test credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "Admin123!"
USER_USERNAME = "john_doe"
USER_PASSWORD = "Student123!"

# Initialize Faker for test data generation
fake = Faker()


@pytest.fixture(scope="session")
def api_base_url():
    """Return the base API URL"""
    return API_URL


@pytest.fixture(scope="session")
def base_url():
    """Return the base server URL"""
    return BASE_URL


@pytest.fixture(scope="session")
def check_server():
    """Check if server is running before tests"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=10)
        if response.status_code != 200:
            print("\n⚠️  Warning: Server health check failed")
            print("Make sure app_rbac.py is running!")
            pytest.exit("Server is not responding correctly.")
    except requests.exceptions.RequestException as e:
        print(f"\n⚠️  Warning: Cannot connect to server: {e}")
        print(f"Make sure app_rbac.py is running on {BASE_URL}")
        pytest.exit("Server is not running! Please start app_rbac.py first.")


@pytest.fixture(scope="session")
def admin_token(check_server):
    """Get admin authentication token (session-scoped)"""
    response = requests.post(
        f"{API_URL}/auth/login",
        json={"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code != 200:
        pytest.exit(f"Admin login failed: {response.json()}")
    
    data = response.json()
    return data["data"]["token"]


@pytest.fixture(scope="session")
def user_token(check_server):
    """Get user authentication token (session-scoped)"""
    response = requests.post(
        f"{API_URL}/auth/login",
        json={"username": USER_USERNAME, "password": USER_PASSWORD},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code != 200:
        pytest.exit(f"User login failed: {response.json()}")
    
    data = response.json()
    return data["data"]["token"]


@pytest.fixture
def admin_headers(admin_token):
    """Return headers with admin authorization"""
    return {
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }


@pytest.fixture
def user_headers(user_token):
    """Return headers with user authorization"""
    return {
        "Authorization": f"Bearer {user_token}",
        "Content-Type": "application/json"
    }


@pytest.fixture
def test_user_data():
    """Generate random test user data"""
    return {
        "username": f"test_{fake.user_name()}_{datetime.now().timestamp()}",
        "email": fake.email(),
        "password": "TestPass123!",
        "full_name": fake.name(),
        "phone": fake.numerify(text="##########"),
        "role": "user"
    }


@pytest.fixture
def test_transaction_data():
    """Generate test transaction data"""
    return {
        "account_id": 1,
        "category_id": 3,
        "amount": round(fake.pyfloat(min_value=10, max_value=5000, right_digits=2), 2),
        "transaction_type": fake.random_element(elements=["income", "expense"]),
        "transaction_date": datetime.now().strftime("%Y-%m-%d"),
        "description": fake.sentence(nb_words=6)
    }


@pytest.fixture
def test_account_data():
    """Generate test account data"""
    return {
        "account_name": f"Test {fake.word().capitalize()} Account",
        "account_type": fake.random_element(elements=["savings", "checking", "credit_card", "investment"]),
        "balance": round(fake.pyfloat(min_value=100, max_value=50000, right_digits=2), 2),
        "currency": "INR"
    }


@pytest.fixture
def test_budget_data():
    """Generate test budget data"""
    return {
        "category_id": fake.random_int(min=1, max=10),
        "amount": round(fake.pyfloat(min_value=1000, max_value=50000, right_digits=2), 2),
        "period": fake.random_element(elements=["monthly", "yearly"]),
        "start_date": datetime.now().strftime("%Y-%m-%d")
    }


@pytest.fixture
def cleanup_test_user(admin_headers):
    """Cleanup fixture to delete test users after test"""
    created_users = []
    
    def _add_user(user_id):
        created_users.append(user_id)
    
    yield _add_user
    
    # Cleanup after test
    for user_id in created_users:
        try:
            requests.delete(
                f"{API_URL}/admin/users/{user_id}",
                headers=admin_headers
            )
        except Exception:
            pass  # Ignore cleanup errors


@pytest.fixture(scope="function")
def isolated_test_user(admin_headers, test_user_data):
    """Create and cleanup a test user for isolated testing"""
    # Create user
    response = requests.post(
        f"{API_URL}/admin/users",
        json=test_user_data,
        headers=admin_headers
    )
    
    if response.status_code != 201:
        pytest.skip(f"Could not create test user: {response.json()}")
    
    user_data = response.json()["data"]
    user_id = user_data["user_id"]
    
    yield user_data
    
    # Cleanup
    try:
        requests.delete(
            f"{API_URL}/admin/users/{user_id}",
            headers=admin_headers
        )
    except Exception:
        pass


# Pytest hooks for better reporting
def pytest_configure(config):
    """Configure pytest"""
    config.addinivalue_line(
        "markers", "smoke: Quick smoke tests for critical functionality"
    )


def pytest_report_header(config):
    """Add custom header to pytest report"""
    return [
        f"Testing API: {API_URL}",
        f"Test Environment: {os.getenv('FLASK_ENV', 'development')}"
    ]
