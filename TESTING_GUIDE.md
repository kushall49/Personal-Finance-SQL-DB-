# 🧪 TESTING GUIDE - Personal Finance Tracker with RBAC

**Complete guide to test all features of your application**

---

## 🚀 Quick Start

1. **Start the Application**
   ```powershell
   .\.venv\Scripts\python.exe app_rbac.py
   ```

2. **Open Browser**
   - Navigate to: http://localhost:5000
   - You'll see the login page automatically

---

## 🔐 Test Accounts

### 👨‍🏫 Admin Account (Teacher)
- **Username:** `admin`
- **Password:** `Admin123!`
- **Access:** Full system control, user management, system statistics

### 👨‍🎓 User Account (Student)
- **Username:** `john_doe`
- **Password:** `Student123!`
- **Access:** Personal finance management only

### ⚡ Quick Login
**Click on the colored credential boxes** on the login page to auto-fill the form!

---

## ✅ Test Checklist

### 1️⃣ Login Page Tests

- [ ] **Auto-fill Demo Credentials**
  - Click on the "Admin (Teacher)" box
  - Credentials should auto-fill
  - Click "Login" button
  - Should redirect to admin dashboard

- [ ] **Manual Login**
  - Enter username: `john_doe`
  - Enter password: `Student123!`
  - Click "Login"
  - Should redirect to user dashboard

- [ ] **Invalid Login**
  - Enter wrong credentials
  - Should show error message
  - Should NOT redirect

- [ ] **Register New User**
  - Click "Register" tab
  - Fill in all fields
  - Password must meet requirements (8+ chars, uppercase, lowercase, digit, special)
  - Watch password strength indicator
  - Submit form
  - Should auto-login and redirect to user dashboard

---

### 2️⃣ Admin Dashboard Tests (Teacher Panel)

**Login as:** `admin` / `Admin123!`

#### 📊 Statistics Cards
- [ ] View "Total Users (Students)" count
- [ ] View "Active Students" count
- [ ] View "Total Transactions" count
- [ ] View "System Balance" (all users combined)
- [ ] View "Active Budgets" count
- [ ] **All stats should refresh automatically**

#### 👥 User Management (CRUD Operations)

**➕ ADD New User**
- [ ] Click "Add New User" button
- [ ] Fill in user details:
  - Username (required)
  - Email (required)
  - Password (required, must meet strength requirements)
  - Full Name (optional)
  - Role: Admin or User
- [ ] Click "Save User"
- [ ] Success message should appear
- [ ] User should appear in table
- [ ] Statistics should update

**✏️ EDIT Existing User**
- [ ] Click "Edit" button on any user row
- [ ] Form should pre-fill with user data
- [ ] Modify any field
- [ ] Password field is optional (leave blank to keep current)
- [ ] Click "Save User"
- [ ] Success message should appear
- [ ] Changes should reflect in table

**🗑️ DELETE User**
- [ ] Click "Delete" button on any user
- [ ] Confirmation dialog should appear
- [ ] Click "OK" to confirm
- [ ] Success message should appear
- [ ] User should disappear from table
- [ ] Statistics should update

**📝 Additional Checks**
- [ ] Hover over table rows (should highlight)
- [ ] Role badges should show (admin=red, user=teal)
- [ ] User IDs should be displayed
- [ ] Created dates should be formatted
- [ ] Cannot delete yourself (should show error)

#### 🚪 Logout
- [ ] Click "Logout" button in header
- [ ] Confirmation dialog should appear
- [ ] Should redirect to login page
- [ ] Token should be cleared
- [ ] Going back should not allow access (requires re-login)

---

### 3️⃣ User Dashboard Tests (Student Panel)

**Login as:** `john_doe` / `Student123!`

#### 📊 Personal Statistics
- [ ] View "Total Balance" across all accounts
- [ ] View "Monthly Income" (green)
- [ ] View "Monthly Expenses" (red)
- [ ] View "Net Savings" (green if positive, red if negative)
- [ ] **All stats should refresh after changes**

#### 💰 Transactions Tab (CRUD Operations)

**➕ ADD New Transaction**
- [ ] Make sure you're on "Transactions" tab (active by default)
- [ ] Click "Add Transaction" button
- [ ] Fill in transaction details:
  - Type: Income or Expense
  - Amount: Positive number
  - Account: Select from dropdown
  - Category: Auto-filters based on type
  - Date: Pick a date
  - Description: Optional notes
- [ ] Click "Save Transaction"
- [ ] Success message should appear
- [ ] Transaction should appear in table
- [ ] Account balance should update
- [ ] Statistics should update

**🗑️ DELETE Transaction**
- [ ] Find any transaction in the table
- [ ] Click "Delete" button
- [ ] Confirmation dialog appears
- [ ] Click "OK"
- [ ] Transaction disappears
- [ ] Account balance reverts
- [ ] Statistics update

