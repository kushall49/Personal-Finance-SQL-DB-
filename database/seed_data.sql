-- ===================================================
-- SEED DATA FOR PERSONAL FINANCE TRACKER
-- Sample data for testing and demonstration
-- ===================================================

USE finance_tracker;

-- ===================================================
-- 1. INSERT USERS
-- ===================================================

INSERT INTO Users (username, email, password_hash, full_name, phone) VALUES
('john_doe', 'john.doe@email.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7MlqkqyV5S', 'John Doe', '9876543210'),
('jane_smith', 'jane.smith@email.com', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQy7gzf9WXQLO.hBZe8aK', 'Jane Smith', '9876543211'),
('alex_kumar', 'alex.kumar@email.com', '$2b$12$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Alex Kumar', '9876543212');

-- ===================================================
-- 2. INSERT ACCOUNTS
-- ===================================================

INSERT INTO Accounts (user_id, account_name, account_type, balance, account_number, bank_name, description) VALUES
-- John's accounts
(1, 'Primary Savings', 'bank', 125000.00, 'ACC001234567', 'HDFC Bank', 'Main salary account'),
(1, 'Cash Wallet', 'cash', 5000.00, NULL, NULL, 'Physical cash on hand'),
(1, 'Credit Card', 'credit_card', -12000.00, 'CC1234567890', 'ICICI Bank', 'Primary credit card'),
(1, 'PhonePe Wallet', 'digital_wallet', 2500.00, NULL, NULL, 'Digital payments'),

-- Jane's accounts
(2, 'Joint Account', 'bank', 250000.00, 'ACC002345678', 'SBI', 'Family joint account'),
(2, 'Emergency Fund', 'bank', 100000.00, 'ACC002345679', 'Axis Bank', 'Emergency savings'),
(2, 'Petty Cash', 'cash', 3000.00, NULL, NULL, 'Daily expenses'),

-- Alex's accounts
(3, 'Freelance Account', 'bank', 75000.00, 'ACC003456789', 'Kotak Mahindra', 'Freelance income'),
(3, 'Investment Fund', 'investment', 200000.00, 'INV003456789', 'Zerodha', 'Stock investments');

-- ===================================================
-- 3. INSERT CATEGORIES
-- ===================================================

INSERT INTO Categories (category_name, category_type, description, icon, color) VALUES
-- Expense Categories
('Food & Dining', 'expense', 'Groceries, restaurants, food delivery', '🍔', '#FF6384'),
('Transportation', 'expense', 'Fuel, public transport, cab fares', '🚗', '#36A2EB'),
('Shopping', 'expense', 'Clothing, electronics, general shopping', '🛍️', '#FFCE56'),
('Entertainment', 'expense', 'Movies, concerts, subscriptions', '🎬', '#4BC0C0'),
('Healthcare', 'expense', 'Medical bills, pharmacy, insurance', '🏥', '#9966FF'),
('Bills & Utilities', 'expense', 'Electricity, water, internet, phone', '💡', '#FF9F40'),
('Education', 'expense', 'Courses, books, tuition', '📚', '#FF6384'),
('Housing', 'expense', 'Rent, maintenance, home repairs', '🏠', '#36A2EB'),
('Personal Care', 'expense', 'Grooming, gym, wellness', '💇', '#FFCE56'),
('Gifts & Donations', 'expense', 'Presents, charity, donations', '🎁', '#4BC0C0'),

-- Income Categories
('Salary', 'income', 'Monthly salary income', '💰', '#28A745'),
('Freelance', 'income', 'Freelance project income', '💼', '#17A2B8'),
('Investment Returns', 'income', 'Dividends, interest, capital gains', '📈', '#20C997'),
('Business Income', 'income', 'Business profits', '🏢', '#28A745'),
('Other Income', 'income', 'Miscellaneous income', '💵', '#6C757D');

-- ===================================================
-- 4. INSERT TAGS
-- ===================================================

INSERT INTO Tags (tag_name, description) VALUES
('essential', 'Necessary expenses'),
('luxury', 'Non-essential purchases'),
('recurring', 'Regular monthly expenses'),
('one-time', 'One-off purchases'),
('work-related', 'Work or business expenses'),
('family', 'Family-related expenses'),
('personal', 'Personal expenses'),
('urgent', 'Urgent or emergency expenses'),
('planned', 'Budgeted expenses'),
('unplanned', 'Unexpected expenses');

-- ===================================================
-- 5. INSERT TRANSACTIONS (Last 3 months)
-- ===================================================

-- John's Transactions
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description) VALUES
-- November 2025
(1, 11, 85000.00, 'income', '2025-11-01', 'Monthly Salary - November'),
(1, 1, 3500.00, 'expense', '2025-11-02', 'Grocery shopping - BigBasket'),
(1, 2, 1200.00, 'expense', '2025-11-03', 'Fuel for car'),
(3, 3, 5000.00, 'expense', '2025-11-05', 'New headphones'),
(2, 1, 850.00, 'expense', '2025-11-06', 'Lunch with colleagues'),
(1, 6, 2500.00, 'expense', '2025-11-07', 'Electricity bill'),
(1, 6, 1800.00, 'expense', '2025-11-07', 'Internet bill'),
(4, 2, 350.00, 'expense', '2025-11-08', 'Uber to office'),
(1, 4, 1500.00, 'expense', '2025-11-10', 'Netflix + Spotify subscriptions'),
(1, 8, 25000.00, 'expense', '2025-11-11', 'Monthly rent'),

