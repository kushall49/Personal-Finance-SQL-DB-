"""
Authentication Tests
Test login, registration, password validation, and JWT handling
"""

import pytest
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv('API_BASE_URL', 'http://localhost:5000') + '/api'
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'Admin123!'
USER_USERNAME = 'john_doe'
USER_PASSWORD = 'Student123!'


@pytest.mark.auth
@pytest.mark.smoke
class TestLogin:
    """Test login functionality"""
    
    def test_admin_login_success(self, api_base_url):
        """Test successful admin login"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "token" in data["data"]
        assert "user" in data["data"]
        assert data["data"]["user"]["role"] == "admin"
        assert data["data"]["user"]["username"] == ADMIN_USERNAME
    
    def test_user_login_success(self, api_base_url):
        """Test successful user login"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"username": USER_USERNAME, "password": USER_PASSWORD},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "token" in data["data"]
        assert data["data"]["user"]["role"] == "user"
        assert data["data"]["user"]["username"] == USER_USERNAME
    
    def test_login_invalid_username(self, api_base_url):
        """Test login with invalid username"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"username": "nonexistent_user", "password": "anypassword"},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert "error" in data
    
    def test_login_invalid_password(self, api_base_url):
        """Test login with invalid password"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"username": ADMIN_USERNAME, "password": "wrongpassword"},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
        assert "error" in data
    
    def test_login_missing_username(self, api_base_url):
        """Test login without username"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"password": "somepassword"},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
    
    def test_login_missing_password(self, api_base_url):
        """Test login without password"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"username": "someuser"},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
    
    def test_login_empty_credentials(self, api_base_url):
        """Test login with empty credentials"""
        response = requests.post(
            f"{api_base_url}/auth/login",
            json={"username": "", "password": ""},
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False


@pytest.mark.auth
class TestRegistration:
    """Test user registration"""
    
    def test_register_with_weak_password(self, api_base_url):
        """Test registration with weak password"""
        response = requests.post(
            f"{api_base_url}/auth/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "weak"
            },
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
        assert "password" in data["error"]["message"].lower()
    
    def test_register_with_short_password(self, api_base_url):
        """Test registration with short password"""
        response = requests.post(
            f"{api_base_url}/auth/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "Ab1!"
            },
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
    
    def test_register_without_uppercase(self, api_base_url):
        """Test registration without uppercase letter"""
        response = requests.post(
            f"{api_base_url}/auth/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "lowercase123!"
            },
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
    
    def test_register_without_number(self, api_base_url):
        """Test registration without number"""
        response = requests.post(
            f"{api_base_url}/auth/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "NoNumbers!"
            },
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False
    
    def test_register_without_special_char(self, api_base_url):
        """Test registration without special character"""
        response = requests.post(
            f"{api_base_url}/auth/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "NoSpecial123"
            },
            headers={"Content-Type": "application/json"}
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data["success"] is False


@pytest.mark.auth
@pytest.mark.security
class TestJWTToken:
    """Test JWT token handling"""
    
    def test_access_with_valid_token(self, api_base_url, user_token):
        """Test accessing endpoint with valid token"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_access_without_token(self, api_base_url):
        """Test accessing protected endpoint without token"""
        response = requests.get(f"{api_base_url}/user/dashboard")
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_access_with_invalid_token(self, api_base_url):
        """Test accessing endpoint with invalid token"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers={"Authorization": "Bearer invalid_token_here"}
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_access_with_malformed_token(self, api_base_url):
        """Test accessing endpoint with malformed token"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers={"Authorization": "InvalidFormat"}
        )
        
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False
    
    def test_token_contains_user_info(self, api_base_url, user_token):
        """Test that token allows access to user's own data"""
        response = requests.get(
            f"{api_base_url}/user/dashboard",
            headers={"Authorization": f"Bearer {user_token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        # Verify we get user-specific data
        assert "total_balance" in data["data"] or "user_id" in data["data"]


@pytest.mark.auth
@pytest.mark.smoke
class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_health_check_success(self, api_base_url):
        """Test health check endpoint"""
        response = requests.get(f"{api_base_url}/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "message" in data
    
    def test_health_check_no_auth_required(self, api_base_url):
        """Test health check doesn't require authentication"""
        response = requests.get(f"{api_base_url}/health")
        
        assert response.status_code == 200
        # Should work without any Authorization header
