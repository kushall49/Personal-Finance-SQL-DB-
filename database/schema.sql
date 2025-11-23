-- ===================================================
-- PERSONAL FINANCE & EXPENSE TRACKER
-- MySQL Database Schema (DDL)
-- Version: 1.0
-- Author: Your Name
-- Date: November 22, 2025
-- ===================================================

-- Drop existing database if exists (use with caution in production)
-- DROP DATABASE IF EXISTS finance_tracker;

-- Create database
CREATE DATABASE IF NOT EXISTS finance_tracker
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE finance_tracker;

-- ===================================================
-- TABLE 1: Users
-- Purpose: Store user account information
-- ===================================================

CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    
    -- Constraints
    CONSTRAINT chk_email_format CHECK (email LIKE '%@%.%'),
    CONSTRAINT chk_username_length CHECK (LENGTH(username) >= 3)
) ENGINE=InnoDB;

-- Index for faster user lookups
CREATE INDEX idx_users_email ON Users(email);
CREATE INDEX idx_users_username ON Users(username);

-- ===================================================
-- TABLE 2: Accounts
-- Purpose: Store different financial accounts (bank, cash, cards)
-- ===================================================

CREATE TABLE Accounts (
    account_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    account_name VARCHAR(100) NOT NULL,
    account_type ENUM('bank', 'cash', 'credit_card', 'debit_card', 'digital_wallet', 'investment') NOT NULL,
    balance DECIMAL(15, 2) DEFAULT 0.00,
    currency VARCHAR(3) DEFAULT 'INR',
    account_number VARCHAR(50),
    bank_name VARCHAR(100),
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    
    -- Foreign Key
    CONSTRAINT fk_accounts_user FOREIGN KEY (user_id) 
        REFERENCES Users(user_id) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE,
    
    -- Constraints
    CONSTRAINT chk_balance_positive CHECK (
        account_type != 'credit_card' OR balance <= 0
    ),
    CONSTRAINT chk_account_name_length CHECK (LENGTH(account_name) >= 3)
) ENGINE=InnoDB;

-- Indexes for performance
CREATE INDEX idx_accounts_user ON Accounts(user_id);
CREATE INDEX idx_accounts_type ON Accounts(account_type);
CREATE INDEX idx_accounts_active ON Accounts(is_active);

-- ===================================================
-- TABLE 3: Categories
-- Purpose: Classification of transactions (income/expense types)
-- ===================================================

CREATE TABLE Categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL UNIQUE,
    category_type ENUM('income', 'expense') NOT NULL,
    description TEXT,
    icon VARCHAR(50),
    color VARCHAR(7),
    parent_category_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Self-referencing foreign key for sub-categories
    CONSTRAINT fk_categories_parent FOREIGN KEY (parent_category_id)
        REFERENCES Categories(category_id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    
    -- Constraints
    CONSTRAINT chk_color_format CHECK (color IS NULL OR color REGEXP '^#[0-9A-Fa-f]{6}$')
) ENGINE=InnoDB;

-- Indexes
CREATE INDEX idx_categories_type ON Categories(category_type);
CREATE INDEX idx_categories_parent ON Categories(parent_category_id);

-- ===================================================
-- TABLE 4: Transactions
-- Purpose: Core table storing all financial transactions
-- ===================================================

