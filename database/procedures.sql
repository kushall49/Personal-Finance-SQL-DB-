-- ===================================================
-- STORED PROCEDURES FOR PERSONAL FINANCE TRACKER
-- Complex business logic and report generation
-- ===================================================

USE finance_tracker;

-- Set delimiter for procedure definitions
DELIMITER $$

-- ===================================================
-- PROCEDURE 1: Get Monthly Summary Report
-- Purpose: Generate comprehensive monthly financial summary
-- Parameters: p_user_id, p_month, p_year
-- ===================================================

DROP PROCEDURE IF EXISTS sp_GetMonthlySummary$$

CREATE PROCEDURE sp_GetMonthlySummary(
    IN p_user_id INT,
    IN p_month INT,
    IN p_year INT
)
BEGIN
    DECLARE v_start_date DATE;
    DECLARE v_end_date DATE;
    
    -- Calculate date range
    SET v_start_date = DATE(CONCAT(p_year, '-', LPAD(p_month, 2, '0'), '-01'));
    SET v_end_date = LAST_DAY(v_start_date);
    
    -- Summary statistics
    SELECT 
        'Monthly Summary' AS ReportType,
        p_month AS Month,
        p_year AS Year,
        
        -- Total Income
        COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) AS TotalIncome,
        
        -- Total Expenses
        COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) AS TotalExpenses,
        
        -- Net Savings (Income - Expenses)
        COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE -t.amount END), 0) AS NetSavings,
        
        -- Transaction Count
        COUNT(t.transaction_id) AS TotalTransactions,
        
        -- Average Transaction Amount
        ROUND(AVG(t.amount), 2) AS AvgTransactionAmount
        
    FROM Accounts a
    LEFT JOIN Transactions t ON a.account_id = t.account_id
        AND t.transaction_date BETWEEN v_start_date AND v_end_date
    WHERE a.user_id = p_user_id
    GROUP BY p_month, p_year;
    
    -- Category-wise breakdown
    SELECT 
        c.category_name AS Category,
        c.category_type AS Type,
        COUNT(t.transaction_id) AS TransactionCount,
        COALESCE(SUM(t.amount), 0) AS TotalAmount,
        ROUND(AVG(t.amount), 2) AS AvgAmount
    FROM Categories c
    LEFT JOIN Transactions t ON c.category_id = t.category_id
    LEFT JOIN Accounts a ON t.account_id = a.account_id
    WHERE a.user_id = p_user_id
        AND t.transaction_date BETWEEN v_start_date AND v_end_date
    GROUP BY c.category_id, c.category_name, c.category_type
    HAVING TotalAmount > 0
    ORDER BY TotalAmount DESC;
    
END$$

-- ===================================================
-- PROCEDURE 2: Get Category Breakdown
-- Purpose: Detailed analysis of spending by category
-- Parameters: p_user_id, p_start_date, p_end_date
-- ===================================================

DROP PROCEDURE IF EXISTS sp_GetCategoryBreakdown$$

CREATE PROCEDURE sp_GetCategoryBreakdown(
    IN p_user_id INT,
    IN p_start_date DATE,
    IN p_end_date DATE
)
BEGIN
    SELECT 
        c.category_name AS Category,
        c.category_type AS Type,
        COUNT(t.transaction_id) AS TransactionCount,
        SUM(t.amount) AS TotalAmount,
        ROUND(AVG(t.amount), 2) AS AvgTransactionAmount,
        MIN(t.amount) AS MinTransaction,
        MAX(t.amount) AS MaxTransaction,
        
        -- Percentage of total spending
        ROUND(
            (SUM(t.amount) / (
                SELECT SUM(t2.amount)
                FROM Transactions t2
                JOIN Accounts a2 ON t2.account_id = a2.account_id
                WHERE a2.user_id = p_user_id
                    AND t2.transaction_type = c.category_type
                    AND t2.transaction_date BETWEEN p_start_date AND p_end_date
            )) * 100, 2
        ) AS PercentageOfTotal
        
    FROM Categories c
    JOIN Transactions t ON c.category_id = t.category_id
    JOIN Accounts a ON t.account_id = a.account_id
    WHERE a.user_id = p_user_id
        AND t.transaction_date BETWEEN p_start_date AND p_end_date
    GROUP BY c.category_id, c.category_name, c.category_type
    ORDER BY TotalAmount DESC;
    
END$$

