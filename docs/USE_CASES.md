# Use Case Diagrams & Descriptions
**Personal Finance & Expense Tracker**

---

## 📋 Table of Contents
1. [Use Case Diagram Overview](#use-case-diagram-overview)
2. [Actors](#actors)
3. [Use Cases - Detailed Descriptions](#use-cases-detailed-descriptions)
4. [Use Case Relationships](#use-case-relationships)

---

## 🎭 Use Case Diagram Overview

### Visual Representation

```
                    Personal Finance Tracker System
        ┌─────────────────────────────────────────────────────┐
        │                                                     │
        │   ┌─────────────┐         ┌─────────────┐        │
        │   │   Register  │         │    Login    │        │
        │   └─────────────┘         └─────────────┘        │
        │                                                     │
        │   ┌─────────────────────────────────────┐        │
        │   │       Manage Accounts               │        │
        │   │  ┌──────────────────────────────┐  │        │
        │   │  │  • Add Account                │  │        │
        │   │  │  • Edit Account               │  │        │
        │   │  │  • Delete Account             │  │        │
        │   │  │  • View Account Balance       │  │        │
        │   │  └──────────────────────────────┘  │        │
        │   └─────────────────────────────────────┘        │
        │                                                     │
        │   ┌─────────────────────────────────────┐        │
        │   │      Manage Transactions            │        │
┌──────┐│   │  ┌──────────────────────────────┐  │        │
│      ││   │  │  • Add Expense                │  │        │
│ USER ││───┼──┤  • Add Income                 │◄─┼────┐   │
│      ││   │  │  • Edit Transaction           │  │    │   │
└──────┘│   │  │  • Delete Transaction         │  │    │   │
        │   │  │  • Tag Transaction            │  │    │   │
        │   │  │  • Attach Receipt             │  │    │   │
        │   │  └──────────────────────────────┘  │    │   │
        │   └─────────────────────────────────────┘    │   │
        │                                               │   │
        │   ┌─────────────────────────────────────┐    │   │
        │   │         Manage Budgets              │    │   │
        │   │  ┌──────────────────────────────┐  │    │   │
        │   │  │  • Create Budget              │  │    │   │
        │   │  │  • Update Budget              │  │    │   │
        │   │  │  • View Budget Status         │  │    │   │
        │   │  │  • Receive Budget Alert       │◄─┼────┘   │
        │   │  └──────────────────────────────┘  │  «extends»
        │   └─────────────────────────────────────┘        │
        │                                                     │
        │   ┌─────────────────────────────────────┐        │
        │   │    Manage Recurring Payments        │        │
        │   │  ┌──────────────────────────────┐  │        │
        │   │  │  • Add Recurring Payment      │  │        │
        │   │  │  • Edit Recurring Payment     │  │        │
        │   │  │  • View Upcoming Payments     │  │        │
        │   │  │  • Delete Recurring Payment   │  │        │
        │   │  └──────────────────────────────┘  │        │
        │   └─────────────────────────────────────┘        │
        │                                                     │
        │   ┌─────────────────────────────────────┐        │
        │   │       Generate Reports              │        │
        │   │  ┌──────────────────────────────┐  │        │
        │   │  │  • Monthly Summary            │  │        │
        │   │  │  • Category Breakdown         │  │        │
        │   │  │  • Income vs Expense Chart    │  │        │
        │   │  │  • Budget Performance Report  │  │        │
        │   │  │  • Account Summary            │  │        │
        │   │  └──────────────────────────────┘  │        │
        │   └─────────────────────────────────────┘        │
        │                                                     │
        │   ┌─────────────────────────────────────┐        │
        │   │      Manage Categories              │        │
        │   │  ┌──────────────────────────────┐  │        │
        │   │  │  • Add Category               │  │        │
        │   │  │  • Edit Category              │  │        │
        │   │  │  • View Categories            │  │        │
        │   │  └──────────────────────────────┘  │        │
        │   └─────────────────────────────────────┘        │
        │                                                     │
        └─────────────────────────────────────────────────────┘
                           │
                           │ «include»
                           ▼
                   ┌─────────────┐
                   │   Database  │ (System Actor)
                   │   Trigger   │
                   └─────────────┘
```

---

## 🎭 Actors

### 1. **User (Primary Actor)**
**Description**: Individual using the personal finance tracker

**Responsibilities**:
- Manage their financial data
- Record transactions
- Set budgets
- Generate reports
- Monitor expenses

**Access Level**: Full access to their own data

---

### 2. **Database Trigger (System Actor)**
**Description**: Automated database mechanism

**Responsibilities**:
- Automatically update account balances
- Validate transaction constraints
- Generate budget alerts
- Maintain data integrity

**Interaction**: Works behind the scenes, triggered by user actions

---

## 📝 Use Cases - Detailed Descriptions

---

### **Use Case 1: Register**

**Use Case ID**: UC-01  
**Actor**: User  
**Goal**: Create a new user account

**Preconditions**: 
- User does not have an account
- Email and username are unique

**Postconditions**:
- New user record created in Users table
- User can login with credentials

**Main Flow**:
1. User navigates to registration page
2. System displays registration form
3. User enters username, email, password, full name, phone
4. User submits form
5. System validates input (email format, password strength)
6. System checks username and email uniqueness
7. System hashes password
8. System creates user record
9. System displays success message
10. System redirects to login page

**Alternative Flows**:
- **5a**: Invalid email format
  - System displays error message
  - User corrects and resubmits
  
- **6a**: Username or email already exists
  - System displays "already registered" error
  - User chooses different username/email

**Business Rules**:
- Username must be at least 3 characters
- Email must be valid format
- Password must be hashed before storage

---

### **Use Case 2: Login**

**Use Case ID**: UC-02  
**Actor**: User  
**Goal**: Authenticate and access the system

**Preconditions**: 
- User has registered account
- Account is active

**Postconditions**:
- User authenticated
- Session created
- Dashboard displayed

**Main Flow**:
1. User navigates to login page
2. System displays login form
3. User enters username/email and password
4. User clicks login button
5. System verifies credentials
6. System creates session token
7. System redirects to dashboard

**Alternative Flows**:
- **5a**: Invalid credentials
  - System displays "incorrect username/password" error
  - User retries (max 5 attempts)
  
- **5b**: Account deactivated
  - System displays "account inactive" message
  - User contacts support

**Security Rules**:
- Password is hashed and compared
- Max 5 login attempts before temporary lockout
- Session expires after 24 hours

---

### **Use Case 3: Add Expense**

**Use Case ID**: UC-03  
**Actor**: User  
**Goal**: Record an expense transaction

**Preconditions**: 
- User is logged in
- User has at least one account
- Categories exist

**Postconditions**:
- Transaction recorded
- Account balance decreased
- Budget updated (if applicable)
- Budget alert sent (if threshold exceeded)

**Main Flow**:
1. User navigates to "Add Transaction" page
2. System displays transaction form
3. User selects "Expense" type
4. User selects account (e.g., "SBI Bank Account")
5. User selects category (e.g., "Food & Dining")
6. User enters amount (e.g., ₹500)
7. User enters date
8. User enters description (e.g., "Grocery shopping")
9. User adds tags (optional) (e.g., "essential,planned")
10. User submits form
11. System validates input
12. System checks account balance
13. System inserts transaction into database
14. **System trigger automatically updates account balance**
15. System checks budget and sends alert if needed
16. System displays success message with updated balance

**Alternative Flows**:
- **12a**: Insufficient balance (for non-credit accounts)
  - System displays "insufficient funds" error
  - Transaction rejected
  
- **11a**: Invalid amount (zero or negative)
  - System displays validation error
  - User corrects amount

**Includes**: 
- Validate Transaction Input
- Update Account Balance (trigger)
- Check Budget Alert (extends)

---

### **Use Case 4: Add Income**

**Use Case ID**: UC-04  
**Actor**: User  
**Goal**: Record an income transaction

**Preconditions**: 
- User is logged in
- User has at least one account

**Postconditions**:
- Transaction recorded
- Account balance increased

**Main Flow**:
1. User navigates to "Add Transaction" page
2. System displays transaction form
3. User selects "Income" type
4. User selects account
5. User selects income category (e.g., "Salary")
6. User enters amount (e.g., ₹85,000)
7. User enters date
8. User enters description (e.g., "November Salary")
9. User submits form
10. System validates input
11. System inserts transaction
12. **System trigger increases account balance**
13. System displays success message

**Alternative Flows**:
- **10a**: Amount is zero or negative
  - System displays error
  - User corrects

**Business Rules**:
- Income always increases account balance
- No balance check required (unlike expenses)

---

### **Use Case 5: Create Budget**

**Use Case ID**: UC-05  
**Actor**: User  
**Goal**: Set spending limit for a category

**Preconditions**: 
- User is logged in
- Categories exist

**Postconditions**:
- Budget record created
- User can monitor spending against budget

**Main Flow**:
1. User navigates to "Budgets" page
2. User clicks "Create Budget"
3. System displays budget form
4. User selects category (e.g., "Food & Dining")
5. User enters budget amount (e.g., ₹8,000)
6. User selects period type (e.g., "Monthly")
7. User selects start and end dates
8. User sets alert threshold (e.g., 85%)
9. User submits form
10. System validates dates (end > start)
11. System creates budget record
12. System displays success message

**Alternative Flows**:
- **10a**: End date before start date
  - System displays error
  - User corrects dates

**Business Rules**:
- Budget amount must be positive
- Alert threshold between 0-100%
- One active budget per category per period

---

### **Use Case 6: Generate Monthly Report**

**Use Case ID**: UC-06  
**Actor**: User  
**Goal**: View comprehensive monthly financial summary

**Preconditions**: 
- User is logged in
- Transactions exist for selected month

**Postconditions**:
- Report displayed with charts and statistics

**Main Flow**:
1. User navigates to "Reports" page
2. User selects "Monthly Summary"
3. User selects month and year (e.g., November 2025)
4. User clicks "Generate Report"
5. System calls stored procedure `sp_GetMonthlySummary`
6. System calculates:
   - Total income
   - Total expenses
   - Net savings
   - Transaction count
   - Average transaction amount
7. System retrieves category-wise breakdown
8. System generates visualizations (pie chart, bar chart)
9. System displays report on screen
10. User can export to PDF (optional)

**Alternative Flows**:
- **5a**: No transactions in selected month
  - System displays "No data available" message

**Report Includes**:
- Income vs Expense comparison
- Category-wise spending breakdown
- Top 5 expenses
- Budget vs Actual for each category
- Savings percentage

---

### **Use Case 7: Manage Recurring Payments**

**Use Case ID**: UC-07  
**Actor**: User  
**Goal**: Set up automatic tracking of regular bills

**Preconditions**: 
- User is logged in
- User has accounts

**Postconditions**:
- Recurring payment record created
- System can remind user of upcoming payments

**Main Flow**:
1. User navigates to "Recurring Payments"
2. User clicks "Add Recurring Payment"
3. System displays form
4. User enters payment name (e.g., "Netflix Subscription")
5. User selects category (e.g., "Entertainment")
6. User selects account to debit
7. User enters amount (e.g., ₹799)
8. User selects frequency (e.g., "Monthly")
9. User enters start date
10. User enables/disables auto-pay
11. System calculates next payment date
12. System creates recurring payment record
13. System displays upcoming payment in dashboard

**Alternative Flows**:
- **View Upcoming Payments**:
  - User views list of payments due in next 30 days
  - System highlights overdue payments

**Business Rules**:
- Next payment date automatically calculated based on frequency
- System can send reminders before due date
- User can mark payment as "paid" to update next date

---

### **Use Case 8: Add Account**

**Use Case ID**: UC-08  
**Actor**: User  
**Goal**: Add a new financial account

**Preconditions**: 
- User is logged in

**Postconditions**:
- New account created
- Available for transactions

**Main Flow**:
1. User navigates to "Accounts" page
2. User clicks "Add Account"
3. System displays account form
4. User enters account name (e.g., "HDFC Savings Account")
5. User selects account type (e.g., "Bank")
6. User enters initial balance (e.g., ₹50,000)
7. User enters account number (optional)
8. User enters bank name (optional)
9. User submits form
10. System creates account record
11. System displays account in list

**Alternative Flows**:
- **Edit Account**:
  - User updates account details
  - Balance can only be changed via transactions

**Account Types**:
- Bank Account
- Cash
- Credit Card
- Debit Card
- Digital Wallet
- Investment

---

## 🔗 Use Case Relationships

### **Include Relationship**
One use case **always** uses another

**Example**:
- "Add Expense" **includes** "Validate Transaction Input"
- "Add Income" **includes** "Validate Transaction Input"

Both expense and income transactions must validate input.

---

### **Extend Relationship**
One use case **optionally** uses another

**Example**:
- "Add Expense" **extends** "Check Budget Alert"
- Alert is only sent if budget threshold is exceeded
- Not every expense triggers an alert

---

### **Generalization**
Parent-child relationship

**Example**:
- "Manage Transactions" is parent
- "Add Expense" and "Add Income" are children
- Both inherit common behavior (validation, database insert)

---

## 📊 Use Case Priority Matrix

| Use Case | Priority | Frequency | Complexity |
|----------|----------|-----------|------------|
| Register | High | Once per user | Low |
| Login | High | Daily | Low |
| Add Expense | Critical | Daily/Multiple | Medium |
| Add Income | Critical | Monthly | Medium |
| View Reports | High | Weekly | High |
| Create Budget | Medium | Monthly | Medium |
| Add Account | High | Once/Rarely | Low |
| Recurring Payments | Medium | Monthly | Medium |
| Generate Charts | Medium | Weekly | High |

---

## 🎯 Summary for Teacher

**Use Case Diagrams show**:
1. **Who** uses the system (User)
2. **What** they can do (Use Cases)
3. **Relationships** between functions (include, extend)

**Main User Goals**:
1. Track every rupee spent and earned
2. Know how much money is in each account
3. See where money is going (categories)
4. Make sure spending stays within budget
5. Plan for recurring bills
6. Understand financial health with reports

**System automatically**:
- Updates balances
- Checks budgets
- Sends alerts
- Maintains data integrity

---

**This use case documentation demonstrates complete functional requirements for a real-world personal finance system.**