**📝 Transaction Table Features**
- [ ] Transactions sorted by date
- [ ] Category names displayed
- [ ] Account names displayed
- [ ] Type badges (income=green, expense=red)
- [ ] Amounts color-coded
- [ ] Hover effects work

#### 🏦 Accounts Tab

**Switch to Accounts Tab**
- [ ] Click "Accounts" tab
- [ ] Should see all your accounts as cards
- [ ] Each card shows:
  - Account name
  - Account type (bank/cash/credit_card)
  - Current balance (color-coded)
- [ ] Hover over cards (should slide right)
- [ ] Balances should match your transactions

#### 📊 Budgets Tab

**Switch to Budgets Tab**
- [ ] Click "Budgets" tab
- [ ] Each budget shows:
  - Category name
  - Spent amount / Budget limit
  - Progress bar with color coding:
    - Green: < 70% used
    - Yellow: 70-89% used
    - Red: 90%+ used
  - Percentage used
- [ ] Progress bars should be proportional
- [ ] Colors should match spending level

#### 🚪 Logout
- [ ] Click "Logout" button
- [ ] Should redirect to login page
- [ ] Cannot access dashboard without login

---

### 4️⃣ Security & Authorization Tests

#### 🔒 Authentication Tests
- [ ] **No Token Access**
  - Clear browser localStorage
  - Try to access: http://localhost:5000/admin-dashboard
  - Should redirect to login page
  
- [ ] **Invalid Token**
  - Manually edit token in localStorage
  - Try to access any protected page
  - Should redirect to login

#### 🚫 Authorization Tests
- [ ] **User Cannot Access Admin**
  - Login as `john_doe`
  - Try to access: http://localhost:5000/admin-dashboard
  - Should show error or redirect
  
- [ ] **Admin Cannot Access User Dashboard**
  - Login as `admin`
  - Try to access: http://localhost:5000/user-dashboard
  - Should show error (if enforced)

#### 🔐 Password Validation
- [ ] **Register with Weak Password**
  - Go to Register tab
  - Try password: `weak`
  - Should show error: "Password must be at least 8 characters"
  
- [ ] **Password Strength Indicator**
  - Type: `weak` → Red bar, "Weak"
  - Type: `Weak1234` → Orange bar, "Medium"
  - Type: `Strong123!@` → Green bar, "Strong"

---

### 5️⃣ UI/UX Tests

#### 🎨 Visual Tests
- [ ] **Gradient Backgrounds**
  - Purple gradient (667eea → 764ba2) should display
  
- [ ] **Animations**
  - Login form slides in on load
  - Cards lift on hover
  - Buttons have hover effects
  - Progress bars animate
  
- [ ] **Responsive Design**
  - Resize browser window
  - Cards should reorganize
  - Tables should be scrollable
  - Mobile-friendly layout

#### 🔔 Alert Messages
- [ ] Success alerts (green background)
- [ ] Error alerts (red background)
- [ ] Info alerts (blue background)
- [ ] Alerts auto-dismiss after 5 seconds
- [ ] Can have multiple alerts stacked

#### ⚡ Loading States
- [ ] Forms disable during submission
- [ ] Loading spinners appear
- [ ] Success messages after completion

---

### 6️⃣ Data Validation Tests

#### ✅ Valid Data
- [ ] **Amount Validation**
  - Positive numbers work
  - Decimals work (e.g., 1234.56)
  - Large numbers work
  
- [ ] **Date Validation**
  - Past dates work
  - Today works
  - Future dates work

#### ❌ Invalid Data
- [ ] **Empty Required Fields**
  - Try to submit empty forms
  - Should show validation errors
  
- [ ] **Invalid Email**
  - Enter: `notanemail`
  - Should show error
  
- [ ] **Negative Amount**
  - Try to enter: `-100`
  - Should reject or show error
  
- [ ] **Zero Amount**
  - Try to enter: `0`
  - Should reject

---

### 7️⃣ Complete User Flow Test

**Scenario: New User Journey**

1. [ ] **Register**
   - Go to login page
   - Click "Register" tab
   - Fill form with new user details
   - Submit and auto-login

2. [ ] **Explore Dashboard**
   - View statistics (should be empty)
   - Check accounts tab
   - Check budgets tab

3. [ ] **Add Income Transaction**
   - Go to Transactions tab
   - Add income: ₹50,000 (Salary)
   - Verify balance increases

4. [ ] **Add Expense Transaction**
   - Add expense: ₹5,000 (Food)
   - Verify balance decreases
   - Check budget progress

5. [ ] **Add Multiple Transactions**
   - Add 5-10 more transactions
   - Mix of income and expenses
   - Different categories
   - Different accounts

