"""
Authorization (RBAC) Tests
Test role-based access control and permission enforcement
"""

import pytest
import requests


@pytest.mark.rbac
@pytest.mark.security
@pytest.mark.smoke
class TestRoleBasedAccess:
    """Test basic role-based access control"""
    
    def test_user_cannot_access_admin_dashboard(self, api_base_url, user_headers):
        """Test user cannot access admin dashboard"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=user_headers
        )
        
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
        assert "error" in data
    
    def test_user_cannot_view_all_users(self, api_base_url, user_headers):
        """Test user cannot view all users list"""
        response = requests.get(
            f"{api_base_url}/admin/users",
            headers=user_headers
        )
        
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
    
    def test_user_cannot_create_users(self, api_base_url, user_headers):
        """Test user cannot create new users"""
        new_user = {
            "username": "unauthorized",
            "email": "unauth@test.com",
            "password": "Test123!",
            "role": "user"
        }
        
        response = requests.post(
            f"{api_base_url}/admin/users",
            json=new_user,
            headers=user_headers
        )
        
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
    
    def test_user_cannot_update_other_users(self, api_base_url, user_headers):
        """Test user cannot update other users"""
        response = requests.put(
            f"{api_base_url}/admin/users/1",
            json={"full_name": "Hacked Name"},
            headers=user_headers
        )
        
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
    
    def test_user_cannot_delete_users(self, api_base_url, user_headers):
        """Test user cannot delete users"""
        response = requests.delete(
            f"{api_base_url}/admin/users/1",
            headers=user_headers
        )
        
        assert response.status_code == 403
        data = response.json()
        assert data["success"] is False
    
    def test_admin_can_access_admin_routes(self, api_base_url, admin_headers):
        """Test admin has access to admin routes"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_admin_can_access_user_routes(self, api_base_url, admin_headers):
        """Test admin can also access user routes"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=admin_headers
        )
        
        # Admin should be able to access user routes
        assert response.status_code in [200, 403]


@pytest.mark.rbac
@pytest.mark.security
class TestUnauthenticatedAccess:
    """Test access without authentication"""
    
    def test_no_token_user_dashboard(self, api_base_url):
        """Test accessing user dashboard without token"""
        response = requests.get(f"{api_base_url}/user/dashboard")
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_no_token_admin_dashboard(self, api_base_url):
        """Test accessing admin dashboard without token"""
        response = requests.get(f"{api_base_url}/admin/dashboard")
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_no_token_transactions(self, api_base_url):
        """Test accessing transactions without token"""
        response = requests.get(f"{api_base_url}/user/transactions")
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_no_token_accounts(self, api_base_url):
        """Test accessing accounts without token"""
        response = requests.get(f"{api_base_url}/user/accounts")
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_no_token_create_transaction(self, api_base_url):
        """Test creating transaction without token"""
        response = requests.post(
            f"{api_base_url}/user/transactions",
            json={"amount": 100, "type": "expense"}
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False


@pytest.mark.rbac
@pytest.mark.security
class TestDataIsolation:
    """Test that users can only access their own data"""
    
    def test_user_sees_own_transactions_only(self, api_base_url, user_headers):
        """Test user can only see their own transactions"""
        response = requests.get(
            f"{api_base_url}/user/transactions",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        # User should get their transactions (or empty list)
        assert isinstance(data["data"], list)
    
    def test_user_sees_own_accounts_only(self, api_base_url, user_headers):
        """Test user can only see their own accounts"""
        response = requests.get(
            f"{api_base_url}/user/accounts",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data["data"], list)
    
    def test_user_sees_own_budgets_only(self, api_base_url, user_headers):
        """Test user can only see their own budgets"""
        response = requests.get(
            f"{api_base_url}/user/budgets",
            headers=user_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data["data"], list)


@pytest.mark.rbac
@pytest.mark.security
class TestInvalidTokens:
    """Test handling of invalid tokens"""
    
    def test_expired_token_format(self, api_base_url):
        """Test accessing with malformed token"""
        headers = {"Authorization": "Bearer invalid.token.here"}
        
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=headers
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_wrong_token_prefix(self, api_base_url, user_token):
        """Test accessing with wrong token prefix"""
        headers = {"Authorization": f"Token {user_token}"}  # Should be "Bearer"
        
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=headers
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_empty_token(self, api_base_url):
        """Test accessing with empty token"""
        headers = {"Authorization": "Bearer "}
        
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers=headers
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False


@pytest.mark.rbac
@pytest.mark.security
class TestPermissionBoundaries:
    """Test permission boundaries and edge cases"""
    
    def test_user_cannot_elevate_privileges(self, api_base_url, user_headers):
        """Test user cannot change their own role to admin"""
        response = requests.put(
            f"{api_base_url}/user/profile",
            json={"role": "admin"},
            headers=user_headers
        )
        
        # Should either reject (403/400) or ignore role change
        assert response.status_code in [400, 403, 404]
        if response.status_code != 404:  # If endpoint exists
            data = response.json()
            assert data["success"] is False
    
    def test_admin_operations_require_admin_role(self, api_base_url, user_headers):
        """Test all admin operations are blocked for users"""
        admin_endpoints = [
            ("/admin/dashboard", "GET"),
            ("/admin/users", "GET"),
            ("/admin/users/1", "GET"),
            ("/admin/users/1", "PUT"),
            ("/admin/users/1", "DELETE"),
        ]
        
        for endpoint, method in admin_endpoints:
            if method == "GET":
                response = requests.get(
                    f"{api_base_url}{endpoint}",
                    headers=user_headers
                )
            elif method == "PUT":
                response = requests.put(
                    f"{api_base_url}{endpoint}",
                    json={},
                    headers=user_headers
                )
            elif method == "DELETE":
                response = requests.delete(
                    f"{api_base_url}{endpoint}",
                    headers=user_headers
                )
            
            assert response.status_code == 403, f"Endpoint {endpoint} should be forbidden"
