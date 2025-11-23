"""
Authentication Module for Personal Finance Tracker
Implements JWT token-based authentication with role-based access control (RBAC)
Supports: Admin (Teacher) and User (Student) roles
"""

import jwt
import bcrypt
import hashlib
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify, g
import os
from typing import Dict, Optional, Tuple
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import configuration
from config import get_config
config = get_config()

# ============================================================
# CONFIGURATION
# ============================================================

# JWT Configuration from config module
JWT_SECRET_KEY = config.JWT_SECRET_KEY
JWT_ALGORITHM = config.JWT_ALGORITHM
JWT_EXPIRATION_HOURS = config.JWT_EXPIRATION_HOURS

# Password requirements from config
MIN_PASSWORD_LENGTH = config.MIN_PASSWORD_LENGTH
MAX_PASSWORD_LENGTH = config.MAX_PASSWORD_LENGTH

# Rate limiting from config
MAX_LOGIN_ATTEMPTS = config.MAX_LOGIN_ATTEMPTS
LOGIN_ATTEMPT_WINDOW = config.LOGIN_ATTEMPT_WINDOW

# ============================================================
# PASSWORD HASHING FUNCTIONS
# ============================================================

def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt with salt.
    
    Args:
        password: Plain text password
        
    Returns:
        Hashed password string (bcrypt format)
        
    Example:
        >>> hashed = hash_password("student123")
        >>> print(hashed)
        $2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG
    """
    if not password or len(password) < MIN_PASSWORD_LENGTH:
        raise ValueError(f"Password must be at least {MIN_PASSWORD_LENGTH} characters")
    
    if len(password) > MAX_PASSWORD_LENGTH:
        raise ValueError(f"Password must not exceed {MAX_PASSWORD_LENGTH} characters")
    
    # Generate salt and hash password
    salt = bcrypt.gensalt(rounds=12)  # 12 rounds = good security/performance balance
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against its hash.
    
    Args:
        plain_password: Plain text password to verify
        hashed_password: Bcrypt hashed password from database
        
    Returns:
        True if password matches, False otherwise
        
    Example:
        >>> hashed = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG"
        >>> verify_password("student123", hashed)
        True
        >>> verify_password("wrong_password", hashed)
        False
    """
    try:
        return bcrypt.checkpw(
            plain_password.encode('utf-8'),
            hashed_password.encode('utf-8')
        )
    except Exception as e:
        print(f"Password verification error: {e}")
        return False


# ============================================================
# JWT TOKEN FUNCTIONS
# ============================================================

def generate_jwt_token(user_id: int, username: str, role: str, email: str) -> str:
    """
    Generate JWT token with user information and role.
    
    Args:
        user_id: User's database ID
        username: User's username
        role: User's role ('admin' or 'user')
        email: User's email address
        
    Returns:
        JWT token string
        
    Token Payload:
        - user_id: User identifier
        - username: Username
        - role: User role (admin/user)
        - email: User email
        - iat: Issued at timestamp
        - exp: Expiration timestamp
        
    Example:
        >>> token = generate_jwt_token(3, "john_doe", "user", "john@example.com")
        >>> print(token)
        eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjozLCJ1c2VybmFtZSI6ImpvaG...
    """
    now = datetime.utcnow()
    expiration = now + timedelta(hours=JWT_EXPIRATION_HOURS)
    
    payload = {
        'user_id': user_id,
        'username': username,
        'role': role,
        'email': email,
        'iat': now,
        'exp': expiration
    }
    
    token = jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return token


def decode_jwt_token(token: str) -> Optional[Dict]:
    """
    Decode and verify JWT token.
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded payload dict if valid, None if invalid/expired
        
    Example:
        >>> token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
        >>> payload = decode_jwt_token(token)
        >>> print(payload)
        {'user_id': 3, 'username': 'john_doe', 'role': 'user', 'email': 'john@example.com'}
    """
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        print("Token has expired")
        return None
    except jwt.InvalidTokenError as e:
        print(f"Invalid token: {e}")
        return None


