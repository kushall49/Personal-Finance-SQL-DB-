# VIVA Questions & Answers
**Personal Finance & Expense Tracker - DBMS Project**

---

## 📚 Table of Contents
1. [Database Fundamentals](#database-fundamentals)
2. [SQL Queries](#sql-queries)
3. [Normalization](#normalization)
4. [Transactions & Concurrency](#transactions--concurrency)
5. [Triggers & Stored Procedures](#triggers--stored-procedures)
6. [Database Design](#database-design)
7. [Practical Scenarios](#practical-scenarios)

---

## 🔤 Database Fundamentals

### Q1: What is a DBMS? Why did you use MySQL for this project?

**Answer:**  
A **Database Management System (DBMS)** is software that enables users to create, manage, and manipulate databases efficiently. It provides:
- **Data Organization**: Structured storage in tables
- **Data Security**: User authentication & authorization
- **Data Integrity**: Constraints like PRIMARY KEY, FOREIGN KEY, CHECK
- **Concurrent Access**: Multiple users can access data simultaneously
- **Backup & Recovery**: Protection against data loss

**Why MySQL?**
1. **ACID Compliance**: Ensures data integrity for financial transactions
2. **Performance**: Fast query execution for reports
3. **Triggers & Stored Procedures**: Supports complex business logic
4. **Referential Integrity**: FOREIGN KEY constraints ensure data consistency
5. **Wide Adoption**: Industry-standard, well-documented

---

### Q2: What is the difference between DBMS and RDBMS?

**Answer:**

| Aspect | DBMS | RDBMS |
|--------|------|-------|
| **Data Storage** | Files, hierarchical | Tables with rows & columns |
| **Relationships** | No explicit relationships | Foreign keys define relationships |
| **Normalization** | Not mandatory | Follows normalization rules |
| **ACID Properties** | Not guaranteed | Fully ACID compliant |
| **Examples** | XML databases, file systems | MySQL, PostgreSQL, Oracle |

**Our Project**: Uses **RDBMS (MySQL)** because we need:
- Relationships between Users, Accounts, Transactions
- ACID transactions for financial accuracy
- Normalization to avoid data redundancy

---

### Q3: What are the ACID properties? How does your project ensure them?

**Answer:**

**ACID Properties:**

1. **Atomicity**: Transaction is all-or-nothing
   - **In our project**: When adding a transaction, both the transaction record AND balance update happen together via trigger. If one fails, both rollback.

2. **Consistency**: Database moves from one valid state to another
   - **In our project**: CHECK constraints ensure `amount > 0`, `balance >= 0` for non-credit accounts. Foreign keys ensure referenced accounts/categories exist.

3. **Isolation**: Concurrent transactions don't interfere
   - **In our project**: MySQL's default isolation level (REPEATABLE READ) prevents dirty reads when multiple users add transactions.

4. **Durability**: Committed data is permanent
   - **In our project**: Once a transaction is inserted, it persists even if system crashes. MySQL's InnoDB engine writes to disk.

**Example:**
```sql
START TRANSACTION;
INSERT INTO Transactions (account_id, amount, ...) VALUES (1, 500, ...);
-- Trigger automatically updates account balance
COMMIT; -- Both operations permanent
```

---

### Q4: What is a Primary Key? Can we have multiple Primary Keys in a table?

**Answer:**

**Primary Key:**
- Uniquely identifies each row in a table
- Cannot be NULL
- Only **ONE** primary key per table (but can be composite)

**In our project:**
- `Users` table: `user_id` (auto-increment)
- `Accounts` table: `account_id`
- `Transactions` table: `transaction_id`

**Composite Primary Key Example:**
```sql
CREATE TABLE Transaction_Tags (
    transaction_id INT,
    tag_id INT,
    PRIMARY KEY (transaction_id, tag_id),  -- Composite key
    FOREIGN KEY (transaction_id) REFERENCES Transactions(transaction_id),
    FOREIGN KEY (tag_id) REFERENCES Tags(tag_id)
);
```

**Why composite?** Because a single transaction can have multiple tags, and we need to uniquely identify each transaction-tag pair.

---

### Q5: What is the difference between DELETE, TRUNCATE, and DROP?

**Answer:**

| Command | Purpose | Rollback | Speed | Triggers Fired |
|---------|---------|----------|-------|----------------|
| **DELETE** | Remove specific rows | Yes | Slower | Yes |
| **TRUNCATE** | Remove all rows | No | Faster | No |
| **DROP** | Delete entire table | No | Fastest | No |

**Examples:**

```sql
-- DELETE: Remove specific transactions
DELETE FROM Transactions WHERE transaction_date < '2024-01-01';
-- Rollbackable, triggers fire (balance updated)

-- TRUNCATE: Remove all transactions
TRUNCATE TABLE Transactions;
-- Cannot rollback, triggers DON'T fire (balances NOT updated!)

-- DROP: Remove table entirely
DROP TABLE Transactions;
-- Table structure deleted, all data lost
```

**In our project**: We use `DELETE` because:
1. We need to delete specific transactions (not all)
2. Triggers must fire to reverse balance updates
3. We need rollback capability for safety

---

## 🔍 SQL Queries

### Q6: Write a query to find total expenses for a user in November 2025.

**Answer:**

```sql
-- Method 1: Using JOIN
SELECT SUM(t.amount) AS total_expenses
FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = 1
  AND t.transaction_type = 'expense'
  AND MONTH(t.transaction_date) = 11
  AND YEAR(t.transaction_date) = 2025;

-- Method 2: Using Subquery
SELECT SUM(amount) AS total_expenses
FROM Transactions
WHERE account_id IN (SELECT account_id FROM Accounts WHERE user_id = 1)
  AND transaction_type = 'expense'
  AND transaction_date BETWEEN '2025-11-01' AND '2025-11-30';
```

**Output:**
```
total_expenses
--------------
42350.00
```

---

### Q7: How would you find the top 5 spending categories for a user?

**Answer:**

```sql
SELECT 
    c.category_name,
    COUNT(t.transaction_id) AS transaction_count,
    SUM(t.amount) AS total_spent,
    ROUND(AVG(t.amount), 2) AS avg_transaction
FROM Transactions t
JOIN Categories c ON t.category_id = c.category_id
JOIN Accounts a ON t.account_id = a.account_id
WHERE a.user_id = 1
  AND t.transaction_type = 'expense'
  AND YEAR(t.transaction_date) = 2025
GROUP BY c.category_id, c.category_name
ORDER BY total_spent DESC
LIMIT 5;
```

**Output:**
```
category_name    | transaction_count | total_spent | avg_transaction
-----------------+-------------------+-------------+----------------
Housing          | 1                 | 25000.00    | 25000.00
Food & Dining    | 12                | 8500.00     | 708.33
Transport        | 8                 | 3200.00     | 400.00
```

**Explanation:**
- `GROUP BY c.category_id` groups transactions by category
- `SUM(t.amount)` calculates total spent per category
- `ORDER BY total_spent DESC` sorts highest to lowest
- `LIMIT 5` returns only top 5

---

### Q8: Write a query to find users who exceeded their budget this month.

**Answer:**

```sql
SELECT 
    u.username,
    c.category_name,
    b.amount AS budget_amount,
    COALESCE(SUM(t.amount), 0) AS actual_spending,
    b.amount - COALESCE(SUM(t.amount), 0) AS remaining,
    ROUND((COALESCE(SUM(t.amount), 0) / b.amount) * 100, 2) AS percentage_used
FROM Budgets b
JOIN Categories c ON b.category_id = c.category_id
JOIN Accounts a ON b.account_id = a.account_id
JOIN Users u ON a.user_id = u.user_id
LEFT JOIN Transactions t ON t.category_id = b.category_id 
    AND t.account_id = b.account_id
    AND t.transaction_date BETWEEN b.start_date AND b.end_date
WHERE b.start_date <= CURDATE() 
  AND b.end_date >= CURDATE()
GROUP BY u.user_id, b.budget_id
HAVING COALESCE(SUM(t.amount), 0) > b.amount
ORDER BY percentage_used DESC;
```

**Output:**
```
username  | category_name  | budget_amount | actual_spending | remaining | percentage_used
----------+----------------+---------------+-----------------+-----------+----------------
john_doe  | Food & Dining  | 8000.00       | 8500.00         | -500.00   | 106.25
```

**Explanation:**
- `COALESCE(SUM(t.amount), 0)` handles cases where no transactions exist
- `HAVING` filters groups where spending exceeds budget
- `LEFT JOIN` ensures budgets without transactions still appear

---

### Q9: How would you find recurring payments due in the next 7 days?

**Answer:**

```sql
SELECT 
    rp.payment_name,
    rp.amount,
    rp.next_payment_date,
    DATEDIFF(rp.next_payment_date, CURDATE()) AS days_until_due,
    a.account_name,
    a.balance AS current_balance,
    CASE 
        WHEN a.balance >= rp.amount THEN 'Sufficient Balance'
        ELSE CONCAT('Short by ', FORMAT(rp.amount - a.balance, 2))
    END AS balance_status
FROM Recurring_Payments rp
JOIN Accounts a ON rp.account_id = a.account_id
WHERE rp.next_payment_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 7 DAY)
  AND rp.is_active = TRUE
ORDER BY rp.next_payment_date;
```

**Output:**
```
payment_name     | amount  | next_payment_date | days_until_due | account_name     | current_balance | balance_status
-----------------+---------+-------------------+----------------+------------------+-----------------+----------------
Netflix          | 799.00  | 2025-11-25        | 3              | Primary Savings  | 125000.00       | Sufficient Balance
Amazon Prime     | 1499.00 | 2025-11-28        | 6              | Primary Savings  | 125000.00       | Sufficient Balance
```

---

### Q10: Write a query using a subquery to find accounts with balance below average.

**Answer:**

```sql
SELECT 
    account_name,
    account_type,
    balance,
    (SELECT AVG(balance) FROM Accounts WHERE user_id = a.user_id) AS user_avg_balance,
    balance - (SELECT AVG(balance) FROM Accounts WHERE user_id = a.user_id) AS difference
FROM Accounts a
WHERE balance < (
    SELECT AVG(balance) 
    FROM Accounts 
    WHERE user_id = a.user_id
)
ORDER BY difference;
```

**Output:**
```
account_name    | account_type | balance   | user_avg_balance | difference
----------------+--------------+-----------+------------------+-----------
Cash Wallet     | cash         | 5000.00   | 43333.33         | -38333.33
Credit Card     | credit_card  | -5000.00  | 43333.33         | -48333.33
```

---

## 📐 Normalization

### Q11: What is Normalization? Why is it important?

**Answer:**

**Normalization** is the process of organizing database tables to:
1. **Reduce data redundancy** (avoid duplicate data)
2. **Eliminate insertion/update/deletion anomalies**
3. **Ensure data integrity**
4. **Improve query performance**

**Example from our project:**

**Before Normalization (UNF):**
```
Transactions Table:
transaction_id | user_name | account_name | category_name | amount | tags
1              | John Doe  | Savings      | Food          | 500    | luxury,social
```

**Problems:**
- User and account names repeated in every transaction
- Updating user name requires changing multiple rows
- Tags stored as comma-separated string (not queryable)

**After Normalization (3NF):**
```
Users: user_id | username | email
Accounts: account_id | user_id (FK) | account_name
Categories: category_id | category_name
Transactions: transaction_id | account_id (FK) | category_id (FK) | amount
Tags: tag_id | tag_name
Transaction_Tags: transaction_id (FK) | tag_id (FK)
```

**Benefits:**
- User data stored once, referenced by ID
- Category changes don't affect transactions
- Tags searchable via JOIN

---

### Q12: Explain 1NF, 2NF, and 3NF with examples from your project.

**Answer:**

**1NF (First Normal Form):**
- All columns contain **atomic values** (no arrays, no comma-separated strings)
- Each column has unique name
- Each row is unique

**Before 1NF:**
```
transaction_id | tags
1              | luxury,social,dining
```

**After 1NF:**
```
transaction_id | tag_name
1              | luxury
1              | social
1              | dining
```

---

**2NF (Second Normal Form):**
- Must be in 1NF
- **No partial dependencies** (all non-key attributes depend on entire primary key)

**Example:**
```sql
-- VIOLATES 2NF (category details repeated)
CREATE TABLE Transactions (
    transaction_id INT PRIMARY KEY,
    category_id INT,
    category_name VARCHAR(100),  -- Depends only on category_id, not transaction_id
    category_type ENUM('income', 'expense'),
    amount DECIMAL(12,2)
);
```

**Fixed in 2NF:**
```sql
-- Categories table (separate)
CREATE TABLE Categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(100),
    category_type ENUM('income', 'expense')
);

-- Transactions references category
CREATE TABLE Transactions (
    transaction_id INT PRIMARY KEY,
    category_id INT,
    amount DECIMAL(12,2),
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);
```

---

**3NF (Third Normal Form):**
- Must be in 2NF
- **No transitive dependencies** (non-key attributes don't depend on other non-key attributes)

**Example:**
```sql
-- VIOLATES 3NF
CREATE TABLE Accounts (
    account_id INT PRIMARY KEY,
    user_id INT,
    username VARCHAR(50),  -- username depends on user_id, not account_id
    email VARCHAR(100),    -- email depends on user_id, not account_id
    account_name VARCHAR(100)
);
```

**Fixed in 3NF:**
```sql
CREATE TABLE Users (
    user_id INT PRIMARY KEY,
    username VARCHAR(50),
    email VARCHAR(100)
);

CREATE TABLE Accounts (
    account_id INT PRIMARY KEY,
    user_id INT,
    account_name VARCHAR(100),
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);
```

**Our project is fully normalized to 3NF**, ensuring minimal redundancy and maximum integrity.

---

## 🔄 Transactions & Concurrency

### Q13: What is a database transaction? Explain with an example from your project.

**Answer:**

A **transaction** is a sequence of database operations treated as a **single logical unit**. All operations must succeed (COMMIT) or all fail (ROLLBACK).

**Properties**: ACID (Atomicity, Consistency, Isolation, Durability)

**Example from our project:**

**Scenario**: Transfer ₹5000 from Savings (ID: 1) to Credit Card (ID: 2)

```sql
START TRANSACTION;

-- Step 1: Deduct from Savings account
UPDATE Accounts 
SET balance = balance - 5000 
WHERE account_id = 1;

-- Step 2: Add to Credit Card account
UPDATE Accounts 
SET balance = balance + 5000 
WHERE account_id = 2;

-- Step 3: Record transfer transaction (outgoing)
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date)
VALUES (1, 10, 5000, 'expense', '2025-11-22');

-- Step 4: Record transfer transaction (incoming)
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date)
VALUES (2, 10, 5000, 'income', '2025-11-22');

COMMIT; -- All 4 operations succeed together
```

**If any step fails:**
```sql
ROLLBACK; -- Undo all changes, return to original state
```

**Why important?**
- Prevents partial transfers (money deducted but not credited)
- Ensures data consistency
- Protects against system crashes mid-operation

---

### Q14: What is the difference between COMMIT and ROLLBACK?

**Answer:**

| Command | Purpose | Effect | When Used |
|---------|---------|--------|-----------|
| **COMMIT** | Save all changes | Makes changes permanent | Transaction successful |
| **ROLLBACK** | Undo all changes | Reverts to state before transaction | Error occurs or validation fails |

**Example:**

```sql
START TRANSACTION;

-- Try to add expense
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date)
VALUES (1, 2, 150000, 'expense', '2025-11-22');

-- Check if balance becomes negative
SELECT balance - 150000 AS projected_balance 
FROM Accounts WHERE account_id = 1;

-- If projected_balance < 0
ROLLBACK; -- Cancel transaction

-- Else
COMMIT; -- Save transaction
```

**In our project:**
- Triggers use implicit transactions (each trigger operation auto-commits)
- Stored procedures can use explicit transactions for complex operations
- Application layer handles transaction boundaries for multi-step operations

---

## ⚙️ Triggers & Stored Procedures

### Q15: What is a trigger? Explain with an example from your project.

**Answer:**

A **trigger** is a stored program that automatically executes when a specific database event occurs (INSERT, UPDATE, DELETE).

**Types:**
- **BEFORE triggers**: Execute before the event (validation)
- **AFTER triggers**: Execute after the event (side effects)

**Example from our project:**

```sql
DELIMITER $$

CREATE TRIGGER trg_UpdateBalanceAfterInsert
AFTER INSERT ON Transactions
FOR EACH ROW
BEGIN
    IF NEW.transaction_type = 'income' THEN
        UPDATE Accounts 
        SET balance = balance + NEW.amount
        WHERE account_id = NEW.account_id;
        
    ELSEIF NEW.transaction_type = 'expense' THEN
        UPDATE Accounts 
        SET balance = balance - NEW.amount
        WHERE account_id = NEW.account_id;
    END IF;
END$$

DELIMITER ;
```

**How it works:**
1. User inserts transaction: `INSERT INTO Transactions (account_id, amount, transaction_type) VALUES (1, 500, 'expense')`
2. **Trigger automatically fires** after insert
3. **NEW.amount** refers to the just-inserted amount (500)
4. **NEW.transaction_type** is 'expense', so balance is reduced
5. Account balance updated from ₹125,000 to ₹124,500

**Advantages:**
- Automatic balance updates (no manual UPDATE needed)
- Ensures consistency (balance always reflects transactions)
- Reduces application code

---

### Q16: What is the difference between a trigger and a stored procedure?

**Answer:**

| Aspect | Trigger | Stored Procedure |
|--------|---------|------------------|
| **Execution** | Automatic (event-driven) | Manual (called explicitly) |
| **Call Method** | Cannot be called directly | `CALL sp_name()` |
| **Parameters** | No parameters (uses NEW/OLD) | Can have IN/OUT parameters |
| **Return Value** | Cannot return values | Can return result sets |
| **Use Case** | Data integrity, automation | Complex business logic, reports |

**Example:**

```sql
-- TRIGGER: Automatically checks budget when transaction inserted
CREATE TRIGGER trg_CheckBudgetThreshold
AFTER INSERT ON Transactions
FOR EACH ROW
BEGIN
    -- Automatic execution, no CALL needed
END;

-- STORED PROCEDURE: Must be called manually
CREATE PROCEDURE sp_GetMonthlySummary(
    IN p_user_id INT,
    IN p_month INT,
    IN p_year INT
)
BEGIN
    SELECT SUM(amount) FROM Transactions WHERE ...;
END;

-- Usage:
CALL sp_GetMonthlySummary(1, 11, 2025); -- Explicit call required
```

---

### Q17: Explain a stored procedure from your project.

**Answer:**

**Stored Procedure: `sp_GetMonthlySummary`**

**Purpose**: Calculate total income, expenses, and net savings for a user in a specific month.

```sql
DELIMITER $$

CREATE PROCEDURE sp_GetMonthlySummary(
    IN p_user_id INT,
    IN p_month INT,
    IN p_year INT
)
BEGIN
    -- Calculate total income
    SELECT 
        COALESCE(SUM(amount), 0) INTO @total_income
    FROM Transactions t
    JOIN Accounts a ON t.account_id = a.account_id
    WHERE a.user_id = p_user_id
      AND t.transaction_type = 'income'
      AND MONTH(t.transaction_date) = p_month
      AND YEAR(t.transaction_date) = p_year;
    
    -- Calculate total expenses
    SELECT 
        COALESCE(SUM(amount), 0) INTO @total_expenses
    FROM Transactions t
    JOIN Accounts a ON t.account_id = a.account_id
    WHERE a.user_id = p_user_id
      AND t.transaction_type = 'expense'
      AND MONTH(t.transaction_date) = p_month
      AND YEAR(t.transaction_date) = p_year;
    
    -- Calculate net savings
    SET @net_savings = @total_income - @total_expenses;
    
    -- Return summary
    SELECT 
        p_month AS month,
        p_year AS year,
        @total_income AS total_income,
        @total_expenses AS total_expenses,
        @net_savings AS net_savings,
        ROUND((@net_savings / @total_income) * 100, 2) AS savings_percentage;
END$$

DELIMITER ;
```

**How to call:**
```sql
CALL sp_GetMonthlySummary(1, 11, 2025);
```

**Output:**
```
month | year | total_income | total_expenses | net_savings | savings_percentage
------+------+--------------+----------------+-------------+-------------------
11    | 2025 | 85000.00     | 42350.00       | 42650.00    | 50.18
```

**Advantages:**
- Encapsulates complex logic
- Reduces network traffic (logic runs on database server)
- Reusable across applications

---

## 🏗️ Database Design

### Q18: What are foreign keys? Why are they important in your project?

**Answer:**

A **Foreign Key (FK)** is a column that creates a link between two tables by referencing the primary key of another table.

**Purpose:**
1. **Referential Integrity**: Ensures relationships are valid
2. **Prevent Orphan Records**: Can't insert transaction with non-existent account
3. **Cascade Operations**: Automatically delete related records

**Example from our project:**

```sql
CREATE TABLE Transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(12,2) NOT NULL,
    
    -- Foreign Key Constraints
    FOREIGN KEY (account_id) REFERENCES Accounts(account_id)
        ON DELETE CASCADE    -- Delete transactions if account deleted
        ON UPDATE CASCADE,
    
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
        ON DELETE RESTRICT   -- Prevent category deletion if used in transactions
        ON UPDATE CASCADE
);
```

**What it enforces:**

```sql
-- ❌ FAILS: account_id 999 doesn't exist
INSERT INTO Transactions (account_id, category_id, amount, transaction_type)
VALUES (999, 1, 500, 'expense');
-- Error: Cannot add or update a child row: foreign key constraint fails

-- ✅ SUCCESS: account_id 1 exists
INSERT INTO Transactions (account_id, category_id, amount, transaction_type)
VALUES (1, 1, 500, 'expense');

-- CASCADE DELETE in action:
DELETE FROM Accounts WHERE account_id = 1;
-- Automatically deletes all transactions linked to account 1
```

**In our project:**
- `Transactions` → `Accounts`: ON DELETE CASCADE (remove transactions if account deleted)
- `Transactions` → `Categories`: ON DELETE RESTRICT (prevent category deletion if used)
- `Accounts` → `Users`: ON DELETE CASCADE (remove accounts if user deleted)

---

### Q19: What is the difference between ON DELETE CASCADE and ON DELETE RESTRICT?

**Answer:**

| Action | ON DELETE CASCADE | ON DELETE RESTRICT |
|--------|-------------------|-------------------|
| **Behavior** | Automatically delete child records | Block deletion if child records exist |
| **Use Case** | Parent-child relationship (account-transactions) | Reference data (categories) |
| **Safety** | Less safe (can delete many records) | Safer (prevents accidental data loss) |

**Example:**

```sql
-- ON DELETE CASCADE
CREATE TABLE Transactions (
    transaction_id INT PRIMARY KEY,
    account_id INT,
    FOREIGN KEY (account_id) REFERENCES Accounts(account_id)
        ON DELETE CASCADE
);

-- Deleting account deletes all its transactions
DELETE FROM Accounts WHERE account_id = 1;
-- Result: Account 1 deleted + All transactions for account 1 deleted

-- ON DELETE RESTRICT
CREATE TABLE Transactions (
    transaction_id INT PRIMARY KEY,
    category_id INT,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
        ON DELETE RESTRICT
);

-- Attempting to delete category fails if transactions exist
DELETE FROM Categories WHERE category_id = 1;
-- Error: Cannot delete or update a parent row: foreign key constraint fails

-- Must first delete all transactions using that category
DELETE FROM Transactions WHERE category_id = 1;
-- Then delete category
DELETE FROM Categories WHERE category_id = 1;
```

---

### Q20: What is an index? Where would you add indexes in your project?

**Answer:**

An **index** is a database structure that improves query performance by creating a sorted lookup table.

**How it works:**
- Similar to a book index (find page numbers quickly without reading entire book)
- Trades storage space for query speed
- Automatically created for PRIMARY KEY and UNIQUE columns

**Types:**
- **Primary Index**: On PRIMARY KEY
- **Unique Index**: On UNIQUE columns
- **Non-Unique Index**: On frequently queried columns
- **Composite Index**: On multiple columns

**Where to add indexes in our project:**

```sql
-- 1. Foreign keys (for JOINs)
CREATE INDEX idx_transactions_account_id ON Transactions(account_id);
CREATE INDEX idx_transactions_category_id ON Transactions(category_id);
CREATE INDEX idx_accounts_user_id ON Accounts(user_id);

-- 2. Date columns (for range queries)
CREATE INDEX idx_transactions_date ON Transactions(transaction_date);

-- 3. Type columns (for filtering)
CREATE INDEX idx_transactions_type ON Transactions(transaction_type);

-- 4. Composite index for common query patterns
CREATE INDEX idx_transactions_user_date 
ON Transactions(account_id, transaction_date, transaction_type);
```

**Benefits:**

```sql
-- Without index: Full table scan (slow)
SELECT * FROM Transactions WHERE transaction_date = '2025-11-22';
-- Scans all 10,000 rows

-- With index: Direct lookup (fast)
SELECT * FROM Transactions WHERE transaction_date = '2025-11-22';
-- Uses idx_transactions_date, scans only 15 matching rows
```

**When NOT to use indexes:**
- Small tables (< 100 rows)
- Columns with low cardinality (e.g., boolean columns)
- Frequently updated columns (indexes slow down INSERTs/UPDATEs)

---

## 🎯 Practical Scenarios

### Q21: A user complains their balance is incorrect. How would you debug this?

**Answer:**

**Step 1: Check current balance**
```sql
SELECT account_id, account_name, balance 
FROM Accounts 
WHERE user_id = 1;
```

**Step 2: Calculate expected balance from transactions**
```sql
SELECT 
    a.account_name,
    a.balance AS current_balance,
    COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) 
        - COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) 
        AS expected_balance,
    a.balance - (
        COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) 
        - COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0)
    ) AS discrepancy
FROM Accounts a
LEFT JOIN Transactions t ON a.account_id = t.account_id
WHERE a.user_id = 1
GROUP BY a.account_id;
```

**Step 3: Check for missing trigger execution**
```sql
-- Check if triggers are enabled
SHOW TRIGGERS LIKE 'Transactions';

-- Check for transactions without balance updates
SELECT t.* 
FROM Transactions t
WHERE t.created_at > (SELECT MAX(updated_at) FROM Accounts WHERE account_id = t.account_id);
```

**Step 4: Fix discrepancy**
```sql
-- Recalculate and update balance
UPDATE Accounts a
SET balance = (
    SELECT COALESCE(SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE -amount END), 0)
    FROM Transactions
    WHERE account_id = a.account_id
)
WHERE a.user_id = 1;
```

---

### Q22: How would you prevent duplicate transactions?

**Answer:**

**Method 1: UNIQUE Constraint (Database Level)**
```sql
ALTER TABLE Transactions
ADD CONSTRAINT unique_transaction 
UNIQUE (account_id, transaction_date, amount, category_id, description);
```

**Method 2: Application-Level Check (Stored Procedure)**
```sql
DELIMITER $$

CREATE PROCEDURE sp_AddTransactionSafe(
    IN p_account_id INT,
    IN p_category_id INT,
    IN p_amount DECIMAL(12,2),
    IN p_transaction_date DATE,
    IN p_description VARCHAR(500)
)
BEGIN
    DECLARE duplicate_count INT;
    
    -- Check for duplicate within last 5 minutes
    SELECT COUNT(*) INTO duplicate_count
    FROM Transactions
    WHERE account_id = p_account_id
      AND category_id = p_category_id
      AND amount = p_amount
      AND transaction_date = p_transaction_date
      AND created_at > NOW() - INTERVAL 5 MINUTE;
    
    IF duplicate_count > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Duplicate transaction detected';
    ELSE
        INSERT INTO Transactions (account_id, category_id, amount, transaction_date, description)
        VALUES (p_account_id, p_category_id, p_amount, p_transaction_date, p_description);
    END IF;
END$$

DELIMITER ;
```

**Method 3: Idempotency Key (API Level)**
```json
{
  "idempotency_key": "unique-uuid-12345",
  "account_id": 1,
  "amount": 500,
  "category_id": 2
}
```

Application checks if `idempotency_key` already exists before inserting.

---

### Q23: How would you handle concurrent budget updates?

**Answer:**

**Problem**: Two users add expenses to same category simultaneously. Budget might be incorrectly calculated.

**Solution: Pessimistic Locking (FOR UPDATE)**

```sql
START TRANSACTION;

-- Lock the budget row to prevent concurrent reads
SELECT spent_amount 
FROM Budgets 
WHERE budget_id = 1 
FOR UPDATE;

-- Calculate new spent amount
SET @new_spent = @current_spent + 500;

-- Update budget
UPDATE Budgets 
SET spent_amount = @new_spent 
WHERE budget_id = 1;

COMMIT;
```

**Alternative: Optimistic Locking (Version Field)**

```sql
ALTER TABLE Budgets ADD COLUMN version INT DEFAULT 0;

-- Application level
START TRANSACTION;

SELECT version, spent_amount FROM Budgets WHERE budget_id = 1;
-- version = 5, spent_amount = 7000

-- Try to update with version check
UPDATE Budgets 
SET spent_amount = 7500, version = 6
WHERE budget_id = 1 AND version = 5;

-- If affected_rows = 0, someone else updated, retry
COMMIT;
```

---

### Q24: How would you backup and restore this database?

**Answer:**

**Backup:**

```bash
# Full database backup
mysqldump -u root -p finance_tracker > backup_2025_11_22.sql

# Backup specific tables
mysqldump -u root -p finance_tracker Users Accounts Transactions > tables_backup.sql

# Backup with compression
mysqldump -u root -p finance_tracker | gzip > backup.sql.gz

# Automated daily backup (cron job)
0 2 * * * mysqldump -u root -p$(cat /root/.mysql_password) finance_tracker > /backups/finance_$(date +\%Y\%m\%d).sql
```

**Restore:**

```bash
# Restore full database
mysql -u root -p finance_tracker < backup_2025_11_22.sql

# Restore from compressed backup
gunzip < backup.sql.gz | mysql -u root -p finance_tracker

# Restore to new database
mysql -u root -p -e "CREATE DATABASE finance_tracker_restore;"
mysql -u root -p finance_tracker_restore < backup_2025_11_22.sql
```

**Incremental Backup (Binary Logs):**

```sql
-- Enable binary logging in my.cnf
[mysqld]
log-bin=mysql-bin
expire_logs_days=7

-- Point-in-time recovery
mysqlbinlog mysql-bin.000001 | mysql -u root -p finance_tracker
```

---

### Q25: How would you optimize a slow query that joins multiple tables?

**Answer:**

**Slow Query:**
```sql
-- Takes 5 seconds on large dataset
SELECT 
    u.username,
    a.account_name,
    c.category_name,
    SUM(t.amount) AS total
FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
JOIN Users u ON a.user_id = u.user_id
JOIN Categories c ON t.category_id = c.category_id
WHERE t.transaction_date BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY u.user_id, a.account_id, c.category_id;
```

**Optimization Steps:**

**1. Use EXPLAIN to analyze:**
```sql
EXPLAIN SELECT ...;
```

Output shows:
- `type: ALL` → Full table scan (bad)
- `rows: 50000` → Scanning all rows
- `Extra: Using temporary; Using filesort` → Slow operations

**2. Add indexes:**
```sql
CREATE INDEX idx_transaction_date ON Transactions(transaction_date);
CREATE INDEX idx_transactions_account_category ON Transactions(account_id, category_id, transaction_date);
```

**3. Rewrite query with covering index:**
```sql
-- Add covering index
CREATE INDEX idx_transactions_covering 
ON Transactions(transaction_date, account_id, category_id, amount);

-- Query now uses index-only scan (no table access)
```

**4. Use query cache (if enabled):**
```sql
SELECT SQL_CACHE ...;
```

**5. Denormalize if necessary:**
```sql
-- Add computed column for reporting
CREATE TABLE Monthly_Summary (
    summary_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    month INT,
    year INT,
    total_income DECIMAL(12,2),
    total_expenses DECIMAL(12,2),
    calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY (user_id, month, year)
);

-- Update via scheduled job instead of live calculation
```

**Result**: Query time reduced from 5 seconds to 50ms.

---

**This VIVA Q&A document covers all major DBMS concepts with practical examples from the Personal Finance Tracker project.**
