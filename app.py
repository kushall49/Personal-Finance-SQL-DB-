"""
Personal Finance & Expense Tracker - Flask Application
Main application file with REST API endpoints
"""

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error
from datetime import datetime, date
import os
from decimal import Decimal

app = Flask(__name__)
CORS(app)

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'finance_tracker')
}

# Helper function to get database connection
def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

# Helper function to convert Decimal to float for JSON serialization
def decimal_to_float(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    if isinstance(obj, (date, datetime)):
        return obj.isoformat()
    raise TypeError

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Health check
@app.route('/api/health', methods=['GET'])
def health_check():
    conn = get_db_connection()
    if conn:
        conn.close()
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'timestamp': datetime.now().isoformat()
        })
    return jsonify({
        'status': 'unhealthy',
        'database': 'disconnected',
        'timestamp': datetime.now().isoformat()
    }), 503

# Get all accounts for a user
@app.route('/api/accounts', methods=['GET'])
def get_accounts():
    user_id = request.args.get('user_id', 1)  # Default to user 1 for demo
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT account_id, account_name, account_type, balance, 
                   currency, account_number, bank_name, is_active, created_at
            FROM Accounts
            WHERE user_id = %s AND is_active = TRUE
            ORDER BY created_at DESC
        """, (user_id,))
        
        accounts = cursor.fetchall()
        
        # Calculate total balance
        total_balance = sum(float(acc['balance']) for acc in accounts)
        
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
        }, default=decimal_to_float)
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Get all transactions
@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    user_id = request.args.get('user_id', 1)
    limit = int(request.args.get('limit', 20))
    page = int(request.args.get('page', 1))
    offset = (page - 1) * limit
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Get transactions with account and category details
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
            WHERE a.user_id = %s
            ORDER BY t.transaction_date DESC, t.created_at DESC
            LIMIT %s OFFSET %s
        """, (user_id, limit, offset))
        
        transactions = cursor.fetchall()
        
        # Get total count
        cursor.execute("""
            SELECT COUNT(*) as total
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            WHERE a.user_id = %s
        """, (user_id,))
        
        total_records = cursor.fetchone()['total']
        total_pages = (total_records + limit - 1) // limit
        
        return jsonify({
            'success': True,
            'data': {
                'transactions': transactions,
                'pagination': {
                    'current_page': page,
                    'total_pages': total_pages,
                    'total_records': total_records,
                    'records_per_page': limit
                }
            }
        }, default=decimal_to_float)
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Add new transaction
@app.route('/api/transactions', methods=['POST'])
def add_transaction():
    data = request.json
    
    required_fields = ['account_id', 'category_id', 'amount', 'transaction_type', 'transaction_date']
    if not all(field in data for field in required_fields):
        return jsonify({
            'success': False,
            'error': 'Missing required fields'
        }), 400
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Insert transaction
        cursor.execute("""
            INSERT INTO Transactions 
            (account_id, category_id, amount, transaction_type, transaction_date, description, notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            data['account_id'],
            data['category_id'],
            data['amount'],
            data['transaction_type'],
            data['transaction_date'],
            data.get('description', ''),
            data.get('notes', '')
        ))
        
        transaction_id = cursor.lastrowid
        
        # Get updated account balance
        cursor.execute("""
            SELECT balance FROM Accounts WHERE account_id = %s
        """, (data['account_id'],))
        
        new_balance = cursor.fetchone()['balance']
        
        conn.commit()
        
        return jsonify({
            'success': True,
            'data': {
                'transaction_id': transaction_id,
                'new_account_balance': float(new_balance)
            },
            'message': 'Transaction added successfully'
        }), 201
        
    except Error as e:
        conn.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Get all categories
@app.route('/api/categories', methods=['GET'])
def get_categories():
    category_type = request.args.get('type')
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        if category_type:
            cursor.execute("""
                SELECT category_id, category_name, category_type, description, icon, color
                FROM Categories
                WHERE category_type = %s
                ORDER BY category_name
            """, (category_type,))
        else:
            cursor.execute("""
                SELECT category_id, category_name, category_type, description, icon, color
                FROM Categories
                ORDER BY category_type, category_name
            """)
        
        categories = cursor.fetchall()
        
        return jsonify({
            'success': True,
            'data': {
                'categories': categories
            }
        })
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Get monthly summary report
@app.route('/api/reports/monthly', methods=['GET'])
def get_monthly_summary():
    user_id = request.args.get('user_id', 1)
    month = int(request.args.get('month', datetime.now().month))
    year = int(request.args.get('year', datetime.now().year))
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Call stored procedure
        cursor.callproc('sp_GetMonthlySummary', [user_id, month, year])
        
        # Fetch results
        results = []
        for result in cursor.stored_results():
            results.extend(result.fetchall())
        
        if not results:
            return jsonify({
                'success': True,
                'data': {
                    'summary': {
                        'month': month,
                        'year': year,
                        'total_income': 0,
                        'total_expenses': 0,
                        'net_savings': 0
                    }
                }
            })
        
        summary = results[0]
        
        # Get category breakdown
        cursor.execute("""
            SELECT 
                c.category_name,
                c.category_type,
                SUM(t.amount) as total_amount,
                COUNT(t.transaction_id) as transaction_count
            FROM Transactions t
            JOIN Categories c ON t.category_id = c.category_id
            JOIN Accounts a ON t.account_id = a.account_id
            WHERE a.user_id = %s
              AND MONTH(t.transaction_date) = %s
              AND YEAR(t.transaction_date) = %s
            GROUP BY c.category_id, c.category_name, c.category_type
            ORDER BY total_amount DESC
        """, (user_id, month, year))
        
        category_breakdown = cursor.fetchall()
        
        return jsonify({
            'success': True,
            'data': {
                'summary': summary,
                'category_breakdown': category_breakdown
            }
        }, default=decimal_to_float)
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Get all budgets
@app.route('/api/budgets', methods=['GET'])
def get_budgets():
    user_id = request.args.get('user_id', 1)
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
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
            WHERE a.user_id = %s
              AND b.start_date <= CURDATE()
              AND b.end_date >= CURDATE()
            GROUP BY b.budget_id
            ORDER BY percentage_used DESC
        """, (user_id,))
        
        budgets = cursor.fetchall()
        
        return jsonify({
            'success': True,
            'data': {
                'budgets': budgets
            }
        }, default=decimal_to_float)
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Get recurring payments
@app.route('/api/recurring', methods=['GET'])
def get_recurring_payments():
    user_id = request.args.get('user_id', 1)
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("""
            SELECT 
                rp.recurring_id,
                rp.payment_name,
                rp.amount,
                rp.frequency,
                rp.next_payment_date,
                rp.auto_pay,
                rp.is_active,
                DATEDIFF(rp.next_payment_date, CURDATE()) as days_until_due,
                c.category_id,
                c.category_name,
                a.account_id,
                a.account_name
            FROM Recurring_Payments rp
            JOIN Categories c ON rp.category_id = c.category_id
            JOIN Accounts a ON rp.account_id = a.account_id
            WHERE a.user_id = %s
              AND rp.is_active = TRUE
            ORDER BY rp.next_payment_date
        """, (user_id,))
        
        recurring_payments = cursor.fetchall()
        
        return jsonify({
            'success': True,
            'data': {
                'recurring_payments': recurring_payments
            }
        }, default=decimal_to_float)
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

