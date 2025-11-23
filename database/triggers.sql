-- ===================================================
-- DATABASE TRIGGERS FOR PERSONAL FINANCE TRACKER
-- Automatic balance updates and data validation
-- ===================================================

USE finance_tracker;

-- Set delimiter for trigger definitions
DELIMITER $$

-- ===================================================
-- TRIGGER 1: Update Account Balance After Transaction Insert
-- Purpose: Automatically update account balance when new transaction is added
-- Type: AFTER INSERT
-- ===================================================

DROP TRIGGER IF EXISTS trg_UpdateBalanceAfterInsert$$

CREATE TRIGGER trg_UpdateBalanceAfterInsert
AFTER INSERT ON Transactions
FOR EACH ROW
BEGIN
    DECLARE v_account_type VARCHAR(20);
    
    -- Get account type
    SELECT account_type INTO v_account_type
    FROM Accounts
    WHERE account_id = NEW.account_id;
    
    -- Update balance based on transaction type and account type
    IF NEW.transaction_type = 'income' THEN
        -- Add income to balance
        UPDATE Accounts
        SET balance = balance + NEW.amount,
            updated_at = CURRENT_TIMESTAMP
        WHERE account_id = NEW.account_id;
        
    ELSEIF NEW.transaction_type = 'expense' THEN
        -- Subtract expense from balance
        -- For credit cards, decrease balance (more negative)
        IF v_account_type = 'credit_card' THEN
            UPDATE Accounts
            SET balance = balance - NEW.amount,
                updated_at = CURRENT_TIMESTAMP
            WHERE account_id = NEW.account_id;
        ELSE
            -- For other accounts, decrease balance
            UPDATE Accounts
            SET balance = balance - NEW.amount,
                updated_at = CURRENT_TIMESTAMP
            WHERE account_id = NEW.account_id;
        END IF;
    END IF;
    
END$$

-- ===================================================
-- TRIGGER 2: Update Account Balance After Transaction Update
-- Purpose: Recalculate balance when transaction amount is modified
-- Type: AFTER UPDATE
-- ===================================================

DROP TRIGGER IF EXISTS trg_UpdateBalanceAfterUpdate$$

CREATE TRIGGER trg_UpdateBalanceAfterUpdate
AFTER UPDATE ON Transactions
FOR EACH ROW
BEGIN
    DECLARE v_account_type VARCHAR(20);
    DECLARE v_balance_change DECIMAL(15,2);
    
    -- Only proceed if amount or type changed
    IF OLD.amount != NEW.amount OR OLD.transaction_type != NEW.transaction_type THEN
        
        -- Get account type
        SELECT account_type INTO v_account_type
        FROM Accounts
        WHERE account_id = NEW.account_id;
        
        -- Reverse old transaction effect
        IF OLD.transaction_type = 'income' THEN
            SET v_balance_change = -OLD.amount;
        ELSE
            SET v_balance_change = OLD.amount;
        END IF;
        
        -- Apply new transaction effect
        IF NEW.transaction_type = 'income' THEN
            SET v_balance_change = v_balance_change + NEW.amount;
        ELSE
            SET v_balance_change = v_balance_change - NEW.amount;
        END IF;
        
        -- Update account balance
        UPDATE Accounts
        SET balance = balance + v_balance_change,
            updated_at = CURRENT_TIMESTAMP
        WHERE account_id = NEW.account_id;
        
    END IF;
    
END$$

-- ===================================================
-- TRIGGER 3: Update Account Balance After Transaction Delete
-- Purpose: Reverse balance changes when transaction is deleted
-- Type: AFTER DELETE
-- ===================================================

DROP TRIGGER IF EXISTS trg_UpdateBalanceAfterDelete$$

CREATE TRIGGER trg_UpdateBalanceAfterDelete
AFTER DELETE ON Transactions
FOR EACH ROW
BEGIN
    -- Reverse the transaction effect on balance
    IF OLD.transaction_type = 'income' THEN
        -- Remove income from balance
        UPDATE Accounts
        SET balance = balance - OLD.amount,
            updated_at = CURRENT_TIMESTAMP
        WHERE account_id = OLD.account_id;
        
    ELSEIF OLD.transaction_type = 'expense' THEN
        -- Add back expense amount to balance
        UPDATE Accounts
        SET balance = balance + OLD.amount,
            updated_at = CURRENT_TIMESTAMP
        WHERE account_id = OLD.account_id;
    END IF;
    
END$$

-- ===================================================
-- TRIGGER 4: Prevent Negative Balance (Except Credit Cards)
-- Purpose: Ensure accounts don't go negative (except credit cards)
-- Type: BEFORE INSERT
-- ===================================================