-- ===================================================
-- PROCEDURE 3: Get Budget Status
-- Purpose: Compare actual spending vs budgets
-- Parameters: p_user_id, p_month, p_year
-- ===================================================

DROP PROCEDURE IF EXISTS sp_GetBudgetStatus$$

CREATE PROCEDURE sp_GetBudgetStatus(
    IN p_user_id INT,
    IN p_month INT,
    IN p_year INT
)
BEGIN
    DECLARE v_start_date DATE;
    DECLARE v_end_date DATE;
    
    SET v_start_date = DATE(CONCAT(p_year, '-', LPAD(p_month, 2, '0'), '-01'));
    SET v_end_date = LAST_DAY(v_start_date);
    
    SELECT 
        c.category_name AS Category,
        b.amount AS BudgetAmount,
        b.alert_threshold AS AlertThreshold,
        
        -- Actual spending
        COALESCE(SUM(t.amount), 0) AS ActualSpending,
        
        -- Remaining budget
        (b.amount - COALESCE(SUM(t.amount), 0)) AS Remaining,
        
        -- Percentage used
        ROUND(
            (COALESCE(SUM(t.amount), 0) / b.amount) * 100, 2
        ) AS PercentageUsed,
        
        -- Status
        CASE 
            WHEN COALESCE(SUM(t.amount), 0) > b.amount THEN 'EXCEEDED'
            WHEN (COALESCE(SUM(t.amount), 0) / b.amount * 100) >= b.alert_threshold THEN 'WARNING'
            ELSE 'ON_TRACK'
        END AS Status,
        
        b.period_type AS Period,
        b.start_date AS StartDate,
        b.end_date AS EndDate
        
    FROM Budgets b
    JOIN Categories c ON b.category_id = c.category_id
    LEFT JOIN Transactions t ON c.category_id = t.category_id
        AND t.transaction_date BETWEEN b.start_date AND b.end_date
    LEFT JOIN Accounts a ON t.account_id = a.account_id
        AND a.user_id = p_user_id
    WHERE b.user_id = p_user_id
        AND b.is_active = TRUE
        AND b.start_date <= v_end_date
        AND b.end_date >= v_start_date
    GROUP BY b.budget_id, c.category_name, b.amount, b.alert_threshold, b.period_type, b.start_date, b.end_date
    ORDER BY PercentageUsed DESC;
    
END$$

-- ===================================================
-- PROCEDURE 4: Get Account Summary
-- Purpose: Summary of all accounts with balances
-- Parameters: p_user_id
-- ===================================================

DROP PROCEDURE IF EXISTS sp_GetAccountSummary$$

CREATE PROCEDURE sp_GetAccountSummary(
    IN p_user_id INT
)
BEGIN
    SELECT 
        a.account_name AS AccountName,
        a.account_type AS AccountType,
        a.balance AS CurrentBalance,
        a.currency AS Currency,
        a.bank_name AS BankName,
        
        -- Transaction counts
        COUNT(t.transaction_id) AS TotalTransactions,
        
        -- Last transaction date
        MAX(t.transaction_date) AS LastTransactionDate,
        
        -- Account age
        DATEDIFF(CURDATE(), a.created_at) AS AccountAgeDays,
        
        a.is_active AS IsActive
        
    FROM Accounts a
    LEFT JOIN Transactions t ON a.account_id = t.account_id
    WHERE a.user_id = p_user_id
    GROUP BY a.account_id, a.account_name, a.account_type, a.balance, a.currency, a.bank_name, a.created_at, a.is_active
    ORDER BY a.account_type, a.account_name;
    
    -- Total net worth
    SELECT 
        SUM(CASE 
            WHEN account_type IN ('bank', 'cash', 'digital_wallet', 'investment') THEN balance
            WHEN account_type IN ('credit_card') THEN balance
            ELSE 0
        END) AS TotalNetWorth,
        
        SUM(CASE 
            WHEN account_type IN ('bank', 'cash', 'digital_wallet', 'investment') AND balance > 0 THEN balance
            ELSE 0
        END) AS TotalAssets,
        
        SUM(CASE 
            WHEN balance < 0 THEN ABS(balance)
            ELSE 0
        END) AS TotalLiabilities
        
    FROM Accounts
    WHERE user_id = p_user_id AND is_active = TRUE;
    
END$$

-- ===================================================
-- PROCEDURE 5: Get Upcoming Recurring Payments
-- Purpose: List upcoming bills and subscriptions
-- Parameters: p_user_id, p_days_ahead
-- ===================================================

