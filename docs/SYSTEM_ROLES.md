# System Roles & Permissions Documentation
**Teacher-Student Mapping for Personal Finance & Expense Tracker**

---

## 🎓 Role Architecture Overview

This system implements a **Teacher-Student relationship** using a hierarchical role-based access control (RBAC) model:

```
┌─────────────────────────────────────────────────────────┐
│                    ADMIN (TEACHER)                      │
│  • Manages all users (students)                         │
│  • Views all transactions globally                      │
│  • Creates/edits/deletes categories (subjects)          │
│  • Generates system-wide reports                        │
│  • Sets budget limits for users                         │
└───────────────────┬─────────────────────────────────────┘
                    │
                    │ Manages
                    │
         ┌──────────┴──────────┐
         │                     │
    ┌────▼─────┐         ┌────▼─────┐
    │ USER 1   │         │ USER 2   │
    │(Student) │         │(Student) │
    └──────────┘         └──────────┘
```

---

## 👨‍🏫 ADMIN Role (Teacher)

### **Real-World Analogy:**
Think of Admin as a **Class Teacher** who:
- Maintains student records
- Assigns subjects (categories)
- Reviews student performance (transactions)
- Sets evaluation criteria (budgets)

### **Permissions:**

| Action | Permission | Description |
|--------|-----------|-------------|
| **User Management** | ✅ Full Access | Create, view, update, delete any user account |
| **Category Management** | ✅ Full Access | Create subjects (Food, Transport, Education, etc.) |
| **Transaction Oversight** | ✅ View All | See all user transactions (like checking student submissions) |
| **Budget Assignment** | ✅ Full Access | Set spending limits for users |
| **Reports** | ✅ Global Reports | Generate class-wide analytics |
| **Account Management** | ✅ View All | Monitor all user accounts (exam sheets) |
| **System Settings** | ✅ Full Access | Configure application settings |
| **Recurring Payments** | ✅ View All | Monitor all subscriptions |

### **Admin Capabilities:**

```sql
-- Admin can view ALL users (like class roster)
SELECT * FROM Users WHERE role = 'user';

-- Admin can see TOTAL expenses across ALL students
SELECT u.full_name, SUM(t.amount) AS total_expenses
FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
JOIN Users u ON a.user_id = u.user_id
WHERE t.transaction_type = 'expense'
GROUP BY u.user_id;

-- Admin can assign budget to a user
INSERT INTO Budgets (user_id, category_id, amount, period_type)
VALUES (5, 1, 10000, 'monthly');

-- Admin can deactivate a user account
UPDATE Users SET is_active = 0 WHERE user_id = 5;
```

### **Admin Dashboard Features:**

1. **User Management Panel**
   - List all users (students)
   - Add new user (enroll student)
   - Edit user details
   - Deactivate/activate accounts
   - Reset user passwords

2. **Global Analytics**
   - Total users registered
   - Total transactions processed
   - Top spending users
   - Category-wise breakdown (subject-wise performance)
   - Monthly trends across all users

3. **Category (Subject) Management**
   - Create new expense categories
   - Edit category details
   - Set category colors/icons
   - Archive unused categories

4. **Budget Control**
   - Set default budgets for new users
   - Override individual user budgets
   - Monitor budget violations

---

## 👨‍🎓 USER Role (Student)

### **Real-World Analogy:**
Think of User as a **Student** who:
- Maintains personal finance records (submits assignments)
- Tracks expenses across accounts (exam sheets)
- Follows category guidelines (subject syllabus)
- Stays within budget limits (performance targets)

### **Permissions:**

| Action | Permission | Description |
|--------|-----------|-------------|
| **Own Profile** | ✅ View/Edit | Manage personal information only |
| **Own Accounts** | ✅ Full Access | Create, view, update, delete own accounts |
| **Own Transactions** | ✅ Full Access | Manage own income/expense transactions |
| **Own Budgets** | ✅ View/Create | Set personal budgets (cannot exceed admin limits) |
| **Own Recurring** | ✅ Full Access | Manage personal subscriptions |
| **Categories** | 🔒 View Only | Cannot create/edit (set by admin/teacher) |
| **Other Users** | 🚫 No Access | Cannot view other users' data |
| **System Settings** | 🚫 No Access | Cannot modify system configuration |

### **User Capabilities:**

```sql
-- User can only view THEIR OWN accounts
SELECT * FROM Accounts WHERE user_id = :current_user_id;

-- User can only see THEIR OWN transactions
SELECT * FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = :current_user_id;

-- User CANNOT see other users
SELECT * FROM Users WHERE user_id != :current_user_id; -- FORBIDDEN

-- User can create budget within admin limits
INSERT INTO Budgets (category_id, account_id, amount)
VALUES (1, :user_account_id, 8000);
```