def hash_token_for_storage(token: str) -> str:
    """
    Hash JWT token for secure storage in database.
    We store hashed tokens to prevent token theft from database.
    
    Args:
        token: JWT token string
        
    Returns:
        SHA256 hash of token
    """
    return hashlib.sha256(token.encode('utf-8')).hexdigest()


# ============================================================
# AUTHENTICATION DECORATORS
# ============================================================

def login_required(f):
    """
    Decorator to protect routes requiring any authenticated user.
    Extracts JWT token from Authorization header and validates it.
    Sets g.current_user with user information if valid.
    
    Usage:
        @app.route('/api/transactions')
        @login_required
        def get_transactions():
            user_id = g.current_user['user_id']
            # ... rest of the code
            
    Authorization Header Format:
        Authorization: Bearer <JWT_TOKEN>
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Extract token from Authorization header
        auth_header = request.headers.get('Authorization')
        
        if not auth_header:
            return jsonify({
                'success': False,
                'error': {
                    'code': 'AUTH_REQUIRED',
                    'message': 'Authorization header is required'
                }
            }), 401
        
        # Check for Bearer token format
        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return jsonify({
                'success': False,
                'error': {
                    'code': 'INVALID_AUTH_FORMAT',
                    'message': 'Authorization header must be: Bearer <token>'
                }
            }), 401
        
        token = parts[1]
        
        # Decode and verify token
        payload = decode_jwt_token(token)
        if not payload:
            return jsonify({
                'success': False,
                'error': {
                    'code': 'INVALID_TOKEN',
                    'message': 'Invalid or expired token'
                }
            }), 401
        
        # Store user info in Flask's g object (available throughout request)
        g.current_user = payload
        g.token = token
        
        return f(*args, **kwargs)
    
    return decorated_function


def admin_required(f):
    """
    Decorator to protect routes requiring admin (teacher) access.
    Must be used together with or after @login_required.
    Checks if authenticated user has 'admin' role.
    
    Usage:
        @app.route('/api/admin/users')
        @login_required
        @admin_required
        def get_all_users():
            # Only admins can access this
            # ... rest of the code
            
    Returns 403 Forbidden if user is not an admin.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is authenticated (login_required should be called first)
        if not hasattr(g, 'current_user'):
            return jsonify({
                'success': False,
                'error': {
                    'code': 'AUTH_REQUIRED',
                    'message': 'Authentication required'
                }
            }), 401
        
        # Check if user has admin role
        if g.current_user.get('role') != 'admin':
            return jsonify({
                'success': False,
                'error': {
                    'code': 'ADMIN_REQUIRED',
                    'message': 'This action requires administrator privileges'
                }
            }), 403
        
        return f(*args, **kwargs)
    
    return decorated_function


