-- ============================================================
-- Personal Finance & Expense Tracker - Enhanced Database Schema
-- Teacher-Student Role-Based System with Admin Management
-- MySQL 8.0+ Compatible
-- ============================================================

-- Drop existing database and create fresh
DROP DATABASE IF EXISTS finance_tracker_admin;
CREATE DATABASE finance_tracker_admin CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE finance_tracker_admin;

-- ============================================================
-- 1. USERS TABLE (Students + Admin/Teacher)
-- ============================================================

CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,  -- bcrypt hashed password
    full_name VARCHAR(100),
    phone VARCHAR(15),
    role ENUM('admin', 'user') DEFAULT 'user',  -- Admin = Teacher, User = Student
    is_active BOOLEAN DEFAULT TRUE,
    created_by INT NULL,  -- Reference to admin who created this user
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    
    INDEX idx_role (role),
    INDEX idx_email (email),
    INDEX idx_active (is_active),
    FOREIGN KEY (created_by) REFERENCES Users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- ============================================================
-- 2. ACCOUNTS TABLE (Exam Sheets)
-- Each user can have multiple accounts
-- ============================================================

CREATE TABLE Accounts (
    account_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    account_name VARCHAR(100) NOT NULL,
    account_type ENUM('bank', 'cash', 'credit_card', 'debit_card', 'digital_wallet', 'investment') NOT NULL,
    balance DECIMAL(12,2) DEFAULT 0.00,
    currency VARCHAR(3) DEFAULT 'INR',
    account_number VARCHAR(50),
    bank_name VARCHAR(100),
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_user_id (user_id),
    INDEX idx_account_type (account_type),
    INDEX idx_active (is_active),
    
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE,
    
    CONSTRAINT chk_balance_credit_card CHECK (
        account_type != 'credit_card' OR balance <= 0
    )
) ENGINE=InnoDB;

-- ============================================================
-- 3. CATEGORIES TABLE (Subjects)
-- Managed by Admin only, visible to all users
-- ============================================================

CREATE TABLE Categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) UNIQUE NOT NULL,
    category_type ENUM('income', 'expense') NOT NULL,
    parent_category_id INT NULL,  -- For subcategories
    description TEXT,
    icon VARCHAR(10),  -- Emoji or icon identifier
    color VARCHAR(7),  -- Hex color code
    is_system_default BOOLEAN DEFAULT FALSE,  -- Cannot be deleted if true
    created_by INT,  -- Admin who created this category
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_category_type (category_type),
    INDEX idx_parent (parent_category_id),
    
    FOREIGN KEY (parent_category_id) REFERENCES Categories(category_id) ON DELETE SET NULL,
    FOREIGN KEY (created_by) REFERENCES Users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- ============================================================
-- 4. TRANSACTIONS TABLE (Student Submissions)
-- Records all financial transactions
-- ============================================================

CREATE TABLE Transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK (amount > 0),
    transaction_type ENUM('income', 'expense', 'transfer') NOT NULL,
    transaction_date DATE NOT NULL,
    description VARCHAR(500),
    notes TEXT,
    receipt_path VARCHAR(255),  -- Path to uploaded receipt image
    is_recurring BOOLEAN DEFAULT FALSE,
    recurring_id INT NULL,  -- Link to recurring payment if applicable
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_account_id (account_id),
    INDEX idx_category_id (category_id),
    INDEX idx_transaction_date (transaction_date),
    INDEX idx_transaction_type (transaction_type),
    INDEX idx_created_at (created_at),
    
    FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE RESTRICT,
    
    CONSTRAINT chk_future_date CHECK (transaction_date <= CURDATE())
) ENGINE=InnoDB;

-- ============================================================
-- 5. TAGS TABLE
-- For flexible categorization
-- ============================================================

