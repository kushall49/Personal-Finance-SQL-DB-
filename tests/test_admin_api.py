"""
Admin API Tests
Test admin dashboard, user management, and system statistics
"""

import pytest
import requests
from datetime import datetime


@pytest.mark.admin
@pytest.mark.api
@pytest.mark.smoke
class TestAdminDashboard:
    """Test admin dashboard endpoint"""
    
    def test_admin_dashboard_success(self, api_base_url, admin_headers):
        """Test admin can access dashboard"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data
        
        dashboard = data["data"]
        assert "statistics" in dashboard
        
        stats = dashboard["statistics"]
        assert "active_users" in stats
        assert "admin_count" in stats
        assert "total_transactions" in stats
        assert "total_balance_all_users" in stats
    
    def test_admin_dashboard_has_user_counts(self, api_base_url, admin_headers):
        """Test dashboard has user count statistics"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        stats = response.json()["data"]["statistics"]
        assert isinstance(stats["active_users"], int)
        assert isinstance(stats["admin_count"], int)
        assert stats["active_users"] >= 0
        assert stats["admin_count"] >= 1


@pytest.mark.admin
@pytest.mark.api
class TestAdminUserManagement:
    """Test admin user management endpoints"""
    
    def test_get_all_users(self, api_base_url, admin_headers):
        """Test admin can view all users"""
        response = requests.get(
            f"{api_base_url}/admin/users",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
        assert len(data["data"]) > 0
    
    def test_user_object_structure(self, api_base_url, admin_headers):
        """Test user object has required fields"""
        response = requests.get(
            f"{api_base_url}/admin/users",
            headers=admin_headers
        )
        
        users = response.json()["data"]
        user = users[0]
        
        assert "user_id" in user
        assert "username" in user
        assert "email" in user
        assert "role" in user
        assert "is_active" in user
        assert "created_at" in user
    
    def test_create_user(self, api_base_url, admin_headers, test_user_data, cleanup_test_user):
        """Test admin can create new user"""
        response = requests.post(
            f"{api_base_url}/admin/users",
            json=test_user_data,
            headers=admin_headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["success"] is True
        assert "user_id" in data["data"]
        assert data["data"]["username"] == test_user_data["username"]
        assert data["data"]["email"] == test_user_data["email"]
        assert data["data"]["role"] == test_user_data["role"]
        
        # Register for cleanup
        cleanup_test_user(data["data"]["user_id"])
    
    def test_create_user_duplicate_username(self, api_base_url, admin_headers):
        """Test creating user with duplicate username fails"""
        user_data = {
            "username": "admin",  # Already exists
            "email": "newemail@example.com",
            "password": "TestPass123!",
            "full_name": "Duplicate User",
            "phone": "1234567890",
            "role": "user"
        }
        
        response = requests.post(
            f"{api_base_url}/admin/users",
            json=user_data,
            headers=admin_headers
        )
        
        assert response.status_code == 409
        data = response.json()
        assert data["success"] is False
    
    def test_create_user_duplicate_email(self, api_base_url, admin_headers):
        """Test creating user with duplicate email fails"""
        user_data = {
            "username": "newuser123",
            "email": "admin@fintrack.com",  # Already exists
            "password": "TestPass123!",
            "full_name": "Duplicate Email",
            "phone": "1234567890",
            "role": "user"
        }
        
        response = requests.post(
            f"{api_base_url}/admin/users",
            json=user_data,
            headers=admin_headers
        )
        
        assert response.status_code == 409
        data = response.json()
        assert data["success"] is False
    
    def test_update_user(self, api_base_url, admin_headers, isolated_test_user):
        """Test admin can update user details"""
        user_id = isolated_test_user["user_id"]
        
        update_data = {
            "full_name": "Updated Name",
            "phone": "9999999999"
        }
        
        response = requests.put(
            f"{api_base_url}/admin/users/{user_id}",
            json=update_data,
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_deactivate_user(self, api_base_url, admin_headers, isolated_test_user):
        """Test admin can deactivate user"""
        user_id = isolated_test_user["user_id"]
        
        response = requests.put(
            f"{api_base_url}/admin/users/{user_id}",
            json={"is_active": False},
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_delete_user(self, api_base_url, admin_headers, test_user_data):
        """Test admin can delete user"""
        # First create a user
        create_response = requests.post(
            f"{api_base_url}/admin/users",
            json=test_user_data,
            headers=admin_headers
        )
        user_id = create_response.json()["data"]["user_id"]
        
        # Then delete it
        response = requests.delete(
            f"{api_base_url}/admin/users/{user_id}",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_get_user_by_id(self, api_base_url, admin_headers, isolated_test_user):
        """Test admin can get specific user details"""
        user_id = isolated_test_user["user_id"]
        
        response = requests.get(
            f"{api_base_url}/admin/users/{user_id}",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "user" in data["data"]
        assert data["data"]["user"]["user_id"] == user_id
    
    def test_get_nonexistent_user(self, api_base_url, admin_headers):
        """Test getting non-existent user returns 404"""
        response = requests.get(
            f"{api_base_url}/admin/users/999999",
            headers=admin_headers
        )
        
        assert response.status_code == 404
        data = response.json()
        assert data["success"] is False


@pytest.mark.admin
@pytest.mark.api
class TestAdminSystemStats:
    """Test admin system statistics"""
    
    def test_system_has_transactions(self, api_base_url, admin_headers):
        """Test system statistics show transaction counts"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        stats = response.json()["data"]["statistics"]
        assert "total_transactions" in stats
        assert isinstance(stats["total_transactions"], int)
        assert stats["total_transactions"] >= 0
    
    def test_system_has_budgets(self, api_base_url, admin_headers):
        """Test system statistics show budget counts"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        stats = response.json()["data"]["statistics"]
        assert "active_budgets" in stats
        assert isinstance(stats["active_budgets"], int)
    
    def test_total_balance_calculation(self, api_base_url, admin_headers):
        """Test total balance across all users is calculated"""
        response = requests.get(
            f"{api_base_url}/admin/dashboard",
            headers=admin_headers
        )
        
        stats = response.json()["data"]["statistics"]
        assert "total_balance_all_users" in stats
        assert isinstance(stats["total_balance_all_users"], (int, float))


@pytest.mark.admin
@pytest.mark.api
class TestAdminUserSearch:
    """Test admin user search and filtering"""
    
    def test_search_users_by_role(self, api_base_url, admin_headers):
        """Test filtering users by role"""
        response = requests.get(
            f"{api_base_url}/admin/users?role=admin",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        
        if data["data"]:  # If there are admin users
            for user in data["data"]:
                assert user["role"] == "admin"
    
    def test_search_users_by_status(self, api_base_url, admin_headers):
        """Test filtering users by active status"""
        response = requests.get(
            f"{api_base_url}/admin/users?is_active=true",
            headers=admin_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        
        if data["data"]:  # If there are active users
            for user in data["data"]:
                assert user["is_active"] is True