6. [ ] **Review Statistics**
   - Total Balance should be correct
   - Monthly Income sum correct
   - Monthly Expenses sum correct
   - Net Savings = Income - Expenses

7. [ ] **Delete Transaction**
   - Delete one transaction
   - Verify balance reverts
   - Verify stats update

8. [ ] **Logout & Login Again**
   - Logout
   - Login with same credentials
   - All data should persist

---

**Scenario: Admin User Management**

1. [ ] **Login as Admin**
   - Use admin credentials

2. [ ] **View All Users**
   - See list of all users in system
   - View their statistics

3. [ ] **Create New Student**
   - Click "Add New User"
   - Create user with role="user"
   - Set password: `NewStudent123!`

4. [ ] **Edit Student**
   - Edit the new student
   - Change email or full name
   - Leave password blank
   - Verify changes saved

5. [ ] **Login as New Student**
   - Logout from admin
   - Login with new student credentials
   - Add some transactions

6. [ ] **Admin Views Changes**
   - Logout from student
   - Login as admin
   - Verify total transactions increased
   - Verify system balance updated

7. [ ] **Delete Student**
   - Delete the test student
   - Verify they disappear from list

---

## 🐛 Known Issues & Limitations

1. **Admin Audit Log**
   - Currently shows placeholder data
   - Will be enhanced in future updates

2. **Session Management**
   - Tokens stored in localStorage (browser storage)
   - Clearing browser data logs you out

3. **Delete Restrictions**
   - Admin cannot delete their own account
   - Users can only delete their own transactions

---

## 🎯 Success Criteria

✅ **Application is working if:**
- [ ] All authentication flows work
- [ ] Admin can manage users (add, edit, delete)
- [ ] Users can manage transactions (add, delete)
- [ ] All statistics update in real-time
- [ ] Authorization prevents unauthorized access
- [ ] No console errors
- [ ] Responsive design works
- [ ] Animations and effects smooth

---

## 📸 Expected Screenshots

### Login Page
- Purple gradient background
- Two tabs: Login / Register
- Clickable demo credentials (highlighted boxes)
- Password strength indicator

### Admin Dashboard
- 5 statistics cards at top
- User management table with Edit/Delete buttons
- "Add New User" button prominent
- Admin badge in header

### User Dashboard
- 4 statistics cards (Balance, Income, Expenses, Savings)
- 3 tabs: Transactions, Accounts, Budgets
- Transaction table with Delete buttons
- "Add Transaction" button
- Account cards in grid
- Budget progress bars

---

## 🎓 Teacher Demonstration Tips

### For Viva Presentation:

1. **Start with Login Page**
   - Show clickable demo credentials feature
   - Explain authentication process

2. **Admin Dashboard First**
   - Demonstrate user management (add, edit, delete)
   - Show system statistics
   - Explain teacher role

3. **User Dashboard Next**
   - Show personal finance management
   - Demonstrate CRUD operations
   - Explain student role

4. **Security Features**
   - Try accessing admin page as user (blocked)
   - Show password validation
   - Explain JWT tokens

5. **Database Behind the Scenes**
   - Show SQLite database file
   - Explain normalized tables
   - Show relationships

---

## 🛠️ Troubleshooting

**Problem: "Cannot connect to server"**
- Solution: Start server with `.\.venv\Scripts\python.exe app_rbac.py`

**Problem: "401 Unauthorized"**
- Solution: Clear localStorage, login again

**Problem: "403 Forbidden"**
- Solution: Logged in with wrong role, use correct account

**Problem: Database locked**
- Solution: Close all other connections, restart server

**Problem: Changes not saving**
- Solution: Check console for errors, verify token is valid

---

## 📝 Notes for Presentation

### Key Features to Highlight:
1. ✅ **Full CRUD operations** on all entities
2. ✅ **Role-based access control** (Teacher-Student model)
3. ✅ **Real-time statistics** updates
4. ✅ **Beautiful, modern UI** with animations
5. ✅ **Security features** (JWT, password validation, authorization)
6. ✅ **Responsive design** works on any screen
7. ✅ **Comprehensive testing** (17 automated tests)
8. ✅ **Normalized database** (3NF compliance)
9. ✅ **RESTful API** design
10. ✅ **Professional code quality**

---

## 🚀 Quick Test Commands

### Start Application
```powershell
.\.venv\Scripts\python.exe app_rbac.py
```

### Run API Tests
```powershell
.\.venv\Scripts\python.exe test_api.py
```

### Check Database
```powershell
sqlite3 finance_tracker_rbac.db ".tables"
sqlite3 finance_tracker_rbac.db "SELECT * FROM Users;"
```

---

**Happy Testing! 🎉**

**Questions?** Check the README_RBAC.md for detailed documentation.
