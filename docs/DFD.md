# Data Flow Diagrams (DFD)
**Personal Finance & Expense Tracker**

---

## 📋 Table of Contents
1. [DFD Level 0 (Context Diagram)](#dfd-level-0-context-diagram)
2. [DFD Level 1 (System Overview)](#dfd-level-1-system-overview)
3. [DFD Level 2 (Add Transaction Flow)](#dfd-level-2-add-transaction-detailed)
4. [DFD Symbols Guide](#dfd-symbols-guide)

---

## 🎯 DFD Symbols Guide

### Standard DFD Notation

```
┌─────────┐
│ ENTITY  │  = External Entity (User, System, External Service)
└─────────┘

╔══════════╗
║ PROCESS  ║  = Process (Action/Function)
╚══════════╝

║         ║
║  DATA   ║  = Data Store (Database Table)
║         ║

────────────>  = Data Flow (Arrow shows direction)
```

---

## 📊 DFD Level 0 (Context Diagram)

### Overview
Shows the entire system as a single process with external entities.

### Diagram

```
                    ┌──────────────┐
                    │              │
                    │     USER     │
                    │              │
                    └──────┬───────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
   Login/Register    Transaction Data    Report Request
        │                  │                  │
        │                  │                  │
        ▼                  ▼                  ▼
    ╔═══════════════════════════════════════════╗
    ║                                           ║
    ║    PERSONAL FINANCE MANAGEMENT SYSTEM     ║
    ║                                           ║
    ║     (Complete Financial Tracking)         ║
    ║                                           ║
    ╚═══════════════════════════════════════════╝
        │                  │                  │
        ▼                  ▼                  ▼
   User Profile      Balance Updates    Financial Reports
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
                           ▼
                    ┌──────────────┐
                    │              │
                    │     USER     │
                    │              │
                    └──────────────┘
```

### Explanation

**External Entity**: **User**
- The person using the financial tracking system
- Provides input and receives output

**Central Process**: **Personal Finance Management System**
- Complete system handling all financial operations
- Black box view (internal details hidden at this level)

**Input Data Flows**:
1. **Login/Register** - User authentication credentials
2. **Transaction Data** - Expense/income details
3. **Report Request** - User requests for financial reports

**Output Data Flows**:
1. **User Profile** - User information and settings
2. **Balance Updates** - Updated account balances
3. **Financial Reports** - Monthly summaries, category breakdowns

---

## 📊 DFD Level 1 (System Overview)

### Overview
Breaks down the main system into major processes.

### Diagram

```
            ┌─────────┐
            │  USER   │
            └────┬────┘
                 │
        ┌────────┼────────┬───────────┬───────────┐
        │        │        │           │           │
        ▼        ▼        ▼           ▼           ▼
   Login Info  Transaction  Account   Budget    Report
               Details     Details    Info      Request
        │        │         │          │          │
        │        │         │          │          │
        ▼        ▼         ▼          ▼          ▼
   ╔════════╗ ╔═══════════╗ ╔═══════╗ ╔═══════╗ ╔═════════╗
   ║  1.0   ║ ║    2.0    ║ ║  3.0  ║ ║  4.0  ║ ║   5.0   ║
   ║ USER   ║ ║TRANSACTION║ ║ACCOUNT║ ║BUDGET ║ ║ REPORT  ║
   ║  MGT   ║ ║   MGT     ║ ║  MGT  ║ ║  MGT  ║ ║   GEN   ║
   ╚════════╝ ╚═══════════╝ ╚═══════╝ ╚═══════╝ ╚═════════╝
        │          │            │         │          │
        ▼          ▼            ▼         ▼          ▼
   ║       ║  ║           ║  ║         ║║        ║║         ║
   ║ Users ║  ║Transactions║ ║ Accounts║║Budgets ║║Categories║
   ║       ║  ║           ║  ║         ║║        ║║         ║
   ║  D1   ║  ║    D2     ║  ║   D3    ║║   D4   ║║   D5    ║
        │          │            │         │          │
        │          │            ▼         │          │
        │          └────────> Balance ◄───┘          │
        │                    Update                  │
        │                      │                     │
        │                      ▼                     │
        └─────────────────> Reports ◄────────────────┘
                               │
                               ▼
                         ┌─────────┐
                         │  USER   │
                         └─────────┘
```

### Process Descriptions

#### **Process 1.0: User Management**
**Purpose**: Handle user authentication and profile management

**Inputs**:
- Login credentials (username, password)
- Registration data (email, name, phone)
- Profile update requests

**Outputs**:
- Authentication status
- User profile data
- Session token

**Data Stores Used**:
- **D1: Users** (Read/Write)

**Operations**:
- Register new user
- Authenticate login
- Update profile
- Manage user settings

---

#### **Process 2.0: Transaction Management**
**Purpose**: Record and manage all financial transactions

**Inputs**:
- Transaction details (amount, date, category, description)
- Tags for categorization
- Account selection

**Outputs**:
- Transaction confirmation
- Updated account balance
- Transaction receipt

**Data Stores Used**:
- **D2: Transactions** (Write)
- **D3: Accounts** (Read/Update)
- **D5: Categories** (Read)

**Operations**:
- Add income/expense
- Edit transaction
- Delete transaction
- Tag transactions
- Trigger balance update

---

#### **Process 3.0: Account Management**
**Purpose**: Manage financial accounts

**Inputs**:
- Account details (name, type, bank)
- Initial balance
- Account updates

**Outputs**:
- Account list
- Current balances
- Account summary

**Data Stores Used**:
- **D3: Accounts** (Read/Write)

**Operations**:
- Create new account
- Update account details
- View account balance
- Deactivate account

---

#### **Process 4.0: Budget Management**
**Purpose**: Set and monitor spending budgets

**Inputs**:
- Budget amount
- Category selection
- Time period (monthly/yearly)
- Alert threshold

**Outputs**:
- Budget status
- Spending alerts
- Budget vs actual comparison

**Data Stores Used**:
- **D4: Budgets** (Read/Write)
- **D2: Transactions** (Read)
- **D5: Categories** (Read)

**Operations**:
- Create budget
- Monitor spending
- Send alerts when threshold exceeded
- Calculate remaining budget

---

#### **Process 5.0: Report Generation**
**Purpose**: Generate financial reports and analytics

**Inputs**:
- Report type selection
- Date range
- Filter criteria (category, account, tags)

**Outputs**:
- Monthly summary report
- Category-wise breakdown
- Income vs expense charts
- Budget performance report

**Data Stores Used**:
- **D2: Transactions** (Read)
- **D3: Accounts** (Read)
- **D4: Budgets** (Read)
- **D5: Categories** (Read)

**Operations**:
- Calculate monthly totals
- Generate category breakdown
- Compare budget vs actual
- Produce visualizations

---

## 📊 DFD Level 2 (Add Transaction - Detailed)

### Overview
Detailed breakdown of Process 2.0 (Transaction Management) - specifically the "Add Transaction" flow.

### Diagram

```
         ┌─────────┐
         │  USER   │
         └────┬────┘
              │
              │ Transaction Data
              │ (amount, date,
              │  description)
              │
              ▼
         ╔═════════════╗
         ║    2.1      ║
         ║  VALIDATE   ║
         ║   INPUT     ║
         ╚═════════════╝
              │
              │ Validated Data
              ▼
         ╔═════════════╗
         ║    2.2      ║───────────> ║         ║
         ║   CHECK     ║ Read        ║Categories║
         ║  CATEGORY   ║◄───────────  ║   D5    ║
         ╚═════════════╝
              │
              │ Category ID
              ▼
         ╔═════════════╗
         ║    2.3      ║───────────> ║         ║
         ║   CHECK     ║ Read        ║ Accounts║
         ║  ACCOUNT    ║◄───────────  ║   D3    ║
         ║  BALANCE    ║
         ╚═════════════╝
              │
              │ Balance OK
              ▼
         ╔═════════════╗
         ║    2.4      ║
         ║   INSERT    ║──────────────> ║           ║
         ║ TRANSACTION ║ Write          ║Transactions║
         ╚═════════════╝                ║    D2     ║
              │
              │ Transaction ID
              ▼
         ╔═════════════╗
         ║    2.5      ║
         ║    ADD      ║──────────────> ║         ║
         ║    TAGS     ║ Write          ║   Tags  ║
         ║  (Optional) ║                ║   D6    ║
         ╚═════════════╝
              │
              │ Tags Added
              ▼
         ╔═════════════╗
         ║    2.6      ║
         ║   UPDATE    ║◄──────────────  ║         ║
         ║  ACCOUNT    ║ Update          ║ Accounts║
         ║  BALANCE    ║──────────────>  ║   D3    ║
         ║  (Trigger)  ║
         ╚═════════════╝
              │
              │ Balance Updated
              ▼
         ╔═════════════╗
         ║    2.7      ║
         ║   CHECK     ║◄──────────────  ║         ║
         ║   BUDGET    ║ Read            ║ Budgets ║
         ║   ALERT     ║──────────────>  ║   D4    ║
         ╚═════════════╝
              │
              │ Alert (if threshold exceeded)
              ▼
         ╔═════════════╗
         ║    2.8      ║
         ║   SEND      ║
         ║CONFIRMATION ║
         ╚═════════════╝
              │
              │ Success Message
              │ + Updated Balance
              ▼
         ┌─────────┐
         │  USER   │
         └─────────┘
```

### Detailed Process Steps

#### **Process 2.1: Validate Input**
**Purpose**: Ensure transaction data is valid before processing

**Validation Rules**:
- Amount > 0
- Date <= Current Date
- Description not empty
- Account selected
- Category selected

**Error Handling**:
- Return error message if validation fails
- Prompt user to correct input

---

#### **Process 2.2: Check Category**
**Purpose**: Verify selected category exists

**Steps**:
1. Read category_id from Categories table
2. Verify category_type matches transaction_type
3. Retrieve category details

**Data Flow**:
- **Read**: Categories (D5)
- **Output**: Category ID and type

---

#### **Process 2.3: Check Account Balance**
**Purpose**: Prevent negative balance (except credit cards)

**Steps**:
1. Read current balance from Accounts table
2. Calculate projected balance after transaction
3. Check if projected balance < 0 (for non-credit accounts)
4. Reject transaction if insufficient balance

**Data Flow**:
- **Read**: Accounts (D3)
- **Decision**: Proceed or Reject

**Business Logic**:
```
IF transaction_type = 'expense' THEN
    projected_balance = current_balance - amount
    IF projected_balance < 0 AND account_type != 'credit_card' THEN
        REJECT transaction
    END IF
END IF
```

---

#### **Process 2.4: Insert Transaction**
**Purpose**: Record transaction in database

**Steps**:
1. Generate new transaction_id
2. Insert record into Transactions table
3. Record timestamp

**Data Flow**:
- **Write**: Transactions (D2)
- **Output**: Transaction ID

**SQL Operation**:
```sql
INSERT INTO Transactions (account_id, category_id, amount, 
    transaction_type, transaction_date, description)
VALUES (?, ?, ?, ?, ?, ?);
```

---

#### **Process 2.5: Add Tags (Optional)**
**Purpose**: Associate tags with transaction

**Steps**:
1. Parse comma-separated tag list
2. For each tag:
   - Check if tag exists in Tags table
   - If not, create new tag
   - Link transaction to tag in Transaction_Tags

**Data Flow**:
- **Read/Write**: Tags (D6)
- **Write**: Transaction_Tags

**Example**:
- Input: "essential,planned,urgent"
- Creates 3 entries in Transaction_Tags

---

#### **Process 2.6: Update Account Balance (Trigger)**
**Purpose**: Automatically update account balance

**Trigger Logic**:
```
IF transaction_type = 'income' THEN
    new_balance = current_balance + amount
ELSE IF transaction_type = 'expense' THEN
    new_balance = current_balance - amount
END IF

UPDATE Accounts SET balance = new_balance WHERE account_id = ?
```

**Data Flow**:
- **Update**: Accounts (D3)

**Note**: This happens automatically via database trigger

---

#### **Process 2.7: Check Budget Alert**
**Purpose**: Notify user if budget threshold exceeded

**Steps**:
1. Find active budgets for this category
2. Calculate total spending in budget period
3. Calculate percentage of budget used
4. If >= alert_threshold, create alert

**Data Flow**:
- **Read**: Budgets (D4)
- **Read**: Transactions (D2)
- **Write**: Budget_Alerts (if threshold exceeded)

**Alert Logic**:
```
percentage_used = (total_spent / budget_amount) * 100

IF percentage_used >= alert_threshold THEN
    CREATE alert message
    SEND notification to user
END IF
```

---

#### **Process 2.8: Send Confirmation**
**Purpose**: Inform user of successful transaction

**Output Includes**:
- Transaction ID
- Updated account balance
- Transaction details
- Budget alert (if applicable)

**Data Flow**:
- **Output**: Confirmation message to User

---

## 🔄 Data Flow Summary

### Add Transaction Complete Flow

**Input** → **Validation** → **Category Check** → **Balance Check** → **Insert Transaction** → **Add Tags** → **Update Balance** → **Check Budget** → **Confirmation**

### Key Data Stores Accessed

1. **D2: Transactions** - Main transaction record
2. **D3: Accounts** - Balance updates
3. **D4: Budgets** - Budget monitoring
4. **D5: Categories** - Category validation
5. **D6: Tags** - Tag management

---

## 📝 DFD Explanation (Teacher-Friendly)

### What is a Data Flow Diagram?

A DFD shows:
1. **Where data comes from** (External Entities)
2. **What happens to data** (Processes)
3. **Where data is stored** (Data Stores)
4. **How data moves** (Data Flows)

### Three Levels Explained

**Level 0**: Bird's eye view - User interacts with entire system as one black box

**Level 1**: System broken into 5 major functions:
- User Management (login/signup)
- Transaction Management (add/edit expenses)
- Account Management (bank accounts, cash, cards)
- Budget Management (set spending limits)
- Report Generation (monthly summaries)

**Level 2**: Detailed view of "Add Transaction":
- 8 steps from user input to confirmation
- Shows database interactions
- Includes validation and error checking
- Demonstrates triggers and automatic updates

---

## 🎯 Key Insights

1. **Data validation happens before database writes**
2. **Balance updates are automatic (trigger-based)**
3. **Budget alerts are checked after every expense**
4. **Tags provide flexibility without affecting core transaction data**
5. **All operations are traceable through data flows**

---

**This DFD structure demonstrates professional system design suitable for real-world financial applications.**