CREATE TABLE Transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    transaction_type ENUM('income', 'expense', 'transfer') NOT NULL,
    transaction_date DATE NOT NULL,
    description TEXT,
    notes TEXT,
    receipt_path VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Foreign Keys
    CONSTRAINT fk_transactions_account FOREIGN KEY (account_id)
        REFERENCES Accounts(account_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    CONSTRAINT fk_transactions_category FOREIGN KEY (category_id)
        REFERENCES Categories(category_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    
    -- Constraints
    CONSTRAINT chk_amount_positive CHECK (amount > 0),
    CONSTRAINT chk_transaction_date CHECK (transaction_date <= CURDATE())
) ENGINE=InnoDB;

-- Indexes for query optimization
CREATE INDEX idx_transactions_account ON Transactions(account_id);
CREATE INDEX idx_transactions_category ON Transactions(category_id);
CREATE INDEX idx_transactions_date ON Transactions(transaction_date);
CREATE INDEX idx_transactions_type ON Transactions(transaction_type);
CREATE INDEX idx_transactions_date_type ON Transactions(transaction_date, transaction_type);

-- ===================================================
-- TABLE 5: Tags
-- Purpose: Flexible labeling system for transactions
-- ===================================================

CREATE TABLE Tags (
    tag_id INT AUTO_INCREMENT PRIMARY KEY,
    tag_name VARCHAR(30) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Constraints
    CONSTRAINT chk_tag_name_length CHECK (LENGTH(tag_name) >= 2)
) ENGINE=InnoDB;

-- Index
CREATE INDEX idx_tags_name ON Tags(tag_name);

-- ===================================================
-- TABLE 6: Transaction_Tags (Junction Table)
-- Purpose: Many-to-many relationship between Transactions and Tags
-- ===================================================

CREATE TABLE Transaction_Tags (
    transaction_tag_id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_id INT NOT NULL,
    tag_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Foreign Keys
    CONSTRAINT fk_transaction_tags_transaction FOREIGN KEY (transaction_id)
        REFERENCES Transactions(transaction_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    CONSTRAINT fk_transaction_tags_tag FOREIGN KEY (tag_id)
        REFERENCES Tags(tag_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    -- Prevent duplicate tag assignments
    CONSTRAINT unique_transaction_tag UNIQUE (transaction_id, tag_id)
) ENGINE=InnoDB;

-- Indexes
CREATE INDEX idx_transaction_tags_transaction ON Transaction_Tags(transaction_id);
CREATE INDEX idx_transaction_tags_tag ON Transaction_Tags(tag_id);

-- ===================================================
-- TABLE 7: Budgets
-- Purpose: Budget planning and tracking per category
-- ===================================================

CREATE TABLE Budgets (
    budget_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    period_type ENUM('weekly', 'monthly', 'quarterly', 'yearly') NOT NULL DEFAULT 'monthly',
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    alert_threshold DECIMAL(5, 2) DEFAULT 80.00,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Foreign Keys
    CONSTRAINT fk_budgets_user FOREIGN KEY (user_id)
        REFERENCES Users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    CONSTRAINT fk_budgets_category FOREIGN KEY (category_id)
        REFERENCES Categories(category_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    -- Constraints
    CONSTRAINT chk_budget_amount_positive CHECK (amount > 0),
    CONSTRAINT chk_budget_dates CHECK (end_date > start_date),
    CONSTRAINT chk_alert_threshold CHECK (alert_threshold BETWEEN 0 AND 100)
) ENGINE=InnoDB;

-- Indexes
CREATE INDEX idx_budgets_user ON Budgets(user_id);
CREATE INDEX idx_budgets_category ON Budgets(category_id);
CREATE INDEX idx_budgets_dates ON Budgets(start_date, end_date);
CREATE INDEX idx_budgets_active ON Budgets(is_active);

-- ===================================================
-- TABLE 8: Recurring_Payments
-- Purpose: Track subscriptions and regular payments
-- ===================================================

CREATE TABLE Recurring_Payments (
    recurring_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_id INT NOT NULL,
    account_id INT NOT NULL,
    payment_name VARCHAR(100) NOT NULL,
    amount DECIMAL(15, 2) NOT NULL,
    frequency ENUM('daily', 'weekly', 'monthly', 'quarterly', 'yearly') NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE,
    next_payment_date DATE NOT NULL,
    last_payment_date DATE,
    auto_pay BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Foreign Keys
    CONSTRAINT fk_recurring_user FOREIGN KEY (user_id)
        REFERENCES Users(user_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    CONSTRAINT fk_recurring_category FOREIGN KEY (category_id)
        REFERENCES Categories(category_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    
    CONSTRAINT fk_recurring_account FOREIGN KEY (account_id)
        REFERENCES Accounts(account_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    
    -- Constraints
    CONSTRAINT chk_recurring_amount_positive CHECK (amount > 0),
    CONSTRAINT chk_recurring_dates CHECK (end_date IS NULL OR end_date > start_date),
    CONSTRAINT chk_next_payment CHECK (next_payment_date >= start_date)
) ENGINE=InnoDB;

-- Indexes
CREATE INDEX idx_recurring_user ON Recurring_Payments(user_id);
CREATE INDEX idx_recurring_category ON Recurring_Payments(category_id);
CREATE INDEX idx_recurring_account ON Recurring_Payments(account_id);
CREATE INDEX idx_recurring_next_payment ON Recurring_Payments(next_payment_date);
CREATE INDEX idx_recurring_active ON Recurring_Payments(is_active);

-- ===================================================
-- SUMMARY OF TABLES
-- ===================================================
-- 1. Users - User accounts
-- 2. Accounts - Financial accounts (bank, cash, cards)
-- 3. Categories - Transaction categories
-- 4. Transactions - All financial transactions
-- 5. Tags - Flexible transaction labels
-- 6. Transaction_Tags - Junction table (Transactions ↔ Tags)
-- 7. Budgets - Budget planning
-- 8. Recurring_Payments - Subscription/recurring bill tracking
-- ===================================================

-- Display table creation summary
SELECT 'Database schema created successfully!' AS Status;
SELECT TABLE_NAME, TABLE_ROWS, CREATE_TIME 
FROM information_schema.TABLES 
WHERE TABLE_SCHEMA = 'finance_tracker'
ORDER BY TABLE_NAME;
