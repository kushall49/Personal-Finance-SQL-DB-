"""
User API Tests
Test user dashboard, transactions, accounts, budgets, and categories
"""

import pytest
import requests
from datetime import datetime


@pytest.mark.user
@pytest.mark.api
@pytest.mark.smoke
class TestUserDashboard:
    """Test user dashboard endpoint"""
    
    def test_user_dashboard_success(self, api_base_url, user_headers):
        """Test user can access their dashboard"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data
        
        dashboard = data["data"]
        assert "total_balance" in dashboard
        assert "monthly_income" in dashboard
        assert "monthly_expenses" in dashboard
        assert "net_savings" in dashboard
        assert "accounts" in dashboard
        assert "recent_transactions" in dashboard
    
    def test_user_dashboard_has_numeric_values(self, api_base_url, user_headers):
        """Test dashboard returns numeric financial values"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        data = response.json()["data"]
        assert isinstance(data["total_balance"], (int, float))
        assert isinstance(data["monthly_income"], (int, float))
        assert isinstance(data["monthly_expenses"], (int, float))
        assert isinstance(data["net_savings"], (int, float))


@pytest.mark.user
@pytest.mark.api
class TestUserTransactions:
    """Test user transaction endpoints"""
    
    def test_get_transactions(self, api_base_url, user_headers):
        """Test getting user transactions"""
        response = requests.get(
            f"{api_base_url}/user/transactions",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
    
    def test_get_transactions_with_limit(self, api_base_url, user_headers):
        """Test getting transactions with limit parameter"""
        limit = 5
        response = requests.get(
            f"{api_base_url}/user/transactions?limit={limit}",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        transactions = data["data"]
        assert len(transactions) <= limit
    
    def test_get_transactions_by_type(self, api_base_url, user_headers):
        """Test filtering transactions by type"""
        response = requests.get(
            f"{api_base_url}/user/transactions?transaction_type=income",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        
        if data["data"]:  # If there are transactions
            for txn in data["data"]:
                assert txn["transaction_type"] == "income"
    
    def test_create_transaction_expense(self, api_base_url, user_headers):
        """Test creating an expense transaction"""
        transaction_data = {
            "account_id": 1,
            "category_id": 3,
            "amount": 250.50,
            "transaction_type": "expense",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Test expense transaction"
        }
        
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert "transaction_id" in data["data"]
        assert "new_balance" in data["data"]
    
    def test_create_transaction_income(self, api_base_url, user_headers):
        """Test creating an income transaction"""
        transaction_data = {
            "account_id": 1,
            "category_id": 1,
            "amount": 5000.00,
            "transaction_type": "income",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Test income transaction"
        }
        
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert "transaction_id" in data["data"]
    
    def test_create_transaction_missing_fields(self, api_base_url, user_headers):
        """Test creating transaction with missing required fields"""
        incomplete_data = {
            "amount": 100.00,
            "transaction_type": "expense"
        }
        
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json=incomplete_data,
            headers=user_headers
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
    
    def test_create_transaction_negative_amount(self, api_base_url, user_headers):
        """Test creating transaction with negative amount"""
        transaction_data = {
            "account_id": 1,
            "category_id": 3,
            "amount": -100.00,
            "transaction_type": "expense",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Negative amount test"
        }
        
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False


@pytest.mark.user
@pytest.mark.api
class TestUserAccounts:
    """Test user account endpoints"""
    
    def test_get_accounts(self, api_base_url, user_headers):
        """Test getting user accounts"""
        response = requests.get(
            f"{api_base_url}/user/accounts",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
    
    def test_account_structure(self, api_base_url, user_headers):
        """Test account object has required fields"""
        response = requests.get(
            f"{api_base_url}/user/accounts",
            headers=user_headers
        )
        
        data = response.json()
        if data["data"]:  # If there are accounts
            account = data["data"][0]
            assert "account_id" in account
            assert "account_name" in account
            assert "account_type" in account
            assert "balance" in account
            assert isinstance(account["balance"], (int, float))
    
    def test_create_account(self, api_base_url, user_headers):
        """Test creating a new account"""
        account_data = {
            "account_name": f"Test Account {datetime.now().timestamp()}",
            "account_type": "savings",
            "balance": 10000.00,
            "currency": "INR"
        }
        
        response = requests.post(
            f"{api_base_url}/user/accounts",
            json=account_data,
            headers=user_headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert "account_id" in data["data"]


@pytest.mark.user
@pytest.mark.api
class TestUserBudgets:
    """Test user budget endpoints"""
    
    def test_get_budgets(self, api_base_url, user_headers):
        """Test getting user budgets"""
        response = requests.get(
            f"{api_base_url}/user/budgets",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
    
    def test_budget_structure(self, api_base_url, user_headers):
        """Test budget object has required fields"""
        response = requests.get(
            f"{api_base_url}/user/budgets",
            headers=user_headers
        )
        
        data = response.json()
        if data["data"]:  # If there are budgets
            budget = data["data"][0]
            assert "budget_id" in budget
            assert "category_name" in budget
            assert "amount" in budget
            assert "spent" in budget
            assert "percentage_used" in budget
            assert "status" in budget
    
    def test_create_budget(self, api_base_url, user_headers):
        """Test creating a budget"""
        budget_data = {
            "category_id": 3,
            "amount": 5000.00,
            "period": "monthly",
            "start_date": datetime.now().strftime("%Y-%m-%d")
        }
        
        response = requests.post(
            f"{api_base_url}/user/budgets",
            json=budget_data,
            headers=user_headers
        )
        
        # Accept both 201 (created) and 400 (budget might already exist)
        assert response.status_code in [201, 400]
        data = response.json()
        assert isinstance(data["success"], bool)


@pytest.mark.user
@pytest.mark.api
class TestCategories:
    """Test category endpoints"""
    
    def test_get_categories(self, api_base_url, user_headers):
        """Test getting categories"""
        response = requests.get(
            f"{api_base_url}/categories",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
        assert len(data["data"]) > 0
    
    def test_categories_have_types(self, api_base_url, user_headers):
        """Test categories have income and expense types"""
        response = requests.get(
            f"{api_base_url}/categories",
            headers=user_headers
        )
        
        categories = response.json()["data"]
        types = {cat["category_type"] for cat in categories}
        
        assert "income" in types
        assert "expense" in types
    
    def test_category_structure(self, api_base_url, user_headers):
        """Test category object structure"""
        response = requests.get(
            f"{api_base_url}/categories",
            headers=user_headers
        )
        
        categories = response.json()["data"]
        category = categories[0]
        
        assert "category_id" in category
        assert "category_name" in category
        assert "category_type" in category
