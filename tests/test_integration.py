"""
Integration Tests
End-to-end workflow tests for complete user journeys
"""

import pytest
import requests
from datetime import datetime, timedelta


@pytest.mark.integration
@pytest.mark.slow
class TestCompleteUserJourney:
    """Test complete user lifecycle from creation to transaction management"""
    
    def test_complete_user_workflow(self, api_base_url, admin_headers, test_user_data):
        """Test complete workflow: create user -> login -> create account -> add transaction -> view dashboard"""
        
        # Step 1: Admin creates new user
        create_response = requests.post(
            f"{api_base_url}/admin/users",
            json=test_user_data,
            headers=admin_headers
        )
        assert create_response.status_code == 201
        user_id = create_response.json()["data"]["user_id"]
        
        try:
            # Step 2: New user logs in
            login_response = requests.post(
                f"{api_base_url}/auth/login",
                json={
                    "username": test_user_data["username"],
                    "password": test_user_data["password"]
                }
            )
            assert login_response.status_code == 200
            token = login_response.json()["data"]["token"]
            
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }
            
            # Step 3: Create an account
            account_data = {
                "account_name": "Test Savings",
                "account_type": "savings",
                "balance": 10000.00,
                "currency": "INR"
            }
            account_response = requests.post(
                f"{api_base_url}/user/accounts",
                json=account_data,
                headers=headers
            )
            assert account_response.status_code == 201
            account_id = account_response.json()["data"]["account_id"]
            
            # Step 4: Create a transaction
            transaction_data = {
                "account_id": account_id,
                "category_id": 3,
                "amount": 500.00,
                "transaction_type": "expense",
                "transaction_date": datetime.now().strftime("%Y-%m-%d"),
                "description": "Test purchase"
            }
            txn_response = requests.post(
                f"{api_base_url}/user/transactions",
                json=transaction_data,
                headers=headers
            )
            assert txn_response.status_code == 201
            
            # Step 5: View dashboard
            dashboard_response = requests.get(
                f"{api_base_url}/user/dashboard",
                headers=headers
            )
            assert dashboard_response.status_code == 200
            dashboard = dashboard_response.json()["data"]
            
            # Verify dashboard reflects the transaction
            assert dashboard["total_balance"] == 9500.00  # 10000 - 500
            
        finally:
            # Cleanup: Delete test user
            requests.delete(
                f"{api_base_url}/admin/users/{user_id}",
                headers=admin_headers
            )


@pytest.mark.integration
class TestBudgetTracking:
    """Test budget creation and tracking workflow"""
    
    def test_budget_creation_and_tracking(self, api_base_url, user_headers):
        """Test creating budget and tracking expenses against it"""
        
        # Step 1: Create a budget
        budget_data = {
            "category_id": 3,  # Food category
            "amount": 5000.00,
            "period": "monthly",
            "start_date": datetime.now().strftime("%Y-%m-%d")
        }
        
        budget_response = requests.post(
            f"{api_base_url}/user/budgets",
            json=budget_data,
            headers=user_headers
        )
        
        # Accept 201 (created) or 400 (already exists)
        assert budget_response.status_code in [201, 400]
        
        # Step 2: Get budgets to see status
        budgets_response = requests.get(
            f"{api_base_url}/user/budgets",
            headers=user_headers
        )
        
        assert budgets_response.status_code == 200
        budgets = budgets_response.json()["data"]
        
        # Should have at least one budget
        assert len(budgets) > 0
        
        # Verify budget structure
        for budget in budgets:
            assert "budget_id" in budget
            assert "category_name" in budget
            assert "amount" in budget
            assert "spent" in budget
            assert "percentage_used" in budget
            assert "status" in budget


@pytest.mark.integration
class TestAccountTransactions:
    """Test account and transaction interactions"""
    
    def test_transaction_affects_account_balance(self, api_base_url, user_headers):
        """Test that transactions correctly update account balance"""
        
        # Step 1: Get initial account balance
        accounts_response = requests.get(
            f"{api_base_url}/user/accounts",
            headers=user_headers
        )
        
        assert accounts_response.status_code == 200
        accounts = accounts_response.json()["data"]
        
        if not accounts:
            pytest.skip("No accounts available for testing")
        
        account = accounts[0]
        initial_balance = account["balance"]
        account_id = account["account_id"]
        
        # Step 2: Create expense transaction
        transaction_data = {
            "account_id": account_id,
            "category_id": 3,
            "amount": 100.00,
            "transaction_type": "expense",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Balance test transaction"
        }
        
        txn_response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert txn_response.status_code == 201
        new_balance = txn_response.json()["data"]["new_balance"]
        
        # Verify balance decreased by transaction amount
        assert new_balance == initial_balance - 100.00