def user_required(f):
    """
    Decorator to protect routes requiring regular user (student) access.
    Must be used together with or after @login_required.
    Checks if authenticated user has 'user' role.
    
    Usage:
        @app.route('/api/user/profile')
        @login_required
        @user_required
        def get_user_profile():
            # Only regular users can access this
            # ... rest of the code
            
    Returns 403 Forbidden if user is not a regular user (i.e., is admin).
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not hasattr(g, 'current_user'):
            return jsonify({
                'success': False,
                'error': {
                    'code': 'AUTH_REQUIRED',
                    'message': 'Authentication required'
                }
            }), 401
        
        if g.current_user.get('role') != 'user':
            return jsonify({
                'success': False,
                'error': {
                    'code': 'USER_REQUIRED',
                    'message': 'This action is only available to regular users'
                }
            }), 403
        
        return f(*args, **kwargs)
    
    return decorated_function


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_current_user_id() -> Optional[int]:
    """
    Get current authenticated user's ID from Flask g object.
    
    Returns:
        User ID if authenticated, None otherwise
        
    Usage:
        user_id = get_current_user_id()
        if user_id:
            # User is authenticated
    """
    return g.current_user.get('user_id') if hasattr(g, 'current_user') else None


def get_current_user_role() -> Optional[str]:
    """
    Get current authenticated user's role from Flask g object.
    
    Returns:
        User role ('admin' or 'user') if authenticated, None otherwise
    """
    return g.current_user.get('role') if hasattr(g, 'current_user') else None


def is_admin() -> bool:
    """
    Check if current user is an admin.
    
    Returns:
        True if current user is admin, False otherwise
    """
    return get_current_user_role() == 'admin'


def is_user() -> bool:
    """
    Check if current user is a regular user.
    
    Returns:
        True if current user is regular user, False otherwise
    """
    return get_current_user_role() == 'user'


def validate_password_strength(password: str) -> Tuple[bool, str]:
    """
    Validate password strength according to security requirements.
    
    Requirements:
        - Minimum 8 characters
        - Maximum 128 characters
        - At least one uppercase letter
        - At least one lowercase letter
        - At least one digit
        - At least one special character
        
    Args:
        password: Plain text password to validate
        
    Returns:
        Tuple of (is_valid, error_message)
        
    Example:
        >>> is_valid, message = validate_password_strength("Test123!")
        >>> print(is_valid, message)
        True, "Password is strong"
    """
    if not password:
        return False, "Password is required"
    
    if len(password) < MIN_PASSWORD_LENGTH:
        return False, f"Password must be at least {MIN_PASSWORD_LENGTH} characters"
    
    if len(password) > MAX_PASSWORD_LENGTH:
        return False, f"Password must not exceed {MAX_PASSWORD_LENGTH} characters"
    
    # Check for uppercase
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"
    
    # Check for lowercase
    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter"
    
    # Check for digit
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one digit"
    
    # Check for special character
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    if not any(c in special_chars for c in password):
        return False, f"Password must contain at least one special character ({special_chars})"
    
    return True, "Password is strong"


def sanitize_user_data(user: Dict) -> Dict:
    """
    Remove sensitive data from user object before sending to client.
    
    Args:
        user: User dictionary from database
        
    Returns:
        Sanitized user dictionary (without password_hash, etc.)
        
    Example:
        >>> user = {'user_id': 3, 'username': 'john', 'password_hash': '$2b$12$...', 'email': 'john@example.com'}
        >>> clean_user = sanitize_user_data(user)
        >>> print(clean_user)
        {'user_id': 3, 'username': 'john', 'email': 'john@example.com'}
    """
    # Remove sensitive fields
    sensitive_fields = ['password_hash', 'password', 'token_hash']
    
    cleaned = user.copy()
    for field in sensitive_fields:
        cleaned.pop(field, None)
    
    return cleaned


# ============================================================
# TOKEN BLACKLIST (for logout functionality)
# ============================================================

# In production, use Redis or database for token blacklist
# This is a simple in-memory implementation for demo
_token_blacklist = set()


def blacklist_token(token: str) -> None:
    """
    Add token to blacklist (for logout).
    In production, store this in Redis or database.
    
    Args:
        token: JWT token to blacklist
    """
    token_hash = hash_token_for_storage(token)
    _token_blacklist.add(token_hash)


def is_token_blacklisted(token: str) -> bool:
    """
    Check if token is blacklisted.
    
    Args:
        token: JWT token to check
        
    Returns:
        True if token is blacklisted, False otherwise
    """
    token_hash = hash_token_for_storage(token)
    return token_hash in _token_blacklist


def clear_blacklist() -> None:
    """
    Clear all blacklisted tokens.
    Useful for testing or periodic cleanup.
    """
    _token_blacklist.clear()


# ============================================================
# RATE LIMITING (simple implementation)
# ============================================================

from collections import defaultdict
from time import time

# Store login attempts: {ip_address: [(timestamp1, timestamp2, ...)]}
_login_attempts = defaultdict(list)

# Configuration
MAX_LOGIN_ATTEMPTS = 5
LOGIN_ATTEMPT_WINDOW = 300  # 5 minutes in seconds


def record_login_attempt(ip_address: str) -> None:
    """
    Record a login attempt from IP address.
    
    Args:
        ip_address: IP address of the request
    """
    now = time()
    _login_attempts[ip_address].append(now)
    
    # Clean up old attempts (outside the window)
    _login_attempts[ip_address] = [
        t for t in _login_attempts[ip_address]
        if now - t < LOGIN_ATTEMPT_WINDOW
    ]


def is_rate_limited(ip_address: str) -> bool:
    """
    Check if IP address has exceeded rate limit for login attempts.
    
    Args:
        ip_address: IP address to check
        
    Returns:
        True if rate limited, False otherwise
    """
    now = time()
    attempts = _login_attempts.get(ip_address, [])
    
    # Count attempts within the time window
    recent_attempts = [t for t in attempts if now - t < LOGIN_ATTEMPT_WINDOW]
    
    return len(recent_attempts) >= MAX_LOGIN_ATTEMPTS


def clear_login_attempts(ip_address: str) -> None:
    """
    Clear login attempts for IP address (after successful login).
    
    Args:
        ip_address: IP address to clear
    """
    if ip_address in _login_attempts:
        del _login_attempts[ip_address]


# ============================================================
# EXAMPLE USAGE IN FLASK APP
# ============================================================

"""
Example integration in Flask app:

