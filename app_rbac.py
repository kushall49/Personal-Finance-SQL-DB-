"""
Personal Finance & Expense Tracker - Full Backend with Role-Based Access Control (RBAC)
Teacher-Student System: Admin (Teacher) manages Users (Students)
SQLite Database Implementation with JWT Authentication
"""

from flask import Flask, request, jsonify, g, render_template, send_from_directory
from flask_cors import CORS
import sqlite3
from datetime import datetime, date, timedelta
from typing import Dict, List, Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import configuration and authentication modules
from config import get_config
from auth import (
    login_required, admin_required, user_required,
    hash_password, verify_password, generate_jwt_token,
    get_current_user_id, get_current_user_role, is_admin,
    validate_password_strength, sanitize_user_data,
    record_login_attempt, is_rate_limited, clear_login_attempts,
    blacklist_token, is_token_blacklisted
)

# ============================================================
# FLASK APP CONFIGURATION
# ============================================================

# Get configuration based on environment
config = get_config()

app = Flask(__name__)
CORS(app, origins=config.CORS_ORIGINS)  # Enable CORS with config

# Database configuration from config module
DATABASE = config.DATABASE_PATH

# ============================================================
# DATABASE FUNCTIONS
# ============================================================

def get_db():
    """Get database connection with Row factory"""
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


