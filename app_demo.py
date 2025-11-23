"""
Personal Finance & Expense Tracker - SQLite Demo Version
Runs without MySQL - Uses SQLite for easy testing
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
from datetime import datetime, date
import os
from decimal import Decimal

app = Flask(__name__)
CORS(app)

DB_FILE = 'finance_tracker.db'

# Initialize database
def init_database():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT,
            phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Accounts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Accounts (
            account_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            account_name TEXT NOT NULL,
            account_type TEXT CHECK(account_type IN ('bank', 'cash', 'credit_card', 'debit_card', 'digital_wallet', 'investment')),
            balance REAL DEFAULT 0.00,
            currency TEXT DEFAULT 'INR',
            account_number TEXT,
            bank_name TEXT,
            description TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
        )
    ''')
    
    # Create Categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT UNIQUE NOT NULL,
            category_type TEXT CHECK(category_type IN ('income', 'expense')),
            description TEXT,
            icon TEXT,
            color TEXT
        )
    ''')
    
    # Create Transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            transaction_type TEXT CHECK(transaction_type IN ('income', 'expense', 'transfer')),
            transaction_date DATE NOT NULL,
            description TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE,
            FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE RESTRICT
        )
    ''')
    
    # Create Budgets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Budgets (
            budget_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            account_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            period_type TEXT CHECK(period_type IN ('daily', 'weekly', 'monthly', 'yearly')),
            start_date DATE NOT NULL,
            end_date DATE NOT NULL,
            alert_threshold REAL DEFAULT 85.0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE CASCADE,
            FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE
        )
    ''')
    
    # Insert demo data
    cursor.execute("SELECT COUNT(*) FROM Users")
    if cursor.fetchone()[0] == 0:
        # Insert demo user
        cursor.execute("""
            INSERT INTO Users (username, email, password_hash, full_name, phone)
            VALUES ('john_doe', 'john.doe@email.com', 'hashed_password', 'John Doe', '9876543210')
        """)
        
        # Insert demo accounts
        cursor.execute("""
            INSERT INTO Accounts (user_id, account_name, account_type, balance, bank_name, account_number)
            VALUES (1, 'Primary Savings', 'bank', 125000.00, 'HDFC Bank', '****7890')
        """)
        cursor.execute("""
            INSERT INTO Accounts (user_id, account_name, account_type, balance, bank_name)
            VALUES (1, 'Cash Wallet', 'cash', 5000.00, NULL)
        """)
        cursor.execute("""
            INSERT INTO Accounts (user_id, account_name, account_type, balance, bank_name, account_number)
            VALUES (1, 'ICICI Credit Card', 'credit_card', -5000.00, 'ICICI Bank', '****1234')
        """)
        
        # Insert demo categories
        categories = [
            ('Food & Dining', 'expense', 'Groceries, restaurants, food delivery', '🍔', '#FF6384'),
            ('Transport', 'expense', 'Fuel, public transport, ride sharing', '🚗', '#36A2EB'),
            ('Housing', 'expense', 'Rent, mortgage, property tax', '🏠', '#FFCE56'),
            ('Utilities', 'expense', 'Electricity, water, gas, internet', '💡', '#4BC0C0'),
            ('Entertainment', 'expense', 'Movies, subscriptions, hobbies', '🎬', '#9966FF'),
            ('Healthcare', 'expense', 'Medical bills, insurance, pharmacy', '🏥', '#FF9F40'),
            ('Salary', 'income', 'Monthly salary income', '💰', '#28A745'),
        ]
        cursor.executemany("""
            INSERT INTO Categories (category_name, category_type, description, icon, color)
            VALUES (?, ?, ?, ?, ?)
        """, categories)
        
        # Insert demo transactions
        transactions = [
            (1, 7, 85000.00, 'income', '2025-11-01', 'Monthly Salary - November 2025'),
            (1, 3, 25000.00, 'expense', '2025-11-01', 'Monthly Rent'),
            (1, 1, 1500.00, 'expense', '2025-11-15', 'Dinner at restaurant'),
            (1, 1, 2500.00, 'expense', '2025-11-10', 'Grocery shopping - BigBasket'),
            (1, 2, 1200.00, 'expense', '2025-11-12', 'Petrol'),
            (1, 4, 1800.00, 'expense', '2025-11-05', 'Electricity bill'),
            (1, 5, 799.00, 'expense', '2025-11-10', 'Netflix subscription'),
            (1, 6, 1200.00, 'expense', '2025-11-08', 'Doctor consultation'),
        ]
        cursor.executemany("""
            INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
            VALUES (?, ?, ?, ?, ?, ?)
        """, transactions)
        
        # Insert demo budgets
        cursor.execute("""
            INSERT INTO Budgets (category_id, account_id, amount, period_type, start_date, end_date, alert_threshold)
            VALUES (1, 1, 8000.00, 'monthly', '2025-11-01', '2025-11-30', 85.0)
        """)
        cursor.execute("""
            INSERT INTO Budgets (category_id, account_id, amount, period_type, start_date, end_date, alert_threshold)
            VALUES (2, 1, 3000.00, 'monthly', '2025-11-01', '2025-11-30', 85.0)
        """)
    
    conn.commit()
    conn.close()
    print("✓ Database initialized with demo data")

# Get database connection
def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Health check
@app.route('/api/health', methods=['GET'])
def health_check():
    try:
        conn = get_db()
        conn.close()
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'timestamp': datetime.now().isoformat()
        })
    except:
        return jsonify({
            'status': 'unhealthy',
            'database': 'disconnected',
            'timestamp': datetime.now().isoformat()
        }), 503

# Get all accounts
@app.route('/api/accounts', methods=['GET'])
def get_accounts():
    user_id = request.args.get('user_id', 1)
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT account_id, account_name, account_type, balance, 
               currency, account_number, bank_name, is_active, created_at
        FROM Accounts
        WHERE user_id = ? AND is_active = 1
        ORDER BY created_at DESC
    """, (user_id,))
    
    accounts = [dict(row) for row in cursor.fetchall()]
    total_balance = sum(acc['balance'] for acc in accounts)
    
    conn.close()
    
    return jsonify({
        'success': True,
        'data': {
            'accounts': accounts,
            'summary': {
                'total_accounts': len(accounts),
                'total_balance': total_balance,
                'active_accounts': len(accounts)
            }
        }
    })

