"""
Comprehensive Test Suite for Personal Finance Tracker RBAC API
Tests authentication, authorization, and all CRUD operations
"""

import requests
import json
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration - get from environment or use default
BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:5000')
ADMIN_CREDENTIALS = {"username": "admin", "password": "Admin123!"}
USER_CREDENTIALS = {"username": "john_doe", "password": "Student123!"}

# Colors for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

# Test results
test_results = {"passed": 0, "failed": 0, "total": 0}

def print_section(title):
    """Print section header"""
    print(f"\n{'='*70}")
    print(f"{BLUE}{title}{RESET}")
    print('='*70)

def print_test(name, passed, details=""):
    """Print test result"""
    test_results["total"] += 1
    if passed:
        test_results["passed"] += 1
        print(f"{GREEN}✓{RESET} {name}")
    else:
        test_results["failed"] += 1
        print(f"{RED}✗{RESET} {name}")
    if details:
        print(f"  {YELLOW}{details}{RESET}")

def test_health_check():
    """Test 1: Health Check Endpoint"""
    print_section("TEST 1: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        passed = response.status_code == 200 and response.json()["success"]
        print_test("Health check endpoint", passed, f"Status: {response.status_code}")
        if passed:
            print(f"  Response: {response.json()['message']}")
        return passed
    except Exception as e:
        print_test("Health check endpoint", False, str(e))
        return False

def test_admin_login():
    """Test 2: Admin Login"""
    print_section("TEST 2: Admin Authentication")
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json=ADMIN_CREDENTIALS,
            headers={"Content-Type": "application/json"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"] and "token" in data["data"]
        print_test("Admin login", passed, f"Status: {response.status_code}")
        
        if passed:
            token = data["data"]["token"]
            user = data["data"]["user"]
            print(f"  User: {user['username']} | Role: {user['role']} | Email: {user['email']}")
            print(f"  Token: {token[:50]}...")
            return token
        return None
    except Exception as e:
        print_test("Admin login", False, str(e))
        return None

def test_user_login():
    """Test 3: User Login"""
    print_section("TEST 3: User Authentication")
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json=USER_CREDENTIALS,
            headers={"Content-Type": "application/json"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"] and "token" in data["data"]
        print_test("User login", passed, f"Status: {response.status_code}")
        
        if passed:
            token = data["data"]["token"]
            user = data["data"]["user"]
            print(f"  User: {user['username']} | Role: {user['role']} | Email: {user['email']}")
            print(f"  Token: {token[:50]}...")
            return token
        return None
    except Exception as e:
        print_test("User login", False, str(e))
        return None

def test_invalid_login():
    """Test 4: Invalid Login"""
    print_section("TEST 4: Invalid Login Handling")
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json={"username": "invalid", "password": "wrong"},
            headers={"Content-Type": "application/json"}
        )
        data = response.json()
        passed = response.status_code == 401 and not data["success"]
        print_test("Invalid credentials rejected", passed, f"Status: {response.status_code}")
        if passed:
            print(f"  Error: {data['error']['message']}")
        return passed
    except Exception as e:
        print_test("Invalid credentials rejected", False, str(e))
        return False

def test_admin_get_users(admin_token):
    """Test 5: Admin Get All Users"""
    print_section("TEST 5: Admin - Get All Users")
    try:
        response = requests.get(
            f"{BASE_URL}/api/admin/users",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("Admin can view all users", passed, f"Status: {response.status_code}")
        
        if passed:
            users = data["data"]
            print(f"  Total users: {len(users)}")
            for user in users[:3]:  # Show first 3
                print(f"    - {user['username']} ({user['role']}) | Email: {user['email']}")
        return passed
    except Exception as e:
        print_test("Admin can view all users", False, str(e))
        return False

def test_user_cannot_access_admin_route(user_token):
    """Test 6: User Cannot Access Admin Routes"""
    print_section("TEST 6: Authorization - User Cannot Access Admin Routes")
    try:
        response = requests.get(
            f"{BASE_URL}/api/admin/users",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        data = response.json()
        passed = response.status_code == 403 and not data["success"]
        print_test("User blocked from admin routes", passed, f"Status: {response.status_code}")
        if passed:
            print(f"  Error: {data['error']['message']}")
        return passed
    except Exception as e:
        print_test("User blocked from admin routes", False, str(e))
        return False

def test_no_token_access():
    """Test 7: No Token Access"""
    print_section("TEST 7: Authorization - No Token Access")
    try:
        response = requests.get(f"{BASE_URL}/api/user/dashboard")
        data = response.json()
        passed = response.status_code == 401 and not data["success"]
        print_test("Unauthenticated request rejected", passed, f"Status: {response.status_code}")
        if passed:
            print(f"  Error: {data['error']['message']}")
        return passed
    except Exception as e:
        print_test("Unauthenticated request rejected", False, str(e))
        return False

def test_user_dashboard(user_token):
    """Test 8: User Dashboard"""
    print_section("TEST 8: User Dashboard")
    try:
        response = requests.get(
            f"{BASE_URL}/api/user/dashboard",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("User can access dashboard", passed, f"Status: {response.status_code}")
        
        if passed:
            dashboard = data["data"]
            print(f"  Total Balance: ₹{dashboard['total_balance']:.2f}")
            print(f"  Monthly Income: ₹{dashboard['monthly_income']:.2f}")
            print(f"  Monthly Expenses: ₹{dashboard['monthly_expenses']:.2f}")
            print(f"  Net Savings: ₹{dashboard['net_savings']:.2f}")
            print(f"  Accounts: {len(dashboard['accounts'])}")
            print(f"  Recent Transactions: {len(dashboard['recent_transactions'])}")
        return passed
    except Exception as e:
        print_test("User can access dashboard", False, str(e))
        return False

def test_admin_dashboard(admin_token):
    """Test 9: Admin Dashboard"""
    print_section("TEST 9: Admin Dashboard")
    try:
        response = requests.get(
            f"{BASE_URL}/api/admin/dashboard",
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("Admin can access dashboard", passed, f"Status: {response.status_code}")
        
        if passed:
            stats = data["data"]["statistics"]
            print(f"  Active Users: {stats['active_users']}")
            print(f"  Admin Count: {stats['admin_count']}")
            print(f"  Total Transactions: {stats['total_transactions']}")
            print(f"  Total Balance (All Users): ₹{stats['total_balance_all_users']:.2f}")
            print(f"  Active Budgets: {stats['active_budgets']}")
        return passed
    except Exception as e:
        print_test("Admin can access dashboard", False, str(e))
        return False

def test_user_get_transactions(user_token):
    """Test 10: User Get Transactions"""
    print_section("TEST 10: User Transactions")
    try:
        response = requests.get(
            f"{BASE_URL}/api/user/transactions?limit=5",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("User can view own transactions", passed, f"Status: {response.status_code}")
        
        if passed:
            transactions = data["data"]
            print(f"  Total transactions returned: {len(transactions)}")
            for txn in transactions[:3]:
                print(f"    - {txn['transaction_date']}: ₹{txn['amount']} ({txn['transaction_type']}) - {txn['category_name']}")
        return passed
    except Exception as e:
        print_test("User can view own transactions", False, str(e))
        return False

def test_admin_create_user(admin_token):
    """Test 11: Admin Create User"""
    print_section("TEST 11: Admin Create User")
    try:
        new_user = {
            "username": f"test_user_{datetime.now().timestamp()}",
            "email": f"test_{datetime.now().timestamp()}@example.com",
            "password": "TestPass123!",
            "full_name": "Test User",
            "phone": "9999999999",
            "role": "user"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/admin/users",
            json=new_user,
            headers={
                "Authorization": f"Bearer {admin_token}",
                "Content-Type": "application/json"
            }
        )
        data = response.json()
        passed = response.status_code == 201 and data["success"]
        print_test("Admin can create new user", passed, f"Status: {response.status_code}")
        
        if passed:
            print(f"  Created user: {data['data']['username']} (ID: {data['data']['user_id']})")
            print(f"  Role: {data['data']['role']}")
            return data['data']['user_id']
        return None
    except Exception as e:
        print_test("Admin can create new user", False, str(e))
        return None

def test_user_create_transaction(user_token):
    """Test 12: User Create Transaction"""
    print_section("TEST 12: User Create Transaction")
    try:
        new_transaction = {
            "account_id": 1,
            "category_id": 3,
            "amount": 500.00,
            "transaction_type": "expense",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Test transaction - Grocery shopping"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/user/transactions",
            json=new_transaction,
            headers={
                "Authorization": f"Bearer {user_token}",
                "Content-Type": "application/json"
            }
        )
        data = response.json()
        passed = response.status_code == 201 and data["success"]
        print_test("User can create transaction", passed, f"Status: {response.status_code}")
        
        if passed:
            print(f"  Transaction ID: {data['data']['transaction_id']}")
            print(f"  New Balance: ₹{data['data']['new_balance']:.2f}")
        return passed
    except Exception as e:
        print_test("User can create transaction", False, str(e))
        return False

def test_user_get_accounts(user_token):
    """Test 13: User Get Accounts"""
    print_section("TEST 13: User Accounts")
    try:
        response = requests.get(
            f"{BASE_URL}/api/user/accounts",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("User can view own accounts", passed, f"Status: {response.status_code}")
        
        if passed:
            accounts = data["data"]
            print(f"  Total accounts: {len(accounts)}")
            for acc in accounts:
                print(f"    - {acc['account_name']} ({acc['account_type']}): ₹{acc['balance']:.2f}")
        return passed
    except Exception as e:
        print_test("User can view own accounts", False, str(e))
        return False

def test_get_categories(user_token):
    """Test 14: Get Categories"""
    print_section("TEST 14: Categories (Public for authenticated users)")
    try:
        response = requests.get(
            f"{BASE_URL}/api/categories",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("User can view categories", passed, f"Status: {response.status_code}")
        
        if passed:
            categories = data["data"]
            income_cats = [c for c in categories if c['category_type'] == 'income']
            expense_cats = [c for c in categories if c['category_type'] == 'expense']
            print(f"  Income categories: {len(income_cats)}")
            print(f"  Expense categories: {len(expense_cats)}")
        return passed
    except Exception as e:
        print_test("User can view categories", False, str(e))
        return False

def test_user_get_budgets(user_token):
    """Test 15: User Get Budgets"""
    print_section("TEST 15: User Budgets")
    try:
        response = requests.get(
            f"{BASE_URL}/api/user/budgets",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        data = response.json()
        passed = response.status_code == 200 and data["success"]
        print_test("User can view own budgets", passed, f"Status: {response.status_code}")
        
        if passed:
            budgets = data["data"]
            print(f"  Total budgets: {len(budgets)}")
            for budget in budgets[:3]:
                print(f"    - {budget['category_name']}: ₹{budget['spent']:.2f} / ₹{budget['amount']:.2f} ({budget['percentage_used']:.1f}%) - {budget['status']}")
        return passed
    except Exception as e:
        print_test("User can view own budgets", False, str(e))
        return False

def test_password_validation():
    """Test 16: Password Validation"""
    print_section("TEST 16: Password Strength Validation")
    try:
        weak_password = {
            "username": "test_weak",
            "email": "weak@test.com",
            "password": "weak"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json=weak_password,
            headers={"Content-Type": "application/json"}
        )
        data = response.json()
        passed = response.status_code == 400 and not data["success"]
        print_test("Weak password rejected", passed, f"Status: {response.status_code}")
        if passed:
            print(f"  Error: {data['error']['message']}")
        return passed
    except Exception as e:
        print_test("Weak password rejected", False, str(e))
        return False

def print_summary():
    """Print test summary"""
    print_section("TEST SUMMARY")
    total = test_results["total"]
    passed = test_results["passed"]
    failed = test_results["failed"]
    percentage = (passed / total * 100) if total > 0 else 0
    
    print(f"\nTotal Tests: {total}")
    print(f"{GREEN}Passed: {passed}{RESET}")
    print(f"{RED}Failed: {failed}{RESET}")
    print(f"\nSuccess Rate: {percentage:.1f}%")
    
    if failed == 0:
        print(f"\n{GREEN}{'='*70}")
        print("🎉 ALL TESTS PASSED! Application is working perfectly!")
        print(f"{'='*70}{RESET}\n")
    else:
        print(f"\n{YELLOW}{'='*70}")
        print("⚠️  Some tests failed. Please review the errors above.")
        print(f"{'='*70}{RESET}\n")

def run_all_tests():
    """Run all tests"""
    print(f"\n{BLUE}{'='*70}")
    print("🧪 PERSONAL FINANCE TRACKER - RBAC API TEST SUITE")
    print(f"{'='*70}{RESET}")
    print(f"Target: {BASE_URL}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test 1: Health Check
    if not test_health_check():
        print(f"\n{RED}❌ Server is not running! Please start the application first.{RESET}")
        return
    
    # Test 2-4: Authentication
    admin_token = test_admin_login()
    user_token = test_user_login()
    test_invalid_login()
    
    if not admin_token or not user_token:
        print(f"\n{RED}❌ Authentication failed! Cannot continue tests.{RESET}")
        return
    
    # Test 5-7: Authorization
    test_admin_get_users(admin_token)
    test_user_cannot_access_admin_route(user_token)
    test_no_token_access()
    
    # Test 8-9: Dashboards
    test_user_dashboard(user_token)
    test_admin_dashboard(admin_token)
    
    # Test 10-15: CRUD Operations
    test_user_get_transactions(user_token)
    test_admin_create_user(admin_token)
    test_user_create_transaction(user_token)
    test_user_get_accounts(user_token)
    test_get_categories(user_token)
    test_user_get_budgets(user_token)
    
    # Test 16: Validation
    test_password_validation()
    
    # Summary
    print_summary()

if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}Tests interrupted by user.{RESET}")
    except Exception as e:
        print(f"\n{RED}Test suite error: {e}{RESET}")