### **User Dashboard Features:**

1. **Personal Finance Overview**
   - Total balance (own accounts only)
   - Monthly income/expenses
   - Net savings
   - Recent transactions

2. **Account Management (Exam Sheets)**
   - Add savings/credit/cash accounts
   - Update account balances
   - View account history
   - Track multiple accounts

3. **Transaction Management (Submissions)**
   - Add income/expense transactions
   - Categorize by subject (category)
   - Add tags and notes
   - Edit/delete own transactions

4. **Budget Tracking**
   - View budget vs actual spending
   - Get alerts when exceeding limits
   - Monthly budget summary

---

## 🔗 Teacher-Student Relationship Flow

### **1. Admin Creates User (Teacher Enrolls Student)**

```
┌────────────┐      Creates      ┌────────────┐
│   ADMIN    │─────────────────▶ │    USER    │
│ (Teacher)  │                   │ (Student)  │
└────────────┘                   └────────────┘
     │                                 │
     │ Sets initial budget             │ Receives account
     │ Assigns categories              │ Can start tracking
     │ Monitors activity               │ Limited to own data
```

**Process:**
1. Admin logs into system
2. Goes to "Manage Users" page
3. Clicks "Add New User"
4. Fills form: name, email, initial budget
5. System creates user with default settings
6. User receives credentials

### **2. User Adds Transaction (Student Submits Work)**

```
┌────────────┐      Submits      ┌──────────────┐      Visible to    ┌────────────┐
│    USER    │─────────────────▶ │ TRANSACTION  │───────────────────▶│   ADMIN    │
│ (Student)  │   Transaction     │  (Submission)│    (For Review)    │ (Teacher)  │
└────────────┘                   └──────────────┘                    └────────────┘
     │                                  │
     │ Categories from admin            │ Auto-validates
     │ Budget limits enforced           │ Updates balances
```

**Process:**
1. User logs in
2. Adds expense: "Lunch - ₹500 - Food & Dining"
3. System checks budget (set by admin)
4. Transaction saved to user's account
5. Admin can view in global reports

### **3. Admin Monitors Performance (Teacher Reviews Students)**

```
┌────────────┐    Views Reports   ┌──────────────┐
│   ADMIN    │◀──────────────────│  ALL USERS'  │
│ (Teacher)  │    Analytics       │ TRANSACTIONS │
└────────────┘                    └──────────────┘
     │
     │ Identifies issues
     │ Adjusts budgets
     │ Provides guidance
     ▼
┌──────────────────┐
│  User Dashboard  │
│  (Student View)  │
└──────────────────┘
```

---

## 🛡️ Security & Access Control

### **Row-Level Security (RLS)**

Users can only access their own data:

```sql
-- User query is automatically filtered
SELECT * FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = :session_user_id;  -- Enforced by middleware

-- Admin query has no filter
SELECT * FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
JOIN Users u ON a.user_id = u.user_id;  -- Sees everything
```

### **Middleware Authorization**

```python
# Decorator to enforce role-based access
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin:
            return jsonify({'error': 'Admin access required'}), 403
        return f(*args, **kwargs)
    return decorated_function

# Usage
@app.route('/api/admin/users', methods=['GET'])
@admin_required  # Only admins can access
def get_all_users():
    # Return all users
    pass

# User-specific route
@app.route('/api/transactions', methods=['GET'])
@login_required  # Must be logged in
def get_transactions():
    # Return only current_user's transactions
    transactions = Transaction.query.filter(
        Transaction.account.has(user_id=current_user.id)
    ).all()
    return jsonify(transactions)
```

---

## 📋 Permission Matrix

| Feature | Admin (Teacher) | User (Student) |
|---------|----------------|----------------|
| **View all users** | ✅ Yes | 🚫 No |
| **Create/delete users** | ✅ Yes | 🚫 No |
| **View own profile** | ✅ Yes | ✅ Yes |
| **Edit own profile** | ✅ Yes | ✅ Yes |
| **View all transactions** | ✅ Yes | 🚫 No (only own) |
| **Add transaction** | ✅ Yes | ✅ Yes (own accounts) |
| **Create categories** | ✅ Yes | 🚫 No |
| **View categories** | ✅ Yes | ✅ Yes |
| **Set any budget** | ✅ Yes | 🚫 No |
| **Set own budget** | ✅ Yes | ✅ Yes (within limits) |
| **View global reports** | ✅ Yes | 🚫 No |
| **View own reports** | ✅ Yes | ✅ Yes |
| **Manage accounts** | ✅ All accounts | ✅ Own accounts only |
| **Reset passwords** | ✅ Any user | ✅ Own password only |

---

## 🎯 Use Case: Admin Manages User

### **Scenario:** Admin creates a new user and monitors their expenses