# Get all transactions
@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    user_id = request.args.get('user_id', 1)
    limit = int(request.args.get('limit', 20))
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            t.transaction_id,
            t.amount,
            t.transaction_type,
            t.transaction_date,
            t.description,
            t.created_at,
            a.account_id,
            a.account_name,
            c.category_id,
            c.category_name,
            c.category_type
        FROM Transactions t
        JOIN Accounts a ON t.account_id = a.account_id
        JOIN Categories c ON t.category_id = c.category_id
        WHERE a.user_id = ?
        ORDER BY t.transaction_date DESC, t.created_at DESC
        LIMIT ?
    """, (user_id, limit))
    
    transactions = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify({
        'success': True,
        'data': {
            'transactions': transactions,
            'pagination': {
                'current_page': 1,
                'total_pages': 1,
                'total_records': len(transactions),
                'records_per_page': limit
            }
        }
    })

# Get all categories
@app.route('/api/categories', methods=['GET'])
def get_categories():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT category_id, category_name, category_type, description, icon, color
        FROM Categories
        ORDER BY category_type, category_name
    """)
    
    categories = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify({
        'success': True,
        'data': {
            'categories': categories
        }
    })

# Get budgets
@app.route('/api/budgets', methods=['GET'])
def get_budgets():
    user_id = request.args.get('user_id', 1)
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            b.budget_id,
            b.amount as budget_amount,
            b.period_type,
            b.start_date,
            b.end_date,
            b.alert_threshold,
            c.category_id,
            c.category_name,
            COALESCE(SUM(t.amount), 0) as spent,
            b.amount - COALESCE(SUM(t.amount), 0) as remaining,
            ROUND((COALESCE(SUM(t.amount), 0) / b.amount) * 100, 2) as percentage_used,
            CASE
                WHEN COALESCE(SUM(t.amount), 0) > b.amount THEN 'EXCEEDED'
                WHEN (COALESCE(SUM(t.amount), 0) / b.amount) * 100 >= b.alert_threshold THEN 'WARNING'
                ELSE 'ON_TRACK'
            END as status
        FROM Budgets b
        JOIN Categories c ON b.category_id = c.category_id
        JOIN Accounts a ON b.account_id = a.account_id
        LEFT JOIN Transactions t ON t.category_id = b.category_id 
            AND t.account_id = b.account_id
            AND t.transaction_date BETWEEN b.start_date AND b.end_date
            AND t.transaction_type = 'expense'
        WHERE a.user_id = ?
        GROUP BY b.budget_id
        ORDER BY percentage_used DESC
    """, (user_id,))
    
    budgets = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify({
        'success': True,
        'data': {
            'budgets': budgets
        }
    })

# Dashboard summary
@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    user_id = request.args.get('user_id', 1)
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Total balance
    cursor.execute("""
        SELECT COALESCE(SUM(balance), 0) as total_balance
        FROM Accounts
        WHERE user_id = ? AND is_active = 1
    """, (user_id,))
    total_balance = cursor.fetchone()['total_balance']
    
    # Monthly income
    cursor.execute("""
        SELECT COALESCE(SUM(t.amount), 0) as monthly_income
        FROM Transactions t
        JOIN Accounts a ON t.account_id = a.account_id
        WHERE a.user_id = ?
          AND t.transaction_type = 'income'
          AND strftime('%m', t.transaction_date) = strftime('%m', 'now')
          AND strftime('%Y', t.transaction_date) = strftime('%Y', 'now')
    """, (user_id,))
    monthly_income = cursor.fetchone()['monthly_income']
    
    # Monthly expenses
    cursor.execute("""
        SELECT COALESCE(SUM(t.amount), 0) as monthly_expenses
        FROM Transactions t
        JOIN Accounts a ON t.account_id = a.account_id
        WHERE a.user_id = ?
          AND t.transaction_type = 'expense'
          AND strftime('%m', t.transaction_date) = strftime('%m', 'now')
          AND strftime('%Y', t.transaction_date) = strftime('%Y', 'now')
    """, (user_id,))
    monthly_expenses = cursor.fetchone()['monthly_expenses']
    
    conn.close()
    
    return jsonify({
        'success': True,
        'data': {
            'total_balance': total_balance,
            'monthly_income': monthly_income,
            'monthly_expenses': monthly_expenses,
            'net_savings': monthly_income - monthly_expenses
        }
    })

# Recurring payments (dummy data)
@app.route('/api/recurring', methods=['GET'])
def get_recurring():
    return jsonify({
        'success': True,
        'data': {
            'recurring_payments': [
                {
                    'payment_name': 'Netflix Subscription',
                    'amount': 799.00,
                    'frequency': 'monthly',
                    'next_payment_date': '2025-12-10',
                    'days_until_due': 18,
                    'auto_pay': True
                }
            ]
        }
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🏦 Personal Finance & Expense Tracker (SQLite Demo)")
    print("=" * 60)
    print("📦 Initializing database...")
    init_database()
    print(f"📡 Server starting on http://localhost:5000")
    print(f"📊 Dashboard: http://localhost:5000")
    print(f"🔧 API Health: http://localhost:5000/api/health")
    print("=" * 60)
    print("\n✨ Demo User: john_doe (ID: 1)")
    print("📝 Sample data includes:")
    print("   - 3 Accounts (Savings, Cash, Credit Card)")
    print("   - 7 Categories (Food, Transport, Housing, etc.)")
    print("   - 8 Sample Transactions")
    print("   - 2 Budgets")
    print("\nPress CTRL+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