-- October 2025
(1, 11, 85000.00, 'income', '2025-10-01', 'Monthly Salary - October'),
(1, 1, 4200.00, 'expense', '2025-10-05', 'Monthly groceries'),
(2, 4, 800.00, 'expense', '2025-10-08', 'Movie tickets + dinner'),
(1, 2, 2500.00, 'expense', '2025-10-10', 'Car servicing'),
(3, 3, 12000.00, 'expense', '2025-10-12', 'New smartphone'),
(1, 8, 25000.00, 'expense', '2025-10-11', 'Monthly rent'),

-- September 2025
(1, 11, 85000.00, 'income', '2025-09-01', 'Monthly Salary - September'),
(1, 5, 3500.00, 'expense', '2025-09-15', 'Doctor consultation + medicines'),
(1, 1, 3800.00, 'expense', '2025-09-18', 'Groceries'),
(1, 8, 25000.00, 'expense', '2025-09-11', 'Monthly rent');

-- Jane's Transactions
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description) VALUES
(5, 11, 95000.00, 'income', '2025-11-01', 'Monthly Salary - November'),
(5, 1, 5000.00, 'expense', '2025-11-03', 'Weekly groceries'),
(7, 9, 2000.00, 'expense', '2025-11-04', 'Salon visit'),
(5, 7, 8000.00, 'expense', '2025-11-10', 'Online course subscription'),
(5, 10, 5000.00, 'expense', '2025-11-15', 'Birthday gift for friend');

-- Alex's Transactions
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description) VALUES
(8, 12, 35000.00, 'income', '2025-11-05', 'Freelance project payment - Client A'),
(8, 12, 28000.00, 'income', '2025-11-18', 'Freelance project payment - Client B'),
(8, 1, 2500.00, 'expense', '2025-11-06', 'Groceries'),
(8, 2, 800.00, 'expense', '2025-11-09', 'Uber rides'),
(9, 13, 12000.00, 'income', '2025-11-20', 'Stock dividend');

-- ===================================================
-- 6. INSERT TRANSACTION_TAGS (Link transactions to tags)
-- ===================================================

INSERT INTO Transaction_Tags (transaction_id, tag_id) VALUES
-- Essential groceries
(2, 1), (2, 9),
(11, 1), (11, 9),
(18, 1),

-- Recurring bills
(6, 3), (6, 1),
(7, 3), (7, 1),
(10, 3), (10, 1),
(15, 3), (15, 1),
(19, 3), (19, 1),

-- Luxury/non-essential
(3, 2), (5, 2),
(14, 2), (14, 10),

-- Work-related
(5, 5), (8, 5),