CREATE TABLE Tags (
    tag_id INT AUTO_INCREMENT PRIMARY KEY,
    tag_name VARCHAR(50) UNIQUE NOT NULL,
    tag_color VARCHAR(7),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ============================================================
-- 6. TRANSACTION_TAGS TABLE (Many-to-Many Relationship)
-- ============================================================

CREATE TABLE Transaction_Tags (
    transaction_id INT NOT NULL,
    tag_id INT NOT NULL,
    PRIMARY KEY (transaction_id, tag_id),
    
    FOREIGN KEY (transaction_id) REFERENCES Transactions(transaction_id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES Tags(tag_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ============================================================
-- 7. BUDGETS TABLE
-- Admin can set budgets for users, users can set own budgets within limits
-- ============================================================

CREATE TABLE Budgets (
    budget_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT NOT NULL,
    account_id INT NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK (amount > 0),
    period_type ENUM('daily', 'weekly', 'monthly', 'yearly') NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    alert_threshold DECIMAL(5,2) DEFAULT 85.00 CHECK (alert_threshold BETWEEN 0 AND 100),
    max_limit DECIMAL(12,2) NULL,  -- Admin-set maximum (NULL = no limit)
    set_by INT,  -- Admin who set this budget
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_category_id (category_id),
    INDEX idx_account_id (account_id),
    INDEX idx_dates (start_date, end_date),
    INDEX idx_active (is_active),
    
    FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE CASCADE,
    FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE,
    FOREIGN KEY (set_by) REFERENCES Users(user_id) ON DELETE SET NULL,
    
    CONSTRAINT chk_date_range CHECK (end_date >= start_date)
) ENGINE=InnoDB;

-- ============================================================
-- 8. RECURRING_PAYMENTS TABLE
-- ============================================================

CREATE TABLE Recurring_Payments (
    recurring_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT NOT NULL,
    account_id INT NOT NULL,
    payment_name VARCHAR(100) NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK (amount > 0),
    frequency ENUM('daily', 'weekly', 'monthly', 'yearly') NOT NULL,
    start_date DATE NOT NULL,
    next_payment_date DATE NOT NULL,
    end_date DATE NULL,
    auto_pay BOOLEAN DEFAULT FALSE,
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_next_payment (next_payment_date),
    INDEX idx_active (is_active),
    
    FOREIGN KEY (category_id) REFERENCES Categories(category_id) ON DELETE RESTRICT,
    FOREIGN KEY (account_id) REFERENCES Accounts(account_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ============================================================
-- 9. BUDGET_ALERTS TABLE
-- Auto-generated when budget threshold exceeded
-- ============================================================

CREATE TABLE Budget_Alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    budget_id INT NOT NULL,
    alert_type ENUM('WARNING', 'EXCEEDED', 'INFO') NOT NULL,
    message TEXT NOT NULL,
    percentage_used DECIMAL(5,2),
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_budget_id (budget_id),
    INDEX idx_is_read (is_read),
    INDEX idx_created_at (created_at),
    
    FOREIGN KEY (budget_id) REFERENCES Budgets(budget_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ============================================================
-- 10. ADMIN_AUDIT_LOG TABLE
-- Tracks all admin actions for security
-- ============================================================

CREATE TABLE Admin_Audit_Log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    admin_id INT NOT NULL,
    action VARCHAR(100) NOT NULL,  -- e.g., 'CREATE_USER', 'DELETE_TRANSACTION'
    target_table VARCHAR(50),
    target_id INT,
    old_value JSON,
    new_value JSON,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_admin_id (admin_id),
    INDEX idx_action (action),
    INDEX idx_created_at (created_at),
    
    FOREIGN KEY (admin_id) REFERENCES Users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ============================================================
-- 11. USER_SESSIONS TABLE
-- Track active sessions (JWT tokens)
-- ============================================================

CREATE TABLE User_Sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    token_hash VARCHAR(255) NOT NULL,  -- Hashed JWT token
    ip_address VARCHAR(45),
    user_agent TEXT,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_user_id (user_id),
    INDEX idx_token_hash (token_hash),
    INDEX idx_expires_at (expires_at),
    
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ============================================================
-- SEED DATA - Admin and Demo Users
-- ============================================================

-- Insert Admin (Teacher)
INSERT INTO Users (username, email, password_hash, full_name, role, is_active)
VALUES 
('admin', 'admin@finance.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG', 'System Administrator', 'admin', TRUE),
-- Password: admin123 (hashed with bcrypt)

('teacher_john', 'john.teacher@finance.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG', 'John Teacher', 'admin', TRUE);
-- Password: teacher123

-- Insert Users (Students) - created by admin
INSERT INTO Users (username, email, password_hash, full_name, phone, role, created_by, is_active)
VALUES 
('john_doe', 'john.doe@student.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG', 'John Doe', '9876543210', 'user', 1, TRUE),
-- Password: student123

('jane_smith', 'jane.smith@student.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG', 'Jane Smith', '9876543211', 'user', 1, TRUE),

('alex_johnson', 'alex.johnson@student.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5ztP.dRR0FaYG', 'Alex Johnson', '9876543212', 'user', 1, TRUE);

-- Insert Accounts (Exam Sheets)
INSERT INTO Accounts (user_id, account_name, account_type, balance, currency, bank_name, account_number)
VALUES 
-- John's accounts
(3, 'Primary Savings', 'bank', 125000.00, 'INR', 'HDFC Bank', '1234567890'),
(3, 'Cash Wallet', 'cash', 5000.00, 'INR', NULL, NULL),
(3, 'ICICI Credit Card', 'credit_card', -5000.00, 'INR', 'ICICI Bank', '4532********1234'),

-- Jane's accounts
(4, 'SBI Savings', 'bank', 85000.00, 'INR', 'SBI Bank', '9876543210'),
(4, 'Paytm Wallet', 'digital_wallet', 2500.00, 'INR', NULL, NULL),

-- Alex's accounts
(5, 'Axis Bank Account', 'bank', 65000.00, 'INR', 'Axis Bank', '5432167890'),
(5, 'Cash', 'cash', 3000.00, 'INR', NULL, NULL);

-- Insert Categories (Subjects) - Created by Admin
INSERT INTO Categories (category_name, category_type, description, icon, color, is_system_default, created_by)
VALUES 
('Salary', 'income', 'Monthly salary income', '💰', '#28A745', TRUE, 1),
('Freelance', 'income', 'Freelance project income', '💼', '#28A745', TRUE, 1),
('Investment Returns', 'income', 'Dividend and capital gains', '📈', '#28A745', TRUE, 1),

('Food & Dining', 'expense', 'Groceries, restaurants, food delivery', '🍔', '#FF6384', TRUE, 1),
('Transport', 'expense', 'Fuel, public transport, ride sharing', '🚗', '#36A2EB', TRUE, 1),
('Housing', 'expense', 'Rent, mortgage, property tax', '🏠', '#FFCE56', TRUE, 1),
('Utilities', 'expense', 'Electricity, water, gas, internet', '💡', '#4BC0C0', TRUE, 1),
('Entertainment', 'expense', 'Movies, subscriptions, hobbies', '🎬', '#9966FF', TRUE, 1),
('Healthcare', 'expense', 'Medical bills, insurance, pharmacy', '🏥', '#FF9F40', TRUE, 1),
('Education', 'expense', 'Tuition, books, courses', '📚', '#FF6384', TRUE, 1),
('Shopping', 'expense', 'Clothing, electronics, general shopping', '🛒', '#36A2EB', TRUE, 1),
('Travel', 'expense', 'Vacation, flight tickets, hotels', '✈️', '#FFCE56', TRUE, 1),
('Personal Care', 'expense', 'Salon, spa, grooming', '💅', '#4BC0C0', TRUE, 1),
('Insurance', 'expense', 'Health, life, vehicle insurance', '🛡️', '#9966FF', TRUE, 1),
('Investments', 'expense', 'Stocks, mutual funds, gold', '💎', '#FF9F40', TRUE, 1);

-- Insert Transactions (Student Submissions)
INSERT INTO Transactions (account_id, category_id, amount, transaction_type, transaction_date, description)
VALUES 
-- John's transactions
(1, 1, 85000.00, 'income', '2025-11-01', 'Monthly Salary - November 2025'),
(1, 6, 25000.00, 'expense', '2025-11-01', 'Monthly Rent Payment'),
(1, 4, 1500.00, 'expense', '2025-11-15', 'Dinner at restaurant with friends'),
(1, 4, 2500.00, 'expense', '2025-11-10', 'Weekly grocery shopping - BigBasket'),
(1, 5, 1200.00, 'expense', '2025-11-12', 'Petrol refill'),
(1, 7, 1800.00, 'expense', '2025-11-05', 'Electricity bill - November'),
(1, 8, 799.00, 'expense', '2025-11-10', 'Netflix subscription renewal'),
(1, 9, 1200.00, 'expense', '2025-11-08', 'Doctor consultation fee'),

-- Jane's transactions
(4, 1, 75000.00, 'income', '2025-11-01', 'Monthly Salary'),
(4, 6, 20000.00, 'expense', '2025-11-01', 'Rent Payment'),
(4, 4, 3500.00, 'expense', '2025-11-12', 'Grocery shopping for month'),
(4, 5, 800.00, 'expense', '2025-11-14', 'Auto fare for week'),

-- Alex's transactions
(6, 2, 15000.00, 'income', '2025-11-05', 'Freelance project payment'),
(6, 6, 18000.00, 'expense', '2025-11-01', 'Monthly rent'),
(6, 10, 5000.00, 'expense', '2025-11-08', 'Online course purchase'),
(6, 4, 2000.00, 'expense', '2025-11-10', 'Groceries');

-- Insert Tags
INSERT INTO Tags (tag_name, tag_color)
VALUES 
('essential', '#28A745'),
('luxury', '#FF6384'),
('urgent', '#DC3545'),
('planned', '#17A2B8'),
('unplanned', '#FFC107'),
('recurring', '#6C757D'),
('one-time', '#007BFF'),
('work-related', '#6610F2'),
('personal', '#FD7E14'),
('family', '#20C997');

-- Link transactions to tags
INSERT INTO Transaction_Tags (transaction_id, tag_id)
VALUES 
(2, 1),  -- Rent: essential
(2, 6),  -- Rent: recurring
(3, 2),  -- Restaurant: luxury
(4, 1),  -- Groceries: essential
(4, 4),  -- Groceries: planned
(7, 6),  -- Netflix: recurring
(8, 1),  -- Doctor: essential
(8, 5);  -- Doctor: unplanned

-- Insert Budgets (Set by Admin for Users)
INSERT INTO Budgets (category_id, account_id, amount, period_type, start_date, end_date, alert_threshold, max_limit, set_by)
VALUES 
-- John's budgets
(4, 1, 8000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00, 10000.00, 1),  -- Food budget
(5, 1, 3000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00, 5000.00, 1),   -- Transport budget
(8, 1, 2000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00, 3000.00, 1),   -- Entertainment budget

-- Jane's budgets
(4, 4, 6000.00, 'monthly', '2025-11-01', '2025-11-30', 80.00, 8000.00, 1),
(5, 4, 2000.00, 'monthly', '2025-11-01', '2025-11-30', 80.00, 3000.00, 1),

-- Alex's budgets
(4, 6, 5000.00, 'monthly', '2025-11-01', '2025-11-30', 85.00, 7000.00, 1),
(10, 6, 8000.00, 'monthly', '2025-11-01', '2025-11-30', 90.00, 10000.00, 1);  -- Education budget

-- Insert Recurring Payments
INSERT INTO Recurring_Payments (category_id, account_id, payment_name, amount, frequency, start_date, next_payment_date, auto_pay, is_active)
VALUES 
-- John's recurring payments
(8, 1, 'Netflix Subscription', 799.00, 'monthly', '2025-01-10', '2025-12-10', TRUE, TRUE),
(8, 1, 'Amazon Prime', 1499.00, 'monthly', '2025-01-25', '2025-12-25', TRUE, TRUE),
(7, 1, 'Internet Bill', 999.00, 'monthly', '2025-01-01', '2025-12-01', TRUE, TRUE),
(9, 1, 'Health Insurance', 2500.00, 'monthly', '2025-01-15', '2025-12-15', FALSE, TRUE),

-- Jane's recurring payments
(7, 4, 'Electricity Bill', 1200.00, 'monthly', '2025-01-05', '2025-12-05', FALSE, TRUE),
(8, 4, 'Spotify Premium', 119.00, 'monthly', '2025-01-10', '2025-12-10', TRUE, TRUE),

-- Alex's recurring payments
(10, 6, 'Coursera Subscription', 499.00, 'monthly', '2025-01-15', '2025-12-15', TRUE, TRUE);

-- ============================================================
-- CREATE VIEWS FOR COMMON QUERIES
-- ============================================================

-- View: User Transaction Summary
CREATE OR REPLACE VIEW vw_user_transaction_summary AS
SELECT 
    u.user_id,
    u.username,
    u.full_name,
    u.role,
    COUNT(DISTINCT a.account_id) AS total_accounts,
    COUNT(t.transaction_id) AS total_transactions,
    COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) AS total_income,
    COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) AS total_expenses,
    COALESCE(SUM(CASE WHEN t.transaction_type = 'income' THEN t.amount ELSE 0 END), 0) - 
    COALESCE(SUM(CASE WHEN t.transaction_type = 'expense' THEN t.amount ELSE 0 END), 0) AS net_savings
FROM Users u
LEFT JOIN Accounts a ON u.user_id = a.user_id
LEFT JOIN Transactions t ON a.account_id = t.account_id
WHERE u.role = 'user'
GROUP BY u.user_id, u.username, u.full_name, u.role;

-- View: Admin Dashboard Statistics
CREATE OR REPLACE VIEW vw_admin_dashboard_stats AS
SELECT 
    (SELECT COUNT(*) FROM Users WHERE role = 'user' AND is_active = TRUE) AS active_users,
    (SELECT COUNT(*) FROM Users WHERE role = 'admin') AS admin_count,
    (SELECT COUNT(*) FROM Transactions) AS total_transactions,
    (SELECT COUNT(*) FROM Categories) AS total_categories,
    (SELECT COALESCE(SUM(balance), 0) FROM Accounts WHERE is_active = TRUE) AS total_balance_all_users,
    (SELECT COUNT(*) FROM Budgets WHERE is_active = TRUE) AS active_budgets,
    (SELECT COUNT(*) FROM Budget_Alerts WHERE is_read = FALSE) AS unread_alerts;

-- ============================================================
-- GRANT PERMISSIONS (for application user)
-- ============================================================

-- Create application database user (run separately as root)
-- CREATE USER 'finance_app'@'localhost' IDENTIFIED BY 'secure_password_here';
-- GRANT SELECT, INSERT, UPDATE, DELETE ON finance_tracker_admin.* TO 'finance_app'@'localhost';
-- FLUSH PRIVILEGES;

-- ============================================================
-- END OF SCHEMA
-- ============================================================

-- Verify installation
SELECT '✓ Database schema created successfully!' AS Status;
SELECT * FROM vw_admin_dashboard_stats;
