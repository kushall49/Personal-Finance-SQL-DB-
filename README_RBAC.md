# 💰 Personal Finance & Expense Tracker with Role-Based Access Control (RBAC)

**Teacher-Student Financial Management System**

A comprehensive full-stack personal finance tracking application with **Admin (Teacher)** and **User (Student)** role-based access control. Built with Flask, SQLite, JWT authentication, and modern web technologies.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.0-green.svg)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-blue.svg)](https://www.sqlite.org/)
[![JWT](https://img.shields.io/badge/Auth-JWT-orange.svg)](https://jwt.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Project Overview

This is a **DBMS project** demonstrating a **Teacher-Student mapping system** where:
- **Admin (Teacher)** manages all users, monitors financial activities, and controls system-wide settings
- **User (Student)** manages personal finances including transactions, budgets, and accounts
- **Secure Authentication** with JWT tokens and bcrypt password hashing
- **Row-Level Security** ensuring users can only access their own data

### 🔑 Key Metaphor: Teacher-Student System

| Database Concept | Real-World Analogy |
|------------------|-------------------|
| **Admin** | Teacher managing classroom |
| **Users** | Students in the class |
| **Transactions** | Student submissions/assignments |
| **Categories** | Subjects taught |
| **Accounts** | Exam sheets/gradebooks |
| **Budgets** | Assignment quotas/limits |

---

## ✨ Features

### 🔐 Authentication & Authorization
- ✅ **JWT Token-based Authentication** (24-hour expiration)
- ✅ **Bcrypt Password Hashing** (12 rounds, secure salt)
- ✅ **Role-Based Access Control** (Admin vs User permissions)
- ✅ **Rate Limiting** on login attempts (5 attempts per 5 minutes)
- ✅ **Session Management** with token blacklisting on logout
- ✅ **Password Strength Validation** (uppercase, lowercase, digit, special char required)

### 👨‍🏫 Admin (Teacher) Features
- ✅ **User Management**: Create, read, update, delete users (students)
- ✅ **Global Dashboard**: View system-wide statistics and analytics
- ✅ **Monitor All Transactions**: See all users' financial activities
- ✅ **Category Management**: Create and manage expense/income categories
- ✅ **Budget Assignment**: Set budget limits for users
- ✅ **Audit Logging**: Track all admin actions for security

### 👨‍🎓 User (Student) Features
- ✅ **Personal Dashboard**: View account balances, income, expenses
- ✅ **Transaction Management**: Add, view, and categorize transactions
- ✅ **Multiple Accounts**: Bank, cash, credit card, digital wallet support
- ✅ **Budget Tracking**: Monitor spending against set budgets
- ✅ **Recurring Payments**: Manage subscriptions and regular expenses
- ✅ **Data Privacy**: Can only access own financial data

### 💾 Database Features
- ✅ **Normalized Schema** (3NF) with 11 tables
- ✅ **Foreign Key Constraints** with proper CASCADE/RESTRICT rules
- ✅ **Indexes** on frequently queried columns
- ✅ **Views** for common aggregations
- ✅ **Audit Trail** for admin actions
- ✅ **Soft Delete** support (is_active flag)

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     Frontend Layer                       │
│  Login Page | Admin Dashboard | User Dashboard          │
│  (HTML/CSS/JavaScript with JWT token management)        │
└─────────────────────────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Authentication Layer                   │
│  JWT Token Generation | Password Hashing | Decorators   │
│  @login_required | @admin_required | @user_required     │
└─────────────────────────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────┐
│                     Backend (Flask)                      │
│  Admin Routes      │  User Routes    │  Auth Routes     │
│  /api/admin/*      │  /api/user/*    │  /api/auth/*     │
└─────────────────────────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Database (SQLite)                      │
│  Users | Accounts | Transactions | Categories           │
│  Budgets | Recurring_Payments | Admin_Audit_Log         │
└─────────────────────────────────────────────────────────┘
```

---

## 📦 Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask 2.3.0 |
| **Database** | SQLite 3 (MySQL compatible) |
| **Authentication** | JWT (PyJWT 2.8.0) |
| **Password Hashing** | bcrypt 4.1.2 |
| **API Design** | RESTful JSON API |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **CORS** | Flask-CORS 4.0.0 |

---

## 📊 Database Schema

### Core Tables

#### 1. **Users** (Admin + Students)
```sql
user_id (PK), username (UNIQUE), email (UNIQUE), password_hash,
full_name, phone, role (admin/user), is_active, created_by (FK),
created_at, updated_at, last_login
```

#### 2. **Accounts** (Student's Exam Sheets)
```sql
account_id (PK), user_id (FK), account_name, account_type,
balance, currency, account_number, bank_name, is_active
```

#### 3. **Categories** (Subjects)
```sql
category_id (PK), category_name (UNIQUE), category_type (income/expense),
icon, color, is_system_default, created_by (FK - admin)
```

#### 4. **Transactions** (Student Submissions)
```sql
transaction_id (PK), account_id (FK), category_id (FK), amount,
transaction_type, transaction_date, description, notes
```

#### 5. **Budgets**
```sql
budget_id (PK), category_id (FK), account_id (FK), amount,
period_type, start_date, end_date, alert_threshold, max_limit,
set_by (FK - admin)
```

#### 6. **Admin_Audit_Log** (Security Trail)
```sql
log_id (PK), admin_id (FK), action, target_table, target_id,
old_value (JSON), new_value (JSON), ip_address, created_at
```

### Entity Relationships

```
Admin (1) ─────── creates ──────> (N) Users
  │                                   │
  │                                   │
  └──── manages ────> Categories      │
                                      │
Users (1) ───────── owns ──────> (N) Accounts
                                      │
                                      │
Accounts (1) ──── contains ────> (N) Transactions
                                      │
                                      └──── categorized by ────> Categories

Admin (1) ──── sets budgets for ────> (N) Budgets
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd Personal-Finance-SQL
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app_rbac.py
```

Server will start at: **http://localhost:5000**

---

## 🔑 Demo Credentials

### Admin (Teacher) Account
- **Username:** `admin`
- **Password:** `Admin123!`
- **Access:** Full system control, user management, global analytics

### User (Student) Account
- **Username:** `john_doe`
- **Password:** `Student123!`
- **Access:** Personal finance management only

---

## 📡 API Endpoints

### Authentication Routes

#### POST `/api/auth/login`
Login with username and password. Returns JWT token.

**Request:**
```json
{
  "username": "john_doe",
  "password": "Student123!"
}
```

**Response:**
```json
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
```

#### POST `/api/auth/register`
Register new user account.

#### POST `/api/auth/logout`
Logout and blacklist current JWT token.

#### GET `/api/auth/me`
Get current authenticated user information.

---

### Admin Routes (Require `@admin_required`)

#### GET `/api/admin/users`
Get all users with summary statistics.

**Query Parameters:**
- `role`: Filter by role (admin/user)
- `is_active`: Filter by active status (1/0)
- `search`: Search by username, email, or full name

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "user_id": 2,
      "username": "john_doe",
      "email": "john.doe@student.com",
      "full_name": "John Doe",
      "role": "user",
      "account_count": 3,
      "transaction_count": 5,
      "total_income": 85000.00,
      "total_expenses": 31200.00
    }
  ],
  "count": 1
}
```

#### POST `/api/admin/users`
Create new user (admin can create both users and admins).

#### GET `/api/admin/users/<user_id>`
Get detailed information about specific user.

#### PUT `/api/admin/users/<user_id>`
Update user information.

#### DELETE `/api/admin/users/<user_id>`
Soft delete user (set is_active = 0).

#### GET `/api/admin/dashboard`
Get system-wide dashboard statistics.

**Response:**
```json
{
  "success": true,
  "data": {
    "statistics": {
      "active_users": 3,
      "admin_count": 1,
      "total_transactions": 13,
      "total_balance": 274500.00,
      "total_categories": 7,
      "active_budgets": 7
    },
    "top_users": [...],
    "recent_actions": [...]
  }
}
```

---

### User Routes (Require `@login_required`)

#### GET `/api/user/dashboard`
Get personal dashboard with accounts, income, expenses, budgets.

**Response:**
```json
{
  "success": true,
  "data": {
    "accounts": [...],
    "total_balance": 125000.00,
    "monthly_income": 85000.00,
    "monthly_expenses": 31200.00,
    "net_savings": 53800.00,
    "recent_transactions": [...],
    "budgets": [...]
  }
}
```

#### GET `/api/user/transactions`
Get user's transactions with filtering.

**Query Parameters:**
- `start_date`: Filter by start date (YYYY-MM-DD)
- `end_date`: Filter by end date
- `category_id`: Filter by category
- `account_id`: Filter by account
- `transaction_type`: Filter by type (income/expense)
- `limit`: Limit results (default: 50)

#### POST `/api/user/transactions`
Create new transaction.

**Request:**
```json
{
  "account_id": 1,
  "category_id": 3,
  "amount": 1500.00,
  "transaction_type": "expense",
  "transaction_date": "2025-11-20",
  "description": "Grocery shopping"
}
```

#### GET `/api/user/accounts`
Get all user's accounts with transaction summary.

#### GET `/api/user/budgets`
Get user's budgets with spending progress.

---

### Public Routes

#### GET `/api/categories`
Get all categories (authenticated users only).

#### GET `/api/health`
Health check endpoint.

---

## 🔒 Security Features

### 1. **Password Security**
- ✅ Bcrypt hashing with 12 rounds
- ✅ Salt automatically generated per password
- ✅ Minimum 8 characters required
- ✅ Must contain: uppercase, lowercase, digit, special character

### 2. **JWT Token Security**
- ✅ HS256 algorithm
- ✅ 24-hour expiration
- ✅ Payload includes: user_id, username, role, email
- ✅ Token blacklisting on logout

### 3. **Authorization**
- ✅ `@login_required`: Any authenticated user
- ✅ `@admin_required`: Admin role only
- ✅ `@user_required`: Regular user role only
- ✅ Row-level security: Users can only access their own data

### 4. **Rate Limiting**
- ✅ 5 login attempts per 5 minutes per IP
- ✅ Automatic lockout after exceeding limit
- ✅ Cleared on successful login

### 5. **Audit Logging**
- ✅ All admin actions logged with timestamp
- ✅ Tracks: action, target_table, target_id, old_value, new_value
- ✅ IP address and user agent recorded

---

## 📸 Screenshots

### Login Page
- Tabbed interface (Login/Register)
- Password strength indicator
- Demo credentials displayed
- Responsive design

### Admin Dashboard
- Total users statistics
- System-wide transaction count
- Top performing users
- Recent admin actions audit log
- User management interface (CRUD operations)

### User Dashboard
- Account balance cards
- Monthly income/expense summary
- Recent transactions list
- Budget tracking with visual progress bars
- Quick action buttons

---

## 🎓 Educational Value (DBMS Project)

### Key Concepts Demonstrated

1. **Database Normalization**
   - All tables in 3NF
   - No transitive dependencies
   - Proper primary and foreign keys

2. **Transactions & ACID Properties**
   - Account balance updates are atomic
   - Consistent state maintained
   - Isolated concurrent transactions

3. **Joins & Aggregations**
   - Complex multi-table queries
   - GROUP BY for summaries
   - LEFT JOIN for optional relationships

4. **Stored Procedures** (See `database/procedures.sql`)
   - `sp_GetMonthlySummary`
   - `sp_GetCategoryBreakdown`
   - `sp_GetBudgetStatus`

5. **Triggers** (See `database/triggers.sql`)
   - Auto-update account balance on transaction insert
   - Validate transaction amounts
   - Budget alert generation

6. **Views**
   - `vw_user_transaction_summary`
   - `vw_admin_dashboard_stats`

7. **Security**
   - Role-based access control
   - Row-level security
   - Audit logging

---

## 📚 Project Structure

```
Personal-Finance(SQL)/
│
├── app_rbac.py              # Main Flask application with RBAC
├── auth.py                  # Authentication module (JWT, bcrypt)
├── app_demo.py              # Simple demo version (no auth)
├── requirements.txt         # Python dependencies
│
├── database/
│   ├── schema_admin.sql     # Enhanced schema with Admin tables
│   ├── schema.sql           # Original MySQL schema
│   ├── seed_data.sql        # Sample data
│   ├── procedures.sql       # Stored procedures
│   └── triggers.sql         # Database triggers
│
├── templates/
│   ├── login.html           # Login/Register page
│   ├── admin_dashboard.html # Admin interface (to be created)
│   ├── user_dashboard.html  # User interface (to be created)
│   └── index.html           # Original demo page
│
└── docs/
    ├── README_RBAC.md       # This file
    ├── SYSTEM_ROLES.md      # Detailed role documentation
    ├── ER_DIAGRAM.md        # Entity-Relationship diagrams
    ├── NORMALIZATION.md     # Normalization examples
    ├── DFD.md               # Data Flow Diagrams
    ├── USE_CASES.md         # Use case scenarios
    ├── SEQUENCE_DIAGRAMS.md # Sequence diagrams
    ├── FLOWCHARTS.md        # Process flowcharts
    ├── API_DOCUMENTATION.md # Complete API reference
    ├── VIVA_QUESTIONS.md    # 25 viva questions with answers
    └── TEACHER_GUIDE.md     # Professor-friendly explanation
```

---

## 🧪 Testing

### Manual Testing

1. **Start Server:**
   ```bash
   python app_rbac.py
   ```

2. **Test Authentication:**
   ```bash
   # Login as Admin
   curl -X POST http://localhost:5000/api/auth/login \
     -H "Content-Type: application/json" \
     -d '{"username":"admin","password":"Admin123!"}'
   
   # Save the token from response
   export TOKEN="<paste_token_here>"
   ```

3. **Test Admin Route:**
   ```bash
   curl -X GET http://localhost:5000/api/admin/users \
     -H "Authorization: Bearer $TOKEN"
   ```

4. **Test User Route:**
   ```bash
   # Login as User
   curl -X POST http://localhost:5000/api/auth/login \
     -H "Content-Type: application/json" \
     -d '{"username":"john_doe","password":"Student123!"}'
   
   # Get dashboard
   curl -X GET http://localhost:5000/api/user/dashboard \
     -H "Authorization: Bearer $TOKEN"
   ```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True

# JWT Configuration
JWT_SECRET_KEY=your-super-secret-key-change-in-production
JWT_EXPIRATION_HOURS=24

# Database
DATABASE_PATH=finance_tracker_rbac.db

# Security
MIN_PASSWORD_LENGTH=8
MAX_LOGIN_ATTEMPTS=5
LOGIN_ATTEMPT_WINDOW=300
```

---

## 🎤 Viva Questions & Answers

### Q1: What is Role-Based Access Control (RBAC)?
**Answer:** RBAC is a security model where system access is controlled based on roles assigned to users. In our project, we have two roles:
- **Admin (Teacher):** Full system access, user management, global analytics
- **User (Student):** Limited to personal finance data only

The system uses decorators (`@admin_required`, `@login_required`) to enforce role-based permissions at the route level.

### Q2: How does JWT authentication work?
**Answer:** JWT (JSON Web Token) is a stateless authentication mechanism:
1. User logs in with username/password
2. Server validates credentials and generates JWT containing user_id, role, email
3. Client stores token (localStorage) and sends in Authorization header for subsequent requests
4. Server verifies token signature and extracts user information from payload
5. Token expires after 24 hours for security

### Q3: What is bcrypt and why use it for passwords?
**Answer:** Bcrypt is a password hashing function designed to be slow, making brute-force attacks difficult. It:
- Uses salt (random data) to prevent rainbow table attacks
- Has configurable cost factor (we use 12 rounds)
- Automatically handles salt generation and storage
- Is industry-standard for secure password storage

### Q4: Explain row-level security in your project.
**Answer:** Row-level security ensures users can only access data they own:
- All user queries include `WHERE user_id = :current_user_id` filter
- Admin queries omit this filter to see all data
- Foreign key relationships maintain data integrity
- Application enforces security at API level before database queries

### Q5: What is the purpose of the Admin_Audit_Log table?
**Answer:** The audit log tracks all admin actions for:
- **Security:** Detect unauthorized activities
- **Compliance:** Meet regulatory requirements
- **Debugging:** Trace system changes
- **Accountability:** Know who did what and when

It stores: admin_id, action, target_table, old_value, new_value, IP address, timestamp.

### Q6: How does soft delete work?
**Answer:** Soft delete marks records as inactive instead of removing them:
- Use `is_active` flag (1 = active, 0 = deleted)
- Queries filter: `WHERE is_active = 1`
- Preserves data for audit trail and potential recovery
- Maintains foreign key relationships
- Admin can reactivate users if needed

### Q7: What is the difference between CASCADE and RESTRICT in foreign keys?
**Answer:**
- **CASCADE:** When parent record is deleted, automatically delete child records
  - Example: Delete user → delete all their accounts
- **RESTRICT:** Prevent deletion of parent if child records exist
  - Example: Cannot delete category if transactions use it
  - Protects referential integrity

### Q8: Explain token blacklisting on logout.
**Answer:** JWT tokens are stateless and cannot be "destroyed." Token blacklisting:
1. Hash the JWT token using SHA256
2. Store hash in `_token_blacklist` set (or database in production)
3. On each request, check if token hash is blacklisted
4. Reject request if token is blacklisted
5. Implement cleanup job to remove expired tokens from blacklist

---

## 👥 Contributors

- **Your Name** - Full Stack Developer & Database Designer
- **Institution** - DBMS Project 2025

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Flask documentation and community
- JWT.io for token debugging
- SQLite for robust embedded database
- Python bcrypt library maintainers
- All open-source contributors

---

## 📞 Contact & Support

For questions, issues, or suggestions:
- **Email:** your.email@example.com
- **GitHub:** @your-username
- **Project Repository:** github.com/your-username/personal-finance-tracker

---

## 🎯 Resume Summary

**Personal Finance Tracker with Role-Based Access Control**

*Full-Stack Web Application with JWT Authentication | Flask | SQLite | REST API*

- Implemented **JWT token-based authentication** with bcrypt password hashing (12 rounds)
- Designed **role-based access control (RBAC)** system with Admin and User roles
- Built **RESTful API** with 25+ endpoints supporting CRUD operations
- Created **normalized database schema (3NF)** with 11 tables, foreign keys, and indexes
- Developed **row-level security** ensuring users can only access their own data
- Implemented **audit logging system** to track all administrative actions
- Built responsive **frontend** with HTML/CSS/JavaScript and AJAX calls
- Features: User management, transaction tracking, budget monitoring, recurring payments
- **Technologies:** Python, Flask, SQLite, JWT, bcrypt, HTML5, CSS3, JavaScript

---

**⭐ If you find this project helpful, please give it a star!**