from flask import Flask, request, jsonify, g
from auth import (
    login_required, admin_required, hash_password, verify_password,
    generate_jwt_token, get_current_user_id, is_admin
)

app = Flask(__name__)

# Login endpoint
@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    # Get user from database
    user = db.execute("SELECT * FROM Users WHERE username = ?", (username,)).fetchone()
    
    if not user or not verify_password(password, user['password_hash']):
        return jsonify({'success': False, 'error': 'Invalid credentials'}), 401
    
    # Generate JWT token
    token = generate_jwt_token(
        user_id=user['user_id'],
        username=user['username'],
        role=user['role'],
        email=user['email']
    )
    
    return jsonify({
        'success': True,
        'data': {
            'token': token,
            'user': {
                'user_id': user['user_id'],
                'username': user['username'],
                'role': user['role'],
                'email': user['email']
            }
        }
    })

# Protected user endpoint
@app.route('/api/transactions', methods=['GET'])
@login_required
def get_transactions():
    user_id = get_current_user_id()
    
    # User can only see their own transactions
    transactions = db.execute(
        "SELECT * FROM Transactions t JOIN Accounts a ON t.account_id = a.account_id WHERE a.user_id = ?",
        (user_id,)
    ).fetchall()
    
    return jsonify({'success': True, 'data': transactions})

# Admin-only endpoint
@app.route('/api/admin/users', methods=['GET'])
@login_required
@admin_required
def get_all_users():
    # Admin can see all users
    users = db.execute("SELECT * FROM Users").fetchall()
    return jsonify({'success': True, 'data': users})
"""

# ============================================================
# END OF AUTHENTICATION MODULE
# ============================================================

if __name__ == '__main__':
    # Test password hashing
    print("=== Password Hashing Test ===")
    test_password = "Student123!"
    hashed = hash_password(test_password)
    print(f"Original: {test_password}")
    print(f"Hashed: {hashed}")
    print(f"Verification: {verify_password(test_password, hashed)}")
    print(f"Wrong password: {verify_password('wrong', hashed)}")
    
    print("\n=== JWT Token Test ===")
    token = generate_jwt_token(1, "test_user", "admin", "test@example.com")
    print(f"Generated Token: {token}")
    
    decoded = decode_jwt_token(token)
    print(f"Decoded Payload: {decoded}")
    
    print("\n=== Password Strength Test ===")
    weak_passwords = ["short", "nouppercaseorno123!", "NOLOWERCASE123!", "NoSpecialChar123", "NoDigit!"]
    strong_password = "SecurePass123!"
    
    for pwd in weak_passwords:
        valid, msg = validate_password_strength(pwd)
        print(f"{pwd}: {msg}")
    
    valid, msg = validate_password_strength(strong_password)
    print(f"{strong_password}: {msg}")