DROP TRIGGER IF EXISTS trg_PreventNegativeBalance$$

CREATE TRIGGER trg_PreventNegativeBalance
BEFORE INSERT ON Transactions
FOR EACH ROW
BEGIN
    DECLARE v_current_balance DECIMAL(15,2);
    DECLARE v_account_type VARCHAR(20);
    DECLARE v_new_balance DECIMAL(15,2);
    
    -- Get current balance and account type
    SELECT balance, account_type INTO v_current_balance, v_account_type
    FROM Accounts
    WHERE account_id = NEW.account_id;
    
    -- Calculate projected balance after transaction
    IF NEW.transaction_type = 'expense' THEN
        SET v_new_balance = v_current_balance - NEW.amount;
    ELSE
        SET v_new_balance = v_current_balance + NEW.amount;
    END IF;
    
    -- Prevent negative balance for non-credit card accounts
    IF v_account_type != 'credit_card' AND v_new_balance < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Transaction rejected: Insufficient balance. Account would have negative balance.',
            MYSQL_ERRNO = 1644;
    END IF;
    
    -- Prevent credit cards from having positive balance
    IF v_account_type = 'credit_card' AND v_new_balance > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Transaction rejected: Credit card balance cannot be positive.',
            MYSQL_ERRNO = 1645;
    END IF;
    
END$$

-- ===================================================
-- TRIGGER 5: Validate Transaction Date
-- Purpose: Ensure transaction date is not in the future
-- Type: BEFORE INSERT
-- ===================================================

DROP TRIGGER IF EXISTS trg_ValidateTransactionDate$$

CREATE TRIGGER trg_ValidateTransactionDate
BEFORE INSERT ON Transactions
FOR EACH ROW
BEGIN
    IF NEW.transaction_date > CURDATE() THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Transaction rejected: Transaction date cannot be in the future.',
            MYSQL_ERRNO = 1646;
    END IF;
END$$

-- ===================================================
-- TRIGGER 6: Update Recurring Payment Next Date
-- Purpose: Automatically calculate next payment date
-- Type: BEFORE INSERT
-- ===================================================

DROP TRIGGER IF EXISTS trg_SetNextPaymentDate$$

CREATE TRIGGER trg_SetNextPaymentDate
BEFORE INSERT ON Recurring_Payments
FOR EACH ROW
BEGIN
    -- If next_payment_date is not provided, calculate it
    IF NEW.next_payment_date IS NULL THEN
        SET NEW.next_payment_date = NEW.start_date;
    END IF;
END$$

-- ===================================================
-- TRIGGER 7: Log Budget Threshold Breach
-- Purpose: Create alert when budget threshold is exceeded
-- Note: This requires an Alerts table (optional enhancement)
-- Type: AFTER INSERT on Transactions
-- ===================================================