DROP PROCEDURE IF EXISTS sp_GetUpcomingPayments$$

CREATE PROCEDURE sp_GetUpcomingPayments(
    IN p_user_id INT,
    IN p_days_ahead INT
)
BEGIN
    SELECT 
        rp.payment_name AS PaymentName,
        c.category_name AS Category,
        rp.amount AS Amount,
        rp.frequency AS Frequency,
        rp.next_payment_date AS NextPaymentDate,
        DATEDIFF(rp.next_payment_date, CURDATE()) AS DaysUntilDue,
        a.account_name AS AccountName,
        rp.auto_pay AS AutoPay,
        rp.description AS Description
        
    FROM Recurring_Payments rp
    JOIN Categories c ON rp.category_id = c.category_id
    JOIN Accounts a ON rp.account_id = a.account_id
    WHERE rp.user_id = p_user_id
        AND rp.is_active = TRUE
        AND rp.next_payment_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL p_days_ahead DAY)
    ORDER BY rp.next_payment_date ASC;
    
END$$

-- ===================================================
-- PROCEDURE 6: Add Transaction with Tags
-- Purpose: Insert transaction and associated tags atomically
-- Parameters: Transaction details + tag list
-- ===================================================

DROP PROCEDURE IF EXISTS sp_AddTransaction$$

CREATE PROCEDURE sp_AddTransaction(
    IN p_account_id INT,
    IN p_category_id INT,
    IN p_amount DECIMAL(15,2),
    IN p_transaction_type ENUM('income', 'expense', 'transfer'),
    IN p_transaction_date DATE,
    IN p_description TEXT,
    IN p_tags VARCHAR(255),  -- Comma-separated tag names
    OUT p_transaction_id INT
)
BEGIN
    DECLARE v_tag_name VARCHAR(30);
    DECLARE v_tag_id INT;
    DECLARE v_pos INT;
    DECLARE v_remaining VARCHAR(255);
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_transaction_id = -1;
    END;
    
    START TRANSACTION;
    
    -- Insert transaction
    INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
    VALUES (p_account_id, p_category_id, p_amount, p_transaction_type, p_transaction_date, p_description);
    
    SET p_transaction_id = LAST_INSERT_ID();
    
    -- Process tags if provided
    IF p_tags IS NOT NULL AND LENGTH(TRIM(p_tags)) > 0 THEN
        SET v_remaining = CONCAT(p_tags, ',');
        
        WHILE LENGTH(v_remaining) > 0 DO
            SET v_pos = LOCATE(',', v_remaining);
            SET v_tag_name = TRIM(SUBSTRING(v_remaining, 1, v_pos - 1));
            SET v_remaining = SUBSTRING(v_remaining, v_pos + 1);
            
            IF LENGTH(v_tag_name) > 0 THEN
                -- Get or create tag
                SELECT tag_id INTO v_tag_id FROM Tags WHERE tag_name = v_tag_name;
                
                IF v_tag_id IS NULL THEN
                    INSERT INTO Tags (tag_name) VALUES (v_tag_name);
                    SET v_tag_id = LAST_INSERT_ID();
                END IF;
                
                -- Link transaction to tag
                INSERT IGNORE INTO Transaction_Tags (transaction_id, tag_id)
                VALUES (p_transaction_id, v_tag_id);
            END IF;
        END WHILE;
    END IF;
    
    COMMIT;
    
END$$

-- Reset delimiter
DELIMITER ;

-- ===================================================
-- TESTING PROCEDURES
-- ===================================================

-- Test 1: Monthly summary for John (user_id = 1)
-- CALL sp_GetMonthlySummary(1, 11, 2025);

-- Test 2: Category breakdown
-- CALL sp_GetCategoryBreakdown(1, '2025-11-01', '2025-11-30');

-- Test 3: Budget status
-- CALL sp_GetBudgetStatus(1, 11, 2025);

-- Test 4: Account summary
-- CALL sp_GetAccountSummary(1);

-- Test 5: Upcoming payments (next 30 days)
-- CALL sp_GetUpcomingPayments(1, 30);

-- Test 6: Add transaction with tags
-- CALL sp_AddTransaction(1, 1, 1200.00, 'expense', CURDATE(), 'Test transaction', 'essential,planned', @trans_id);
-- SELECT @trans_id;

SELECT 'Stored procedures created successfully!' AS Status;