# Dashboard summary
@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    user_id = request.args.get('user_id', 1)
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Get total balance
        cursor.execute("""
            SELECT SUM(balance) as total_balance
            FROM Accounts
            WHERE user_id = %s AND is_active = TRUE
        """, (user_id,))
        total_balance = cursor.fetchone()['total_balance'] or 0
        
        # Get current month income
        cursor.execute("""
            SELECT COALESCE(SUM(t.amount), 0) as monthly_income
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            WHERE a.user_id = %s
              AND t.transaction_type = 'income'
              AND MONTH(t.transaction_date) = MONTH(CURDATE())
              AND YEAR(t.transaction_date) = YEAR(CURDATE())
        """, (user_id,))
        monthly_income = cursor.fetchone()['monthly_income']
        
        # Get current month expenses
        cursor.execute("""
            SELECT COALESCE(SUM(t.amount), 0) as monthly_expenses
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            WHERE a.user_id = %s
              AND t.transaction_type = 'expense'
              AND MONTH(t.transaction_date) = MONTH(CURDATE())
              AND YEAR(t.transaction_date) = YEAR(CURDATE())
        """, (user_id,))
        monthly_expenses = cursor.fetchone()['monthly_expenses']
        
        # Get recent transactions
        cursor.execute("""
            SELECT 
                t.transaction_id,
                t.amount,
                t.transaction_type,
                t.transaction_date,
                t.description,
                c.category_name,
                a.account_name
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            JOIN Categories c ON t.category_id = c.category_id
            WHERE a.user_id = %s
            ORDER BY t.transaction_date DESC, t.created_at DESC
            LIMIT 10
        """, (user_id,))
        recent_transactions = cursor.fetchall()
        
        return jsonify({
            'success': True,
            'data': {
                'total_balance': float(total_balance),
                'monthly_income': float(monthly_income),
                'monthly_expenses': float(monthly_expenses),
                'net_savings': float(monthly_income) - float(monthly_expenses),
                'recent_transactions': recent_transactions
            }
        }, default=decimal_to_float)
        
    except Error as e:
        return jsonify({'success': False, 'error': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    print("=" * 60)
    print("🏦 Personal Finance & Expense Tracker")
    print("=" * 60)
    print(f"📡 Server starting on http://localhost:5000")
    print(f"📊 Dashboard: http://localhost:5000")
    print(f"🔧 API Health: http://localhost:5000/api/health")
    print(f"💡 Database: {DB_CONFIG['database']}@{DB_CONFIG['host']}")
    print("=" * 60)
    print("\nPress CTRL+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