@pytest.mark.integration
class TestDashboardReflectsChanges:
    """Test that dashboard accurately reflects user actions"""
    
    def test_dashboard_updates_after_transaction(self, api_base_url, user_headers):
        """Test dashboard updates when transactions are added"""
        
        # Step 1: Get initial dashboard state
        initial_response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        assert initial_response.status_code == 200
        initial_data = initial_response.json()["data"]
        initial_balance = initial_data["total_balance"]
        
        # Step 2: Create income transaction
        transaction_data = {
            "account_id": 1,
            "category_id": 1,
            "amount": 1000.00,
            "transaction_type": "income",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Dashboard test income"
        }
        
        txn_response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert txn_response.status_code == 201
        
        # Step 3: Get updated dashboard
        updated_response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        assert updated_response.status_code == 200
        updated_data = updated_response.json()["data"]
        
        # Verify balance increased
        assert updated_data["total_balance"] == initial_balance + 1000.00


@pytest.mark.integration
@pytest.mark.slow
class TestMultipleUserIsolation:
    """Test that multiple users' data is properly isolated"""
    
    def test_users_have_separate_data(self, api_base_url, admin_token, user_token):
        """Test admin and user see different dashboard data"""
        
        admin_headers = {
            "Authorization": f"Bearer {admin_token}",
            "Content-Type": "application/json"
        }
        
        user_headers = {
            "Authorization": f"Bearer {user_token}",
            "Content-Type": "application/json"
        }
        
        # Get admin dashboard
        admin_response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        # Get user dashboard
        user_response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        assert admin_response.status_code == 200
        assert user_response.status_code == 200
        
        # Both should return data, but different structures
        admin_data = admin_response.json()["data"]
        user_data = user_response.json()["data"]
        
        # Admin dashboard has statistics
        assert "statistics" in admin_data
        
        # User dashboard has personal financial data
        assert "total_balance" in user_data
        assert "accounts" in user_data


@pytest.mark.integration
class TestDataConsistency:
    """Test data consistency across different endpoints"""
    
    def test_transaction_count_consistency(self, api_base_url, user_headers):
        """Test transaction count is consistent across endpoints"""
        
        # Get transactions list
        txn_response = requests.get(
            f"{api_base_url}/user/transactions",
            headers=user_headers
        )
        
        # Get dashboard
        dashboard_response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        assert txn_response.status_code == 200
        assert dashboard_response.status_code == 200
        
        transactions = txn_response.json()["data"]
        dashboard = dashboard_response.json()["data"]
        
        # Dashboard should show recent transactions
        if "recent_transactions" in dashboard:
            recent_count = len(dashboard["recent_transactions"])
            total_count = len(transactions)
            
            # Recent should be <= total
            assert recent_count <= total_count
    
    def test_account_balance_matches_transactions(self, api_base_url, user_headers):
        """Test account balances match sum of transactions"""
        
        # Get accounts
        accounts_response = requests.get(
            f"{api_base_url}/user/accounts",
            headers=user_headers
        )
        
        # Get dashboard total
        dashboard_response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=user_headers
        )
        
        assert accounts_response.status_code == 200
        assert dashboard_response.status_code == 200
        
        accounts = accounts_response.json()["data"]
        dashboard = dashboard_response.json()["data"]
        
        # Sum of all account balances should equal total balance
        accounts_total = sum(acc["balance"] for acc in accounts)
        dashboard_total = dashboard["total_balance"]
        
        assert abs(accounts_total - dashboard_total) < 0.01  # Allow for rounding


@pytest.mark.integration
@pytest.mark.slow
class TestErrorRecovery:
    """Test system handles errors gracefully"""
    
    def test_invalid_account_id_in_transaction(self, api_base_url, user_headers):
        """Test creating transaction with invalid account ID"""
        transaction_data = {
            "account_id": 999999,  # Non-existent
            "category_id": 3,
            "amount": 100.00,
            "transaction_type": "expense",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Invalid account test"
        }
        
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert response.status_code in [400, 404]
        data = response.json()
        assert data["success"] is False
    
    def test_invalid_category_id_in_transaction(self, api_base_url, user_headers):
        """Test creating transaction with invalid category ID"""
        transaction_data = {
            "account_id": 1,
            "category_id": 999999,  # Non-existent
            "amount": 100.00,
            "transaction_type": "expense",
            "transaction_date": datetime.now().strftime("%Y-%m-%d"),
            "description": "Invalid category test"
        }
        
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json=transaction_data,
            headers=user_headers
        )
        
        assert response.status_code in [400, 404]
        data = response.json()
        assert data["success"] is False