**Step-by-Step Flow:**

1. **Admin Login**
   ```
   POST /api/auth/login
   {
     "email": "admin@school.com",
     "password": "admin123",
     "role": "admin"
   }
   Response: { "token": "jwt_token", "role": "admin" }
   ```

2. **Admin Creates User**
   ```
   POST /api/admin/users
   Headers: { Authorization: Bearer admin_jwt_token }
   {
     "username": "john_student",
     "email": "john@student.com",
     "full_name": "John Doe",
     "initial_budget": 10000,
     "password": "temp_password"
   }
   Response: { "user_id": 5, "message": "User created" }
   ```

3. **Admin Assigns Budget**
   ```
   POST /api/admin/budgets
   {
     "user_id": 5,
     "category_id": 1,
     "amount": 5000,
     "period_type": "monthly"
   }
   ```

4. **User Logs In**
   ```
   POST /api/auth/login
   {
     "email": "john@student.com",
     "password": "temp_password"
   }
   Response: { "token": "user_jwt_token", "role": "user" }
   ```

5. **User Adds Transaction**
   ```
   POST /api/transactions
   Headers: { Authorization: Bearer user_jwt_token }
   {
     "account_id": 1,
     "category_id": 1,
     "amount": 500,
     "transaction_type": "expense",
     "description": "Lunch"
   }
   Response: { "transaction_id": 10, "new_balance": 4500 }
   ```

6. **Admin Views User Activity**
   ```
   GET /api/admin/users/5/transactions
   Headers: { Authorization: Bearer admin_jwt_token }
   
   Response: {
     "user": "John Doe",
     "transactions": [
       {
         "id": 10,
         "amount": 500,
         "category": "Food & Dining",
         "date": "2025-11-22"
       }
     ],
     "budget_usage": "10% of monthly budget"
   }
   ```

---

## 💡 Key Differences: Admin vs User

| Aspect | Admin | User |
|--------|-------|------|
| **Data Scope** | Sees ALL users' data | Sees ONLY own data |
| **User Management** | Can create/edit/delete users | Cannot access other users |
| **Category Control** | Creates/manages categories | Views categories (read-only) |
| **Budget Authority** | Sets limits for anyone | Creates budgets within limits |
| **Reports** | System-wide analytics | Personal reports only |
| **Access Level** | Superuser privileges | Restricted to own resources |

---

## 🔐 Authentication Flow

```
┌──────────────┐
│   Login Page │
└──────┬───────┘
       │
       ▼
┌──────────────────┐      JWT Token       ┌─────────────────┐
│  Verify Role     │───────────────────▶  │  Set Permissions│
│ (Admin or User)  │                      │   in Session    │
└──────────────────┘                      └────────┬────────┘
                                                   │
                ┌──────────────────────────────────┴────────────┐
                │                                                │
         ┌──────▼───────┐                              ┌────────▼────────┐
         │   Admin      │                              │   User          │
         │   Dashboard  │                              │   Dashboard     │
         │              │                              │                 │
         │ • All users  │                              │ • Own profile   │
         │ • All data   │                              │ • Own accounts  │
         │ • Settings   │                              │ • Own txns      │
         └──────────────┘                              └─────────────────┘
```

---

## 📊 Data Visibility Example

**Admin sees:**
```
Users Table:
| user_id | username  | email              | role  |
|---------|-----------|-------------------|-------|
| 1       | admin     | admin@school.com  | admin |
| 2       | john      | john@student.com  | user  |
| 3       | jane      | jane@student.com  | user  |
```

**User (john) sees:**
```
My Profile:
| user_id | username  | email              |
|---------|-----------|-------------------|
| 2       | john      | john@student.com  |

(Cannot see other users)
```

---

## 🎓 Teacher-Student Analogy Summary

| Database Concept | Teacher Analogy | Student Analogy |
|-----------------|-----------------|-----------------|
| **Admin** | Class Teacher | - |
| **User** | - | Student |
| **Accounts** | Exam Answer Sheets | Student's Answer Sheets |
| **Categories** | Subjects (Math, Science) | Subjects to Study |
| **Transactions** | Marks/Submissions | Student's Submissions |
| **Budgets** | Performance Targets | Study Goals |
| **Reports** | Class Report Card | Personal Report Card |

---

**This role-based system ensures:**
1. ✅ **Data Privacy:** Users only see their own data
2. ✅ **Centralized Control:** Admin manages all users
3. ✅ **Scalability:** Can add unlimited users
4. ✅ **Security:** Role-based access prevents unauthorized actions
5. ✅ **Auditability:** Admin can track all user activities

---

**Next Steps:**
- Implement JWT-based authentication
- Create middleware for role checking
- Build admin dashboard UI
- Add user management CRUD operations