def init_database():
    """Initialize SQLite database with enhanced schema including Admin tables"""
    db = get_db()
    cursor = db.cursor()
    
    print("\n🏦 Initializing Personal Finance Tracker with RBAC...")
    
    # Create Users table with role column
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT,
            phone TEXT,
            role TEXT CHECK(role IN ('admin', 'user')) DEFAULT 'user',
            is_active INTEGER DEFAULT 1,
            created_by INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES Users(user_id) ON DELETE SET NULL
        )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_role ON Users(role)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_email ON Users(email)')
    
    # Create Accounts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Accounts (
            account_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            account_name TEXT NOT NULL,
            account_type TEXT CHECK(account_type IN ('bank', 'cash', 'credit_card', 'debit_card', 'digital_wallet', 'investment')) NOT NULL,
            balance REAL DEFAULT 0.00,
            currency TEXT DEFAULT 'INR',
            account_number TEXT,
            bank_name TEXT,
            description TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
        )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_accounts_user ON Accounts(user_id)')
    
    # Create Categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT UNIQUE NOT NULL,
            category_type TEXT CHECK(category_type IN ('income', 'expense')) NOT NULL,
            parent_category_id INTEGER,
            description TEXT,
            icon TEXT,
            color TEXT,
            is_system_default INTEGER DEFAULT 0,
            created_by INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (parent_category_id) REFERENCES Categories(category_id) ON DELETE SET NULL,
            FOREIGN KEY (created_by) REFERENCES Users(user_id) ON DELETE SET NULL
        )
    ''')
    
    # Create Transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            transaction_type TEXT CHECK(transaction_type IN ('income', 'expense', 'transfer')) NOT NULL,
            transaction_date DATE NOT NULL,
            description TEXT,
            notes TEXT,
            receipt_path TEXT,
            is_recurring INTEGER DEFAULT 0,
            recurring_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE,
            FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE RESTRICT
        )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_transactions_account ON Transactions(account_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_transactions_date ON Transactions(transaction_date)')
    
    # Create Budgets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Budgets (
            budget_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            account_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            period_type TEXT CHECK(period_type IN ('daily', 'weekly', 'monthly', 'yearly')) NOT NULL,
            start_date DATE NOT NULL,
            end_date DATE NOT NULL,
            alert_threshold REAL DEFAULT 85.00,
            max_limit REAL,
            set_by INTEGER,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE CASCADE,
            FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE,
            FOREIGN KEY (set_by) REFERENCES Users(user_id) ON DELETE SET NULL
        )
    ''')
    
    # Create Recurring Payments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Recurring_Payments (
            recurring_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            account_id INTEGER NOT NULL,
            payment_name TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            frequency TEXT CHECK(frequency IN ('daily', 'weekly', 'monthly', 'yearly')) NOT NULL,
            start_date DATE NOT NULL,
            next_payment_date DATE NOT NULL,
            end_date DATE,
            auto_pay INTEGER DEFAULT 0,
            description TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE RESTRICT,
            FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE
        )
    ''')
    
    # Create Admin Audit Log table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Admin_Audit_Log (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            admin_id INTEGER NOT NULL,
            action TEXT NOT NULL,
            target_table TEXT,
            target_id INTEGER,
            old_value TEXT,
            new_value TEXT,
            ip_address TEXT,
            user_agent TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (admin_id) REFERENCES Users(user_id) ON DELETE CASCADE
        )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_audit_admin ON Admin_Audit_Log(admin_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_audit_action ON Admin_Audit_Log(action)')
    
    # Seed data if database is empty
    cursor.execute('SELECT COUNT(*) FROM Users')
    if cursor.fetchone()[0] == 0:
        print("📝 Seeding initial data...")
        
        # Insert Admin (Teacher)
        admin_password = hash_password("Admin123!")
        cursor.execute('''
            INSERT INTO Users (username, email, password_hash, full_name, role, is_active)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('admin', 'admin@finance.com', admin_password, 'System Administrator', 'admin', 1))
        
        # Insert Users (Students)
        user1_password = hash_password("Student123!")
        cursor.execute('''
            INSERT INTO Users (username, email, password_hash, full_name, phone, role, created_by, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', ('john_doe', 'john.doe@student.com', user1_password, 'John Doe', '9876543210', 'user', 1, 1))
        
        user2_password = hash_password("Student123!")
        cursor.execute('''
            INSERT INTO Users (username, email, password_hash, full_name, phone, role, created_by, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', ('jane_smith', 'jane.smith@student.com', user2_password, 'Jane Smith', '9876543211', 'user', 1, 1))
        
        # Insert Accounts for john_doe (user_id = 2)
        cursor.execute('''
            INSERT INTO Accounts (user_id, account_name, account_type, balance, currency, bank_name, account_number)
            VALUES 
            (2, 'Primary Savings', 'bank', 125000.00, 'INR', 'HDFC Bank', '1234567890'),
            (2, 'Cash Wallet', 'cash', 5000.00, 'INR', NULL, NULL),
            (2, 'ICICI Credit Card', 'credit_card', -5000.00, 'INR', 'ICICI Bank', '4532********1234')
        ''')
        
        # Insert Accounts for jane_smith (user_id = 3)
        cursor.execute('''
            INSERT INTO Accounts (user_id, account_name, account_type, balance, currency, bank_name, account_number)
            VALUES 
            (3, 'SBI Savings', 'bank', 85000.00, 'INR', 'SBI Bank', '9876543210'),
            (3, 'Paytm Wallet', 'digital_wallet', 2500.00, 'INR', NULL, NULL)
        ''')
        
        # Insert Categories (created by admin)
        categories = [
            ('Salary', 'income', 'Monthly salary income', '💰', '#28A745', 1),
            ('Freelance', 'income', 'Freelance project income', '💼', '#28A745', 1),
            ('Food & Dining', 'expense', 'Groceries, restaurants', '🍔', '#FF6384', 1),
            ('Transport', 'expense', 'Fuel, public transport', '🚗', '#36A2EB', 1),
            ('Housing', 'expense', 'Rent, mortgage', '🏠', '#FFCE56', 1),
            ('Utilities', 'expense', 'Electricity, water, internet', '💡', '#4BC0C0', 1),
            ('Entertainment', 'expense', 'Movies, subscriptions', '🎬', '#9966FF', 1)
        ]
        
        for cat_name, cat_type, desc, icon, color, is_default in categories:
            cursor.execute('''
                INSERT INTO Categories (category_name, category_type, description, icon, color, is_system_default, created_by)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (cat_name, cat_type, desc, icon, color, is_default, 1))
        
        # Insert Transactions for john_doe
        cursor.execute('''
            INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
            VALUES 
            (1, 1, 85000.00, 'income', '2025-11-01', 'Monthly Salary - November 2025'),
            (1, 5, 25000.00, 'expense', '2025-11-01', 'Monthly Rent Payment'),
            (1, 3, 1500.00, 'expense', '2025-11-15', 'Dinner at restaurant'),
            (1, 3, 2500.00, 'expense', '2025-11-10', 'Weekly grocery shopping'),
            (1, 4, 1200.00, 'expense', '2025-11-12', 'Petrol refill')
        ''')
        
        # Insert Transactions for jane_smith
        cursor.execute('''
            INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
            VALUES 
            (4, 1, 75000.00, 'income', '2025-11-01', 'Monthly Salary'),
            (4, 5, 20000.00, 'expense', '2025-11-01', 'Rent Payment'),
            (4, 3, 3500.00, 'expense', '2025-11-12', 'Grocery shopping')
        ''')
        
        # Insert Budgets
        cursor.execute('''
            INSERT INTO Budgets (category_id, account_id, amount, period_type, start_date, end_date, alert_threshold, max_limit, set_by)
            VALUES 
            (3, 1, 8000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00, 10000.00, 1),
            (4, 1, 3000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00, 5000.00, 1),
            (3, 4, 6000.00, 'monthly', '2025-11-01', '2025-11-30', 80.00, 8000.00, 1)
        ''')
        
        # Insert Recurring Payments
        cursor.execute('''
            INSERT INTO Recurring_Payments (category_id, account_id, payment_name, amount, frequency, start_date, next_payment_date, auto_pay)
            VALUES 
            (7, 1, 'Netflix Subscription', 799.00, 'monthly', '2025-01-10', '2025-12-10', 1),
            (6, 1, 'Internet Bill', 999.00, 'monthly', '2025-01-01', '2025-12-01', 1)
        ''')
        
        print("✓ Seed data inserted successfully")
    
    db.commit()
    db.close()
    
    print("✓ Database initialized successfully\n")


def log_admin_action(admin_id: int, action: str, target_table: str = None, target_id: int = None, 
                     old_value: str = None, new_value: str = None):
    """Log admin actions for audit trail"""
    db = get_db()
    ip_address = request.remote_addr if request else None
    user_agent = request.headers.get('User-Agent') if request else None
    
    db.execute('''
        INSERT INTO Admin_Audit_Log (admin_id, action, target_table, target_id, old_value, new_value, ip_address, user_agent)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (admin_id, action, target_table, target_id, old_value, new_value, ip_address, user_agent))
    
    db.commit()
    db.close()


# ============================================================
# AUTHENTICATION ROUTES
# ============================================================

@app.route('/api/auth/login', methods=['POST'])
def login():
    """
    Login endpoint for both Admin and User roles.
    Returns JWT token with role information.
    
    Request Body:
        {
            "username": "john_doe",
            "password": "Student123!"
        }
        
    Response:
        {
            "success": true,
            "data": {
                "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "user": {
                    "user_id": 2,
                    "username": "john_doe",
                    "role": "user",
                    "email": "john.doe@student.com",
                    "full_name": "John Doe"
                }
            }
        }
    """
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({
                'success': False,
                'error': {'code': 'MISSING_FIELDS', 'message': 'Username and password are required'}
            }), 400
        
        # Check rate limiting
        ip_address = request.remote_addr
        if is_rate_limited(ip_address):
            return jsonify({
                'success': False,
                'error': {'code': 'RATE_LIMITED', 'message': 'Too many login attempts. Please try again later.'}
            }), 429
        
        # Get user from database
        db = get_db()
        user = db.execute(
            'SELECT * FROM Users WHERE username = ? AND is_active = 1',
            (username,)
        ).fetchone()
        
        if not user:
            record_login_attempt(ip_address)
            return jsonify({
                'success': False,
                'error': {'code': 'INVALID_CREDENTIALS', 'message': 'Invalid username or password'}
            }), 401
        
        # Verify password
        if not verify_password(password, user['password_hash']):
            record_login_attempt(ip_address)
            return jsonify({
                'success': False,
                'error': {'code': 'INVALID_CREDENTIALS', 'message': 'Invalid username or password'}
            }), 401
        
        # Clear login attempts on successful login
        clear_login_attempts(ip_address)
        
        # Update last login timestamp
        db.execute(
            'UPDATE Users SET last_login = CURRENT_TIMESTAMP WHERE user_id = ?',
            (user['user_id'],)
        )
        db.commit()
        db.close()
        
        # Generate JWT token
        token = generate_jwt_token(
            user_id=user['user_id'],
            username=user['username'],
            role=user['role'],
            email=user['email']
        )
        
        # Log admin login
        if user['role'] == 'admin':
            log_admin_action(user['user_id'], 'LOGIN')
        
        return jsonify({
            'success': True,
            'data': {
                'token': token,
                'user': {
                    'user_id': user['user_id'],
                    'username': user['username'],
                    'role': user['role'],
                    'email': user['email'],
                    'full_name': user['full_name']
                }
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/auth/register', methods=['POST'])
def register():
    """
    Register new user (student). Only admins can create users via admin routes.
    This endpoint is for self-registration (if enabled).
    
    Request Body:
        {
            "username": "new_user",
            "email": "new@example.com",
            "password": "SecurePass123!",
            "full_name": "New User",
            "phone": "9876543210"
        }
    """
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        full_name = data.get('full_name', '').strip()
        phone = data.get('phone', '').strip()
        
        # Validate required fields
        if not all([username, email, password]):
            return jsonify({
                'success': False,
                'error': {'code': 'MISSING_FIELDS', 'message': 'Username, email, and password are required'}
            }), 400
        
        # Validate password strength
        is_valid, message = validate_password_strength(password)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': {'code': 'WEAK_PASSWORD', 'message': message}
            }), 400
        
        # Check if username or email already exists
        db = get_db()
        existing_user = db.execute(
            'SELECT user_id FROM Users WHERE username = ? OR email = ?',
            (username, email)
        ).fetchone()
        
        if existing_user:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'USER_EXISTS', 'message': 'Username or email already exists'}
            }), 409
        
        # Hash password and create user
        password_hash = hash_password(password)
        cursor = db.execute('''
            INSERT INTO Users (username, email, password_hash, full_name, phone, role, is_active)
            VALUES (?, ?, ?, ?, ?, 'user', 1)
        ''', (username, email, password_hash, full_name, phone))
        
        user_id = cursor.lastrowid
        db.commit()
        db.close()
        
        # Generate token for auto-login
        token = generate_jwt_token(
            user_id=user_id,
            username=username,
            role='user',
            email=email
        )
        
        return jsonify({
            'success': True,
            'data': {
                'token': token,
                'user': {
                    'user_id': user_id,
                    'username': username,
                    'role': 'user',
                    'email': email,
                    'full_name': full_name
                }
            }
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/auth/logout', methods=['POST'])
@login_required
def logout():
    """Logout - blacklist current JWT token"""
    try:
        token = g.token
        blacklist_token(token)
        
        return jsonify({
            'success': True,
            'message': 'Logged out successfully'
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/auth/me', methods=['GET'])
@login_required
def get_current_user():
    """Get current authenticated user information"""
    try:
        user_id = get_current_user_id()
        
        db = get_db()
        user = db.execute(
            'SELECT user_id, username, email, full_name, phone, role, created_at, last_login FROM Users WHERE user_id = ?',
            (user_id,)
        ).fetchone()
        db.close()
        
        if not user:
            return jsonify({
                'success': False,
                'error': {'code': 'USER_NOT_FOUND', 'message': 'User not found'}
            }), 404
        
        return jsonify({
            'success': True,
            'data': dict(user)
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


# ============================================================
# ADMIN ROUTES - User Management (Teacher manages Students)
# ============================================================

@app.route('/api/admin/users', methods=['GET'])
@login_required
@admin_required
def admin_get_all_users():
    """
    Admin only: Get all users (students) with summary statistics.
    
    Query Parameters:
        role: Filter by role ('admin' or 'user')
        is_active: Filter by active status (1 or 0)
        search: Search by username, email, or full_name
    """
    try:
        role_filter = request.args.get('role')
        active_filter = request.args.get('is_active')
        search = request.args.get('search', '').strip()
        
        db = get_db()
        
        query = '''
            SELECT 
                u.user_id, u.username, u.email, u.full_name, u.phone, u.role, u.is_active,
                u.created_at, u.updated_at, u.last_login,
                creator.username as created_by_username,
                COUNT(DISTINCT a.account_id) as account_count,
                COUNT(DISTINCT t.transaction_id) as transaction_count,
                COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) as total_income,
                COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) as total_expenses
            FROM Users u
            LEFT JOIN Users creator ON u.created_by = creator.user_id
            LEFT JOIN Accounts a ON u.user_id = a.user_id
            LEFT JOIN Transactions t ON a.account_id = t.account_id
            WHERE 1=1
        '''
        
        params = []
        
        if role_filter:
            query += ' AND u.role = ?'
            params.append(role_filter)
        
        if active_filter is not None:
            query += ' AND u.is_active = ?'
            params.append(int(active_filter))
        
        if search:
            query += ' AND (u.username LIKE ? OR u.email LIKE ? OR u.full_name LIKE ?)'
            search_param = f'%{search}%'
            params.extend([search_param, search_param, search_param])
        
        query += ' GROUP BY u.user_id ORDER BY u.created_at DESC'
        
        users = db.execute(query, params).fetchall()
        db.close()
        
        users_list = [dict(user) for user in users]
        
        # Remove sensitive data
        for user in users_list:
            user.pop('password_hash', None)
        
        return jsonify({
            'success': True,
            'data': users_list,
            'count': len(users_list)
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/admin/users', methods=['POST'])
@login_required
@admin_required
def admin_create_user():
    """
    Admin only: Create new user (student).
    Teacher creates student account.
    """
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        full_name = data.get('full_name', '').strip()
        phone = data.get('phone', '').strip()
        role = data.get('role', 'user')  # Admin can create both users and admins
        
        # Validate required fields
        if not all([username, email, password]):
            return jsonify({
                'success': False,
                'error': {'code': 'MISSING_FIELDS', 'message': 'Username, email, and password are required'}
            }), 400
        
        # Validate role
        if role not in ['admin', 'user']:
            return jsonify({
                'success': False,
                'error': {'code': 'INVALID_ROLE', 'message': 'Role must be admin or user'}
            }), 400
        
        # Validate password
        is_valid, message = validate_password_strength(password)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': {'code': 'WEAK_PASSWORD', 'message': message}
            }), 400
        
        # Check if user exists
        db = get_db()
        existing = db.execute(
            'SELECT user_id FROM Users WHERE username = ? OR email = ?',
            (username, email)
        ).fetchone()
        
        if existing:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'USER_EXISTS', 'message': 'Username or email already exists'}
            }), 409
        
        # Create user
        password_hash = hash_password(password)
        admin_id = get_current_user_id()
        
        cursor = db.execute('''
            INSERT INTO Users (username, email, password_hash, full_name, phone, role, created_by, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        ''', (username, email, password_hash, full_name, phone, role, admin_id))
        
        new_user_id = cursor.lastrowid
        db.commit()
        db.close()
        
        # Log action
        log_admin_action(admin_id, 'CREATE_USER', 'Users', new_user_id, 
                        None, f'Created {role} user: {username}')
        
        return jsonify({
            'success': True,
            'data': {
                'user_id': new_user_id,
                'username': username,
                'email': email,
                'role': role
            },
            'message': f'User {username} created successfully'
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/admin/users/<int:user_id>', methods=['GET'])
@login_required
@admin_required
def admin_get_user(user_id):
    """Admin only: Get detailed information about a specific user"""
    try:
        db = get_db()
        
        # Get user info with account summary
        user = db.execute('''
            SELECT 
                u.user_id, u.username, u.email, u.full_name, u.phone, u.role, u.is_active,
                u.created_at, u.updated_at, u.last_login,
                creator.username as created_by_username,
                COUNT(DISTINCT a.account_id) as account_count,
                COALESCE(SUM(a.balance), 0) as total_balance
            FROM Users u
            LEFT JOIN Users creator ON u.created_by = creator.user_id
            LEFT JOIN Accounts a ON u.user_id = a.user_id AND a.is_active = 1
            WHERE u.user_id = ?
            GROUP BY u.user_id
        ''', (user_id,)).fetchone()
        
        if not user:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'USER_NOT_FOUND', 'message': 'User not found'}
            }), 404
        
        # Get user's accounts
        accounts = db.execute('''
            SELECT account_id, account_name, account_type, balance, currency, is_active
            FROM Accounts
            WHERE user_id = ?
        ''', (user_id,)).fetchall()
        
        # Get recent transactions
        transactions = db.execute('''
            SELECT 
                t.transaction_id, t.amount, t.transaction_type, t.transaction_date, t.description,
                c.category_name, a.account_name
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            JOIN Categories c ON t.category_id = c.category_id
            WHERE a.user_id = ?
            ORDER BY t.transaction_date DESC, t.created_at DESC
            LIMIT 10
        ''', (user_id,)).fetchall()
        
        db.close()
        
        return jsonify({
            'success': True,
            'data': {
                'user': dict(user),
                'accounts': [dict(acc) for acc in accounts],
                'recent_transactions': [dict(txn) for txn in transactions]
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/admin/users/<int:user_id>', methods=['PUT'])
@login_required
@admin_required
def admin_update_user(user_id):
    """Admin only: Update user information"""
    try:
        data = request.get_json()
        
        db = get_db()
        
        # Get current user data for audit log
        old_user = db.execute('SELECT * FROM Users WHERE user_id = ?', (user_id,)).fetchone()
        if not old_user:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'USER_NOT_FOUND', 'message': 'User not found'}
            }), 404
        
        # Build update query dynamically
        update_fields = []
        params = []
        
        if 'full_name' in data:
            update_fields.append('full_name = ?')
            params.append(data['full_name'])
        
        if 'phone' in data:
            update_fields.append('phone = ?')
            params.append(data['phone'])
        
        if 'email' in data:
            update_fields.append('email = ?')
            params.append(data['email'])
        
        if 'is_active' in data:
            update_fields.append('is_active = ?')
            params.append(int(data['is_active']))
        
        if 'role' in data and data['role'] in ['admin', 'user']:
            update_fields.append('role = ?')
            params.append(data['role'])
        
        if not update_fields:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'NO_UPDATES', 'message': 'No fields to update'}
            }), 400
        
        # Add updated_at
        update_fields.append('updated_at = CURRENT_TIMESTAMP')
        params.append(user_id)
        
        # Execute update
        query = f"UPDATE Users SET {', '.join(update_fields)} WHERE user_id = ?"
        db.execute(query, params)
        db.commit()
        db.close()
        
        # Log action
        admin_id = get_current_user_id()
        log_admin_action(admin_id, 'UPDATE_USER', 'Users', user_id, 
                        str(dict(old_user)), str(data))
        
        return jsonify({
            'success': True,
            'message': 'User updated successfully'
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/admin/users/<int:user_id>', methods=['DELETE'])
@login_required
@admin_required
def admin_delete_user(user_id):
    """Admin only: Delete user (soft delete by setting is_active = 0)"""
    try:
        admin_id = get_current_user_id()
        
        # Prevent admin from deleting themselves
        if user_id == admin_id:
            return jsonify({
                'success': False,
                'error': {'code': 'CANNOT_DELETE_SELF', 'message': 'Cannot delete your own account'}
            }), 400
        
        db = get_db()
        
        # Check if user exists
        user = db.execute('SELECT * FROM Users WHERE user_id = ?', (user_id,)).fetchone()
        if not user:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'USER_NOT_FOUND', 'message': 'User not found'}
            }), 404
        
        # Soft delete
        db.execute('UPDATE Users SET is_active = 0, updated_at = CURRENT_TIMESTAMP WHERE user_id = ?', (user_id,))
        db.commit()
        db.close()
        
        # Log action
        log_admin_action(admin_id, 'DELETE_USER', 'Users', user_id, 
                        f"User: {user['username']}", 'is_active = 0')
        
        return jsonify({
            'success': True,
            'message': 'User deleted successfully'
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/admin/dashboard', methods=['GET'])
@login_required
@admin_required
def admin_dashboard():
    """
    Admin only: Get system-wide dashboard statistics.
    Teacher sees overall class performance.
    """
    try:
        db = get_db()
        
        # Overall statistics
        stats = db.execute('''
            SELECT 
                (SELECT COUNT(*) FROM Users WHERE role = 'user' AND is_active = 1) as active_users,
                (SELECT COUNT(*) FROM Users WHERE role = 'admin') as admin_count,
                (SELECT COUNT(*) FROM Transactions) as total_transactions,
                (SELECT COALESCE(SUM(balance), 0) FROM Accounts WHERE is_active = 1) as total_balance_all_users,
                (SELECT COUNT(*) FROM Categories) as total_categories,
                (SELECT COUNT(*) FROM Budgets WHERE is_active = 1) as active_budgets
        ''').fetchone()
        
        # Top users by transaction count
        top_users = db.execute('''
            SELECT 
                u.user_id, u.username, u.full_name,
                COUNT(t.transaction_id) as transaction_count,
                COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) as total_income,
                COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) as total_expenses
            FROM Users u
            LEFT JOIN Accounts a ON u.user_id = a.user_id
            LEFT JOIN Transactions t ON a.account_id = t.account_id
            WHERE u.role = 'user' AND u.is_active = 1
            GROUP BY u.user_id
            ORDER BY transaction_count DESC
            LIMIT 5
        ''').fetchall()
        
        # Recent admin actions
        recent_actions = db.execute('''
            SELECT 
                al.log_id, al.action, al.target_table, al.created_at,
                u.username as admin_username
            FROM Admin_Audit_Log al
            JOIN Users u ON al.admin_id = u.user_id
            ORDER BY al.created_at DESC
            LIMIT 10
        ''').fetchall()
        
        db.close()
        
        return jsonify({
            'success': True,
            'data': {
                'statistics': dict(stats),
                'top_users': [dict(user) for user in top_users],
                'recent_actions': [dict(action) for action in recent_actions]
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


# ============================================================
# USER ROUTES - Personal Finance Management (Student's Data)
# ============================================================

@app.route('/api/user/dashboard', methods=['GET'])
@login_required
def user_dashboard():
    """
    Get user's personal dashboard with account summary and recent transactions.
    Users can only see their own data.
    """
    try:
        user_id = get_current_user_id()
        
        db = get_db()
        
        # Get account summary
        accounts = db.execute('''
            SELECT account_id, account_name, account_type, balance, currency, is_active
            FROM Accounts
            WHERE user_id = ? AND is_active = 1
        ''', (user_id,)).fetchall()
        
        total_balance = sum(acc['balance'] for acc in accounts)
        
        # Get monthly income and expenses
        current_month = datetime.now().strftime('%Y-%m')
        monthly_stats = db.execute('''
            SELECT 
                COALESCE(SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE 0 END), 0) as monthly_income,
                COALESCE(SUM(CASE WHEN transaction_type = 'expense' THEN amount ELSE 0 END), 0) as monthly_expenses
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            WHERE a.user_id = ? AND strftime('%Y-%m', t.transaction_date) = ?
        ''', (user_id, current_month)).fetchone()
        
        # Recent transactions
        recent_transactions = db.execute('''
            SELECT 
                t.transaction_id, t.amount, t.transaction_type, t.transaction_date, t.description,
                c.category_name, c.icon, a.account_name
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            JOIN Categories c ON t.category_id = c.category_id
            WHERE a.user_id = ?
            ORDER BY t.transaction_date DESC, t.created_at DESC
            LIMIT 10
        ''', (user_id,)).fetchall()
        
        # Active budgets
        budgets = db.execute('''
            SELECT 
                b.budget_id, b.amount, b.period_type, b.start_date, b.end_date,
                c.category_name,
                COALESCE(SUM(t.amount), 0) as spent
            FROM Budgets b
            JOIN Categories c ON b.category_id = c.category_id
            JOIN Accounts a ON b.account_id = a.account_id
            LEFT JOIN Transactions t ON t.category_id = b.category_id 
                AND t.account_id = b.account_id
                AND t.transaction_date BETWEEN b.start_date AND b.end_date
            WHERE a.user_id = ? AND b.is_active = 1
            GROUP BY b.budget_id
        ''', (user_id,)).fetchall()
        
        db.close()
        
        return jsonify({
            'success': True,
            'data': {
                'accounts': [dict(acc) for acc in accounts],
                'total_balance': total_balance,
                'monthly_income': monthly_stats['monthly_income'],
                'monthly_expenses': monthly_stats['monthly_expenses'],
                'net_savings': monthly_stats['monthly_income'] - monthly_stats['monthly_expenses'],
                'recent_transactions': [dict(txn) for txn in recent_transactions],
                'budgets': [dict(b) for b in budgets]
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/user/transactions', methods=['GET'])
@login_required
def get_user_transactions():
    """Get user's transactions with filtering options"""
    try:
        user_id = get_current_user_id()
        
        # Query parameters for filtering
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        category_id = request.args.get('category_id')
        account_id = request.args.get('account_id')
        transaction_type = request.args.get('transaction_type')
        limit = request.args.get('limit', 50, type=int)
        
        db = get_db()
        
        query = '''
            SELECT 
                t.transaction_id, t.amount, t.transaction_type, t.transaction_date, 
                t.description, t.notes,
                c.category_name, c.icon, c.color,
                a.account_name, a.account_type
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            JOIN Categories c ON t.category_id = c.category_id
            WHERE a.user_id = ?
        '''
        
        params = [user_id]
        
        if start_date:
            query += ' AND t.transaction_date >= ?'
            params.append(start_date)
        
        if end_date:
            query += ' AND t.transaction_date <= ?'
            params.append(end_date)
        
        if category_id:
            query += ' AND t.category_id = ?'
            params.append(int(category_id))
        
        if account_id:
            # Verify account belongs to user
            account_check = db.execute(
                'SELECT account_id FROM Accounts WHERE account_id = ? AND user_id = ?',
                (int(account_id), user_id)
            ).fetchone()
            
            if account_check:
                query += ' AND t.account_id = ?'
                params.append(int(account_id))
        
        if transaction_type:
            query += ' AND t.transaction_type = ?'
            params.append(transaction_type)
        
        query += ' ORDER BY t.transaction_date DESC, t.created_at DESC LIMIT ?'
        params.append(limit)
        
        transactions = db.execute(query, params).fetchall()
        db.close()
        
        return jsonify({
            'success': True,
            'data': [dict(txn) for txn in transactions],
            'count': len(transactions)
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/user/transactions', methods=['POST'])
@login_required
def create_transaction():
    """Create new transaction (user must own the account)"""
    try:
        user_id = get_current_user_id()
        data = request.get_json()
        
        account_id = data.get('account_id')
        category_id = data.get('category_id')
        amount = data.get('amount')
        transaction_type = data.get('transaction_type')
        transaction_date = data.get('transaction_date', datetime.now().strftime('%Y-%m-%d'))
        description = data.get('description', '')
        notes = data.get('notes', '')
        
        # Validate required fields
        if not all([account_id, category_id, amount, transaction_type]):
            return jsonify({
                'success': False,
                'error': {'code': 'MISSING_FIELDS', 'message': 'Account, category, amount, and type are required'}
            }), 400
        
        # Validate transaction type
        if transaction_type not in ['income', 'expense', 'transfer']:
            return jsonify({
                'success': False,
                'error': {'code': 'INVALID_TYPE', 'message': 'Transaction type must be income, expense, or transfer'}
            }), 400
        
        # Validate amount
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError()
        except:
            return jsonify({
                'success': False,
                'error': {'code': 'INVALID_AMOUNT', 'message': 'Amount must be a positive number'}
            }), 400
        
        db = get_db()
        
        # Verify account belongs to user
        account = db.execute(
            'SELECT account_id, account_type, balance FROM Accounts WHERE account_id = ? AND user_id = ?',
            (account_id, user_id)
        ).fetchone()
        
        if not account:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'ACCOUNT_NOT_FOUND', 'message': 'Account not found or access denied'}
            }), 404
        
        # Create transaction
        cursor = db.execute('''
            INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (account_id, category_id, amount, transaction_type, transaction_date, description, notes))
        
        transaction_id = cursor.lastrowid
        
        # Update account balance
        balance_change = amount if transaction_type == 'income' else -amount
        new_balance = account['balance'] + balance_change
        
        db.execute(
            'UPDATE Accounts SET balance = ?, updated_at = CURRENT_TIMESTAMP WHERE account_id = ?',
            (new_balance, account_id)
        )
        
        db.commit()
        db.close()
        
        return jsonify({
            'success': True,
            'data': {
                'transaction_id': transaction_id,
                'new_balance': new_balance
            },
            'message': 'Transaction created successfully'
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/user/transactions/<int:transaction_id>', methods=['DELETE'])
@login_required
def delete_transaction(transaction_id):
    """Delete a transaction (user must own the account)"""
    try:
        user_id = get_current_user_id()
        db = get_db()
        
        # Get transaction and verify ownership through account
        transaction = db.execute('''
            SELECT t.transaction_id, t.account_id, t.amount, t.transaction_type,
                   a.user_id, a.balance
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            WHERE t.transaction_id = ?
        ''', (transaction_id,)).fetchone()
        
        if not transaction:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'TRANSACTION_NOT_FOUND', 'message': 'Transaction not found'}
            }), 404
        
        # Verify ownership
        if transaction['user_id'] != user_id:
            db.close()
            return jsonify({
                'success': False,
                'error': {'code': 'ACCESS_DENIED', 'message': 'You do not have permission to delete this transaction'}
            }), 403
        
        # Reverse the transaction from account balance
        balance_change = -transaction['amount'] if transaction['transaction_type'] == 'income' else transaction['amount']
        new_balance = transaction['balance'] + balance_change
        
        # Update account balance
        db.execute(
            'UPDATE Accounts SET balance = ?, updated_at = CURRENT_TIMESTAMP WHERE account_id = ?',
            (new_balance, transaction['account_id'])
        )
        
        # Delete transaction
        db.execute('DELETE FROM Transactions WHERE transaction_id = ?', (transaction_id,))
        
        db.commit()
        db.close()
        
        return jsonify({
            'success': True,
            'message': 'Transaction deleted successfully',
            'data': {'new_balance': new_balance}
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/user/accounts', methods=['GET'])
@login_required
def get_user_accounts():
    """Get user's accounts"""
    try:
        user_id = get_current_user_id()
        
        db = get_db()
        accounts = db.execute('''
            SELECT 
                a.account_id, a.account_name, a.account_type, a.balance, a.currency,
                a.account_number, a.bank_name, a.description, a.is_active, a.created_at,
                COUNT(DISTINCT t.transaction_id) as transaction_count,
                COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) as total_income,
                COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) as total_expenses
            FROM Accounts a
            LEFT JOIN Transactions t ON a.account_id = t.account_id
            WHERE a.user_id = ?
            GROUP BY a.account_id
            ORDER BY a.created_at DESC
        ''', (user_id,)).fetchall()
        
        db.close()
        
        return jsonify({
            'success': True,
            'data': [dict(acc) for acc in accounts]
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/categories', methods=['GET'])
@login_required
def get_categories():
    """Get all categories (visible to all users)"""
    try:
        db = get_db()
        categories = db.execute('''
            SELECT 
                category_id, category_name, category_type, description, 
                icon, color, is_system_default
            FROM Categories
            ORDER BY category_type, category_name
        ''').fetchall()
        db.close()
        
        return jsonify({
            'success': True,
            'data': [dict(cat) for cat in categories]
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


@app.route('/api/user/budgets', methods=['GET'])
@login_required
def get_user_budgets():
    """Get user's budgets with spending progress"""
    try:
        user_id = get_current_user_id()
        
        db = get_db()
        budgets = db.execute('''
            SELECT 
                b.budget_id, b.amount, b.period_type, b.start_date, b.end_date,
                b.alert_threshold, b.max_limit, b.is_active,
                c.category_name, c.icon, c.color,
                a.account_name,
                COALESCE(SUM(t.amount), 0) as spent,
                ROUND((COALESCE(SUM(t.amount), 0) / b.amount) * 100, 2) as percentage_used
            FROM Budgets b
            JOIN Categories c ON b.category_id = c.category_id
            JOIN Accounts a ON b.account_id = a.account_id
            LEFT JOIN Transactions t ON t.category_id = b.category_id 
                AND t.account_id = b.account_id
                AND t.transaction_type = 'expense'
                AND t.transaction_date BETWEEN b.start_date AND b.end_date
            WHERE a.user_id = ?
            GROUP BY b.budget_id
            ORDER BY b.start_date DESC
        ''', (user_id,)).fetchall()
        
        db.close()
        
        budgets_list = []
        for budget in budgets:
            budget_dict = dict(budget)
            percentage = budget_dict['percentage_used']
            
            # Determine status
            if percentage >= 100:
                status = 'exceeded'
            elif percentage >= budget_dict['alert_threshold']:
                status = 'warning'
            else:
                status = 'ok'
            
            budget_dict['status'] = status
            budgets_list.append(budget_dict)
        
        return jsonify({
            'success': True,
            'data': budgets_list
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {'code': 'SERVER_ERROR', 'message': str(e)}
        }), 500


# ============================================================
# FRONTEND ROUTES
# ============================================================

@app.route('/')
def index():
    """Redirect to login page"""
    return render_template('login.html')

@app.route('/login')
def login_page():
    """Serve login page"""
    return render_template('login.html')

@app.route('/admin-dashboard')
def admin_dashboard_page():
    """Serve admin dashboard"""
    return render_template('admin_dashboard.html')

@app.route('/user-dashboard')
def user_dashboard_page():
    """Serve user dashboard"""
    return render_template('user_dashboard.html')

@app.route('/templates/config.js')
def serve_config_js():
    """Serve config.js file with correct MIME type"""
    return send_from_directory('templates', 'config.js', mimetype='application/javascript')

# ============================================================
# HEALTH CHECK
# ============================================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'message': 'Personal Finance Tracker API with RBAC is running',
        'timestamp': datetime.now().isoformat()
    }), 200


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': {'code': 'NOT_FOUND', 'message': 'Resource not found'}
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': {'code': 'INTERNAL_ERROR', 'message': 'Internal server error'}
    }), 500


# ============================================================
# MAIN
# ============================================================

if __name__ == '__main__':
    # Initialize database
    init_database()
    
    # Display configuration
    config.display_config()
    
    print("=" * 60)
    print("🏦 PERSONAL FINANCE TRACKER WITH RBAC")
    print("=" * 60)
    print(f"\n📡 Server: {config.get_server_url()}")
    print(f"📊 API Base: {config.get_api_base_url()}")
    print("\n🔐 Demo Credentials:")
    print("   Admin (Teacher):")
    print("     Username: admin")
    print("     Password: Admin123!")
    print("\n   User (Student):")
    print("     Username: john_doe")
    print("     Password: Student123!")
    print("\n" + "=" * 60 + "\n")
    
    # Run Flask app
    app.run(debug=config.DEBUG, host=config.HOST, port=config.PORT)
