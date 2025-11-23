# Sequence Diagrams
**Personal Finance & Expense Tracker**

---

## 📋 Table of Contents
1. [Sequence Diagram: Add Expense Transaction](#sequence-diagram-1-add-expense-transaction)
2. [Sequence Diagram: Generate Monthly Report](#sequence-diagram-2-generate-monthly-report)
3. [Sequence Diagram: Budget Alert Flow](#sequence-diagram-3-budget-alert-flow)
4. [Notation Guide](#notation-guide)

---

## 📖 Notation Guide

**Sequence Diagram Elements:**
```
User      → Actor (person using system)
System    → Application layer
Database  → Data storage
Trigger   → Automated process

──────>   → Synchronous call
- - - ->  → Return/Response
━━━━━>    → Asynchronous call
```

---

## 🔄 Sequence Diagram 1: Add Expense Transaction

### Overview
Shows the complete flow when a user adds an expense, including automatic balance updates and budget checking.

### Diagram

```
User         Frontend      Backend       Database      Trigger       Budget
│                │             │             │             │          System
│                │             │             │             │            │
│ 1. Click       │             │             │             │            │
│ "Add Expense"  │             │             │             │            │
├───────────────>│             │             │             │            │
│                │             │             │             │            │
│                │ 2. Display  │             │             │            │
│                │    Form     │             │             │            │
│<───────────────┤             │             │             │            │
│                │             │             │             │            │
│ 3. Fill form & │             │             │             │            │
│    Submit      │             │             │             │            │
├───────────────>│             │             │             │            │
│                │             │             │             │            │
│                │ 4. POST     │             │             │            │
│                │ /transaction│             │             │            │
│                ├────────────>│             │             │            │
│                │             │             │             │            │
│                │             │ 5. Validate │             │            │
│                │             │    Input    │             │            │
│                │             │             │             │            │
│                │             │ 6. Check    │             │            │
│                │             │   Account   │             │            │
│                │             ├────────────>│             │            │
│                │             │             │             │            │
│                │             │ 7. Return   │             │            │
│                │             │   Balance   │             │            │
│                │             │<────────────┤             │            │
│                │             │             │             │            │
│                │             │ 8. Check    │             │            │
│                │             │ Sufficient  │             │            │
│                │             │  Balance?   │             │            │
│                │             │             │             │            │
│                │             │ 9. INSERT   │             │            │
│                │             │ Transaction │             │            │
│                │             ├────────────>│             │            │
│                │             │             │             │            │
│                │             │             │ 10. TRIGGER │            │
│                │             │             │   FIRES     │            │
│                │             │             ├────────────>│            │
│                │             │             │             │            │
│                │             │             │ 11. UPDATE  │            │
│                │             │             │   Balance   │            │
│                │             │             │<────────────┤            │
│                │             │             │             │            │
│                │             │ 12. Trans   │             │            │
│                │             │    ID       │             │            │
│                │             │<────────────┤             │            │
│                │             │             │             │            │
│                │             │ 13. Check   │             │            │
│                │             │   Budget    │             │            │
│                │             ├──────────────────────────────────────>│
│                │             │             │             │            │
│                │             │ 14. Budget  │             │            │
│                │             │   Status    │             │            │
│                │             │<──────────────────────────────────────┤
│                │             │             │             │            │
│                │  [IF budget threshold exceeded]        │            │
│                │             │             │             │            │
│                │             │ 15. INSERT  │             │            │
│                │             │    Alert    │             │            │
│                │             ├────────────>│             │            │
│                │             │             │             │            │
│                │             │ 16. Alert   │             │            │
│                │             │     ID      │             │            │
│                │             │<────────────┤             │            │
│                │             │             │             │            │
│                │ 17. Success │             │             │            │
│                │  + Balance  │             │             │            │
│                │  + Alert    │             │             │            │
│                │<────────────┤             │             │            │
│                │             │             │             │            │
│ 18. Display    │             │             │             │            │
│  Confirmation  │             │             │             │            │
│<───────────────┤             │             │             │            │
│                │             │             │             │            │
```

### Step-by-Step Explanation

**Steps 1-3: User Input**
- User navigates to transaction form
- Fills in expense details (amount, category, date, description)
- Clicks "Submit"

**Steps 4-5: API Call & Validation**
- Frontend sends POST request to backend
- Backend validates:
  - Amount > 0
  - Date <= today
  - Category exists
  - Account exists

**Steps 6-8: Balance Verification**
- Backend queries current account balance
- Calculates projected balance: `current_balance - expense_amount`
- For non-credit accounts, rejects if projected < 0

**Step 9: Insert Transaction**
- Backend executes SQL INSERT:
```sql
INSERT INTO Transactions 
(account_id, category_id, amount, transaction_type, transaction_date, description)
VALUES (?, ?, ?, 'expense', ?, ?);
```

**Steps 10-11: Automatic Balance Update (Trigger)**
- Database trigger fires automatically after INSERT
- Trigger logic:
```sql
UPDATE Accounts 
SET balance = balance - NEW.amount
WHERE account_id = NEW.account_id;
```

**Steps 13-16: Budget Check**
- Backend calls stored procedure to check budget
- If spending >= alert_threshold%, creates alert
- Example: Budget ₹8000, spent ₹7000 (87.5%), alert triggered

**Steps 17-18: Response**
- Backend returns:
  - Transaction ID
  - New account balance
  - Alert message (if applicable)
- Frontend displays success message

---

## 📊 Sequence Diagram 2: Generate Monthly Report

### Overview
Shows interaction between user, application, and stored procedures for report generation.

### Diagram

```
User      Frontend    Backend    Database    Stored         Query
│            │           │          │        Procedure      Result
│            │           │          │            │            │
│ 1. Navigate│           │          │            │            │
│  to Reports│           │          │            │            │
├───────────>│           │          │            │            │
│            │           │          │            │            │
│            │ 2. Show   │          │            │            │
│            │   Report  │          │            │            │
│            │   Options │          │            │            │
│<───────────┤           │          │            │            │
│            │           │          │            │            │
│ 3. Select  │           │          │            │            │
│  "Monthly  │           │          │            │            │
│  Summary"  │           │          │            │            │
├───────────>│           │          │            │            │
│            │           │          │            │            │
│            │ 4. Select │          │            │            │
│            │   Month   │          │            │            │
│<───────────┤           │          │            │            │
│            │           │          │            │            │
│ 5. Choose  │           │          │            │            │
│ Nov 2025   │           │          │            │            │
├───────────>│           │          │            │            │
│            │           │          │            │            │
│            │ 6. GET    │          │            │            │
│            │ /reports/ │          │            │            │
│            │ monthly?  │          │            │            │
│            │ month=11  │          │            │            │
│            ├──────────>│          │            │            │
│            │           │          │            │            │
│            │           │ 7. CALL  │            │            │
│            │           │   sp_Get │            │            │
│            │           │  Monthly │            │            │
│            │           │  Summary │            │            │
│            │           ├─────────────────────>│            │
│            │           │          │            │            │
│            │           │          │ 8. Execute│            │
│            │           │          │   Complex │            │
│            │           │          │   Queries │            │
│            │           │          │            ├──────────>│
│            │           │          │            │            │
│            │           │          │            │ 9. SUM    │
│            │           │          │            │  Income   │
│            │           │          │            │            │
│            │           │          │            │ 10. SUM   │
│            │           │          │            │  Expenses │
│            │           │          │            │            │
│            │           │          │            │ 11. GROUP │
│            │           │          │            │  BY       │
│            │           │          │            │ Category  │
│            │           │          │            │            │
│            │           │          │            │ 12. Result│
│            │           │          │            │    Set    │
│            │           │          │            │<──────────┤
│            │           │          │            │            │
│            │           │ 13. Report│           │            │
│            │           │    Data   │           │            │
│            │           │<─────────────────────┤            │
│            │           │          │            │            │
│            │           │ 14. Format│           │            │
│            │           │    JSON   │           │            │
│            │           │           │           │            │
│            │ 15. JSON  │           │            │            │
│            │  Response │           │            │            │
│            │<──────────┤           │            │            │
│            │           │           │            │            │
│            │ 16. Render│           │            │            │
│            │   Charts  │           │            │            │
│            │   & Stats │           │            │            │
│            │           │           │            │            │
│ 17. View   │           │           │            │            │
│   Report   │           │           │            │            │
│<───────────┤           │           │            │            │
│            │           │           │            │            │
```

### Key SQL Executed

**Stored Procedure Call:**
```sql
CALL sp_GetMonthlySummary(1, 11, 2025);
-- Parameters: user_id=1, month=11, year=2025
```

**Inside Stored Procedure:**
```sql
-- Calculate total income
SELECT SUM(amount) 
FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = 1 
  AND t.transaction_type = 'income'
  AND MONTH(t.transaction_date) = 11 
  AND YEAR(t.transaction_date) = 2025;

-- Calculate total expenses
SELECT SUM(amount)
FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = 1
  AND t.transaction_type = 'expense'
  AND MONTH(t.transaction_date) = 11
  AND YEAR(t.transaction_date) = 2025;

-- Category breakdown
SELECT c.category_name, SUM(t.amount) as total
FROM Transactions t
JOIN Categories c ON t.category_id = c.category_id
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = 1
  AND MONTH(t.transaction_date) = 11
GROUP BY c.category_name
ORDER BY total DESC;
```

**Report Data Returned:**
```json
{
  "month": 11,
  "year": 2025,
  "totalIncome": 85000.00,
  "totalExpenses": 42350.00,
  "netSavings": 42650.00,
  "transactionCount": 45,
  "categoryBreakdown": [
    {"category": "Housing", "amount": 25000.00},
    {"category": "Food", "amount": 8500.00},
    {"category": "Transport", "amount": 3200.00}
  ]
}
```

---

## 🚨 Sequence Diagram 3: Budget Alert Flow

### Overview
Shows how budget alerts are automatically generated when spending exceeds threshold.

### Diagram

```
Transaction   Trigger      Budget        Database     User
  Insert        │          Checker          │           │
    │           │             │             │           │
    │           │             │             │           │
    │ 1. INSERT │             │             │           │
    │ Transaction             │             │           │
    ├─────────────────────────────────────>│           │
    │           │             │             │           │
    │           │ 2. AFTER   │             │           │
    │           │   INSERT   │             │           │
    │           │  Trigger   │             │           │
    │           │   Fires    │             │           │
    │           │            │             │           │
    │           ├─>3. Get    │             │           │
    │           │   User_ID  │             │           │
    │           │   from     │             │           │
    │           │  Account   │             │           │
    │           │<──────────────────────────┤          │
    │           │            │              │          │
    │           │ 4. Find    │              │          │
    │           │  Active    │              │          │
    │           │  Budget    │              │          │
    │           │<──────────────────────────┤          │
    │           │            │              │          │
    │           │ 5. Budget  │              │          │
    │           │   Found    │              │          │
    │           │            │              │          │
    │           ├─> 6. Calculate            │          │
    │           │    Total Spent            │          │
    │           │    in Period              │          │
    │           │<──────────────────────────┤          │
    │           │            │              │          │
    │           │ 7. Compute │              │          │
    │           │ Percentage │              │          │
    │           │            │              │          │
    │           │ spent = 7000              │          │
    │           │ budget = 8000             │          │
    │           │ percentage = 87.5%        │          │
    │           │            │              │          │
    │           │ 8. Check   │              │          │
    │           │ threshold  │              │          │
    │           │ (85%)      │              │          │
    │           │            │              │          │
    │        [IF percentage >= threshold]  │          │
    │           │            │              │          │
    │           │ 9. INSERT  │              │          │
    │           │   Alert    │              │          │
    │           ├────────────────────────────>         │
    │           │            │              │          │
    │           │ 10. Alert  │              │          │
    │           │     ID     │              │          │
    │           │<────────────────────────────         │
    │           │            │              │          │
    │           │            │              │          │
    │           │ 11. Notification          │          │
    │           │     Sent                  │          │
    │           ├──────────────────────────────────────>│
    │           │            │              │          │
    │           │            │              │          │
    │           │            │              │          │  12. User
    │           │            │              │          │  sees alert
    │           │            │              │          │  "⚠️ Budget
    │           │            │              │          │  87.5% used"
```

### Alert Logic

**Trigger Code:**
```sql
CREATE TRIGGER trg_CheckBudgetThreshold
AFTER INSERT ON Transactions
FOR EACH ROW
BEGIN
    -- Get user_id
    SELECT user_id INTO v_user_id
    FROM Accounts WHERE account_id = NEW.account_id;
    
    -- Find active budget
    SELECT budget_id, amount, alert_threshold INTO v_budget_id, v_budget_amount, v_alert_threshold
    FROM Budgets
    WHERE user_id = v_user_id
      AND category_id = NEW.category_id
      AND NEW.transaction_date BETWEEN start_date AND end_date
      AND is_active = TRUE;
    
    -- Calculate total spent
    SELECT SUM(amount) INTO v_spent_amount
    FROM Transactions t
    JOIN Accounts a ON t.account_id = a.account_id
    WHERE a.user_id = v_user_id
      AND t.category_id = NEW.category_id
      AND t.transaction_type = 'expense';
    
    -- Calculate percentage
    SET v_percentage_used = (v_spent_amount / v_budget_amount) * 100;
    
    -- Check threshold
    IF v_percentage_used >= v_alert_threshold THEN
        INSERT INTO Budget_Alerts (budget_id, user_id, alert_type, percentage_used)
        VALUES (v_budget_id, v_user_id, 'WARNING', v_percentage_used);
    END IF;
END;
```

**Alert Message:**
```
⚠️ Budget Alert: Food & Dining
You have used 87.5% of your monthly budget.
Spent: ₹7,000 of ₹8,000
Remaining: ₹1,000
```

---

## 🎯 Key Observations

### Transaction Flow
1. **User action** triggers API call
2. **Backend validates** before database write
3. **Database trigger** automatically maintains data integrity
4. **Stored procedures** handle complex queries efficiently

### Separation of Concerns
- **Frontend**: User interface, validation display
- **Backend**: Business logic, validation, orchestration
- **Database**: Data storage, triggers, stored procedures
- **Triggers**: Automatic actions (balance updates, alerts)

### ACID Properties Demonstrated
- **Atomicity**: Transaction either fully completes or fully fails
- **Consistency**: Balance always accurate due to triggers
- **Isolation**: Concurrent transactions handled properly
- **Durability**: Once committed, data persists

---

**These sequence diagrams demonstrate professional-grade system design with proper separation of concerns and automated data integrity maintenance.**