-- First create the Alerts table (optional)
CREATE TABLE IF NOT EXISTS Budget_Alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    budget_id INT NOT NULL,
    user_id INT NOT NULL,
    alert_type ENUM('WARNING', 'EXCEEDED') NOT NULL,
    alert_message TEXT,
    percentage_used DECIMAL(5,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN DEFAULT FALSE,
    
    CONSTRAINT fk_alerts_budget FOREIGN KEY (budget_id)
        REFERENCES Budgets(budget_id)
        ON DELETE CASCADE,
    
    CONSTRAINT fk_alerts_user FOREIGN KEY (user_id)
        REFERENCES Users(user_id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

DROP TRIGGER IF EXISTS trg_CheckBudgetThreshold$$

CREATE TRIGGER trg_CheckBudgetThreshold
AFTER INSERT ON Transactions
FOR EACH ROW
BEGIN
    DECLARE v_user_id INT;
    DECLARE v_budget_id INT;
    DECLARE v_budget_amount DECIMAL(15,2);
    DECLARE v_spent_amount DECIMAL(15,2);
    DECLARE v_alert_threshold DECIMAL(5,2);
    DECLARE v_percentage_used DECIMAL(5,2);
    DECLARE v_alert_exists INT;
    
    -- Only check for expenses
    IF NEW.transaction_type = 'expense' THEN
        
        -- Get user_id from account
        SELECT user_id INTO v_user_id
        FROM Accounts
        WHERE account_id = NEW.account_id;
        
        -- Check if there's an active budget for this category
        SELECT 
            b.budget_id,
            b.amount,
            b.alert_threshold
        INTO 
            v_budget_id,
            v_budget_amount,
            v_alert_threshold
        FROM Budgets b
        WHERE b.user_id = v_user_id
            AND b.category_id = NEW.category_id
            AND b.is_active = TRUE
            AND NEW.transaction_date BETWEEN b.start_date AND b.end_date
        LIMIT 1;
        
        -- If budget exists, check spending
        IF v_budget_id IS NOT NULL THEN
            
            -- Calculate total spent in this budget period
            SELECT COALESCE(SUM(t.amount), 0) INTO v_spent_amount
            FROM Transactions t
            JOIN Accounts a ON t.account_id = a.account_id
            JOIN Budgets b ON b.category_id = t.category_id
            WHERE b.budget_id = v_budget_id
                AND a.user_id = v_user_id
                AND t.transaction_type = 'expense'
                AND t.transaction_date BETWEEN b.start_date AND b.end_date;
            
            -- Calculate percentage used
            SET v_percentage_used = (v_spent_amount / v_budget_amount) * 100;
            
            -- Check if alert should be created
            IF v_percentage_used >= v_alert_threshold THEN
                
                -- Check if alert already exists for this budget
                SELECT COUNT(*) INTO v_alert_exists
                FROM Budget_Alerts
                WHERE budget_id = v_budget_id
                    AND created_at >= (SELECT start_date FROM Budgets WHERE budget_id = v_budget_id)
                    AND alert_type = IF(v_percentage_used >= 100, 'EXCEEDED', 'WARNING');
                
                -- Insert alert only if it doesn't exist
                IF v_alert_exists = 0 THEN
                    INSERT INTO Budget_Alerts (budget_id, user_id, alert_type, alert_message, percentage_used)
                    VALUES (
                        v_budget_id,
                        v_user_id,
                        IF(v_percentage_used >= 100, 'EXCEEDED', 'WARNING'),
                        CONCAT(
                            'Budget alert: You have used ',
                            ROUND(v_percentage_used, 2),
                            '% of your budget for this category. ',
                            'Spent: ₹', ROUND(v_spent_amount, 2),
                            ' of ₹', ROUND(v_budget_amount, 2)
                        ),
                        v_percentage_used
                    );
                END IF;
            END IF;
        END IF;
    END IF;
    
END$$

-- ===================================================
-- TRIGGER 8: Validate Account Balance Update
-- Purpose: Additional validation when updating account balance manually
-- Type: BEFORE UPDATE
-- ===================================================

DROP TRIGGER IF EXISTS trg_ValidateAccountUpdate$$

CREATE TRIGGER trg_ValidateAccountUpdate
BEFORE UPDATE ON Accounts
FOR EACH ROW
BEGIN
    -- Prevent negative balance for non-credit accounts
    IF NEW.account_type NOT IN ('credit_card') AND NEW.balance < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Account update rejected: Balance cannot be negative for this account type.',
            MYSQL_ERRNO = 1647;
    END IF;
    
    -- Prevent positive balance for credit cards
    IF NEW.account_type = 'credit_card' AND NEW.balance > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Account update rejected: Credit card balance cannot be positive.',
            MYSQL_ERRNO = 1648;
    END IF;
    
    -- Auto-update timestamp
    SET NEW.updated_at = CURRENT_TIMESTAMP;
    
END$$

-- Reset delimiter
DELIMITER ;

-- ===================================================
-- TESTING TRIGGERS
-- ===================================================

-- Test 1: Insert a transaction and check balance update
-- SELECT balance FROM Accounts WHERE account_id = 1;
-- INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
-- VALUES (1, 1, 500.00, 'expense', CURDATE(), 'Test transaction for trigger');
-- SELECT balance FROM Accounts WHERE account_id = 1;

-- Test 2: Try to create negative balance (should fail)
-- INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
-- VALUES (2, 1, 10000.00, 'expense', CURDATE(), 'This should fail');

-- Test 3: Update transaction amount
-- UPDATE Transactions SET amount = 600.00 WHERE transaction_id = (SELECT MAX(transaction_id) FROM Transactions);
-- SELECT balance FROM Accounts WHERE account_id = 1;

-- Test 4: Delete transaction
-- DELETE FROM Transactions WHERE transaction_id = (SELECT MAX(transaction_id) FROM Transactions);
-- SELECT balance FROM Accounts WHERE account_id = 1;

-- Create index on Budget_Alerts for performance
CREATE INDEX idx_budget_alerts_user ON Budget_Alerts(user_id, is_read);
CREATE INDEX idx_budget_alerts_budget ON Budget_Alerts(budget_id);

SELECT 'Database triggers created successfully!' AS Status;
SELECT 'Total triggers created: 8' AS Info;