-- Urgent/emergency
(17, 8), (17, 10);

-- ===================================================
-- 7. INSERT BUDGETS
-- ===================================================

INSERT INTO Budgets (user_id, category_id, amount, period_type, start_date, end_date, alert_threshold) VALUES
-- John's budgets for November 2025
(1, 1, 8000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00),
(1, 2, 3000.00, 'monthly', '2025-11-01', '2025-11-30', 80.00),
(1, 3, 5000.00, 'monthly', '2025-11-01', '2025-11-30', 90.00),
(1, 4, 2000.00, 'monthly', '2025-11-01', '2025-11-30', 75.00),

-- Jane's budgets
(2, 1, 10000.00, 'monthly', '2025-11-01', '2025-11-30', 80.00),
(2, 7, 15000.00, 'quarterly', '2025-10-01', '2025-12-31', 85.00),

-- Alex's budgets
(3, 1, 5000.00, 'monthly', '2025-11-01', '2025-11-30', 80.00);

-- ===================================================
-- 8. INSERT RECURRING_PAYMENTS
-- ===================================================

INSERT INTO Recurring_Payments (user_id, category_id, account_id, payment_name, amount, frequency, start_date, next_payment_date, auto_pay, description) VALUES
-- John's recurring payments
(1, 8, 1, 'Monthly Rent', 25000.00, 'monthly', '2025-01-11', '2025-12-11', TRUE, 'Apartment rent'),
(1, 4, 1, 'Netflix Subscription', 799.00, 'monthly', '2025-01-10', '2025-12-10', TRUE, 'Premium plan'),
(1, 4, 1, 'Spotify Premium', 119.00, 'monthly', '2025-01-15', '2025-12-15', TRUE, 'Individual plan'),
(1, 6, 1, 'Internet Bill', 1800.00, 'monthly', '2025-01-07', '2025-12-07', FALSE, 'ACT Fibernet'),
(1, 6, 1, 'Mobile Recharge', 599.00, 'monthly', '2025-01-20', '2025-12-20', TRUE, 'Jio postpaid'),

-- Jane's recurring payments
(2, 4, 5, 'Amazon Prime', 1499.00, 'yearly', '2025-03-15', '2026-03-15', TRUE, 'Annual subscription'),
(2, 7, 5, 'Coursera Subscription', 3999.00, 'monthly', '2025-09-01', '2025-12-01', TRUE, 'Professional certificate'),

-- Alex's recurring payments
(3, 4, 8, 'Adobe Creative Cloud', 4272.00, 'monthly', '2025-06-01', '2025-12-01', TRUE, 'Photography plan');

-- ===================================================
-- VERIFICATION QUERIES
-- ===================================================

-- Count records in each table
SELECT 'Users' AS TableName, COUNT(*) AS RecordCount FROM Users
UNION ALL
SELECT 'Accounts', COUNT(*) FROM Accounts
UNION ALL
SELECT 'Categories', COUNT(*) FROM Categories
UNION ALL
SELECT 'Transactions', COUNT(*) FROM Transactions
UNION ALL
SELECT 'Tags', COUNT(*) FROM Tags
UNION ALL
SELECT 'Transaction_Tags', COUNT(*) FROM Transaction_Tags
UNION ALL
SELECT 'Budgets', COUNT(*) FROM Budgets
UNION ALL
SELECT 'Recurring_Payments', COUNT(*) FROM Recurring_Payments;

-- Sample query: Get John's account summary
SELECT 
    u.full_name,
    a.account_name,
    a.account_type,
    a.balance,
    a.currency
FROM Users u
JOIN Accounts a ON u.user_id = a.user_id
WHERE u.username = 'john_doe';

-- Sample query: Recent transactions
SELECT 
    t.transaction_date,
    a.account_name,
    c.category_name,
    t.amount,
    t.transaction_type,
    t.description
FROM Transactions t
JOIN Accounts a ON t.account_id = a.account_id
JOIN Categories c ON t.category_id = c.category_id
ORDER BY t.transaction_date DESC
LIMIT 10;

SELECT 'Sample data inserted successfully!' AS Status;
