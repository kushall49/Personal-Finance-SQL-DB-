# Entity-Relationship (ER) Diagram Documentation
**Personal Finance & Expense Tracker Database**

---

## 📊 Overview

This document provides a comprehensive explanation of the database structure, entities, relationships, and a guide for creating the ER diagram in Draw.io.

---

## 🏗️ Database Entities

### **1. Users**
**Purpose**: Store user account information and credentials

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| user_id | INT | Primary Key | AUTO_INCREMENT, PK |
| username | VARCHAR(50) | Unique username | NOT NULL, UNIQUE |
| email | VARCHAR(100) | User email address | NOT NULL, UNIQUE |
| password_hash | VARCHAR(255) | Hashed password | NOT NULL |
| full_name | VARCHAR(100) | User's full name | NOT NULL |
| phone | VARCHAR(15) | Contact number | Optional |
| created_at | TIMESTAMP | Account creation date | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | Last update timestamp | AUTO UPDATE |
| is_active | BOOLEAN | Account status | DEFAULT TRUE |

**Business Rules**:
- Username must be at least 3 characters
- Email must be valid format (contains @)
- Each user can have multiple accounts
- Each user can create multiple budgets

---

### **2. Accounts**
**Purpose**: Store different financial accounts (bank, cash, credit cards, wallets)

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| account_id | INT | Primary Key | AUTO_INCREMENT, PK |
| user_id | INT | Foreign Key to Users | NOT NULL, FK |
| account_name | VARCHAR(100) | Name of account | NOT NULL |
| account_type | ENUM | Type of account | bank/cash/credit_card/debit_card/digital_wallet/investment |
| balance | DECIMAL(15,2) | Current balance | DEFAULT 0.00 |
| currency | VARCHAR(3) | Currency code | DEFAULT 'INR' |
| account_number | VARCHAR(50) | Account/card number | Optional |
| bank_name | VARCHAR(100) | Bank/institution name | Optional |
| description | TEXT | Account description | Optional |
| created_at | TIMESTAMP | Creation date | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | Last update | AUTO UPDATE |
| is_active | BOOLEAN | Account status | DEFAULT TRUE |

**Business Rules**:
- Each user can have multiple accounts
- Credit card balance is typically negative (representing debt)
- Account balance is automatically updated by triggers
- Minimum account name length: 3 characters

---

### **3. Categories**
**Purpose**: Classification of transactions into income and expense types

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| category_id | INT | Primary Key | AUTO_INCREMENT, PK |
| category_name | VARCHAR(50) | Category name | NOT NULL, UNIQUE |
| category_type | ENUM | Income or Expense | income/expense |
| description | TEXT | Category description | Optional |
| icon | VARCHAR(50) | Emoji or icon | Optional |
| color | VARCHAR(7) | Hex color code | Optional |
| parent_category_id | INT | Parent category (for sub-categories) | Optional, FK |
| created_at | TIMESTAMP | Creation date | DEFAULT CURRENT_TIMESTAMP |

**Business Rules**:
- Categories can have sub-categories (hierarchical)
- Each category is either income or expense type
- Categories cannot be deleted if transactions exist (RESTRICT)
- Color must be valid hex format (#RRGGBB)

---

### **4. Transactions**
**Purpose**: Core table storing all financial transactions

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| transaction_id | INT | Primary Key | AUTO_INCREMENT, PK |
| account_id | INT | Foreign Key to Accounts | NOT NULL, FK |
| category_id | INT | Foreign Key to Categories | NOT NULL, FK |
| amount | DECIMAL(15,2) | Transaction amount | NOT NULL, > 0 |
| transaction_type | ENUM | Type of transaction | income/expense/transfer |
| transaction_date | DATE | Date of transaction | NOT NULL, <= TODAY |
| description | TEXT | Transaction description | Optional |
| notes | TEXT | Additional notes | Optional |
| receipt_path | VARCHAR(255) | Path to receipt image | Optional |
| created_at | TIMESTAMP | Record creation time | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | Last update time | AUTO UPDATE |

**Business Rules**:
- Amount must be positive (type determines debit/credit)
- Transaction date cannot be in the future
- Deleting a transaction reverses balance changes
- Each transaction belongs to exactly one account and one category
- Transactions can have multiple tags (M:N relationship)

---

### **5. Tags**
**Purpose**: Flexible labeling system for categorizing transactions

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| tag_id | INT | Primary Key | AUTO_INCREMENT, PK |
| tag_name | VARCHAR(30) | Tag name | NOT NULL, UNIQUE |
| description | TEXT | Tag description | Optional |
| created_at | TIMESTAMP | Creation date | DEFAULT CURRENT_TIMESTAMP |

**Business Rules**:
- Tag names must be unique
- Minimum tag name length: 2 characters
- Tags can be reused across multiple transactions
- Examples: essential, luxury, work-related, urgent

---

### **6. Transaction_Tags (Junction Table)**
**Purpose**: Many-to-many relationship between Transactions and Tags

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| transaction_tag_id | INT | Primary Key | AUTO_INCREMENT, PK |
| transaction_id | INT | Foreign Key to Transactions | NOT NULL, FK |
| tag_id | INT | Foreign Key to Tags | NOT NULL, FK |
| created_at | TIMESTAMP | Link creation date | DEFAULT CURRENT_TIMESTAMP |

**Business Rules**:
- One transaction can have multiple tags
- One tag can be applied to multiple transactions
- Unique constraint prevents duplicate tagging
- Cascading delete: removing transaction removes all its tag links

---

### **7. Budgets**
**Purpose**: Budget planning and spending limits per category

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| budget_id | INT | Primary Key | AUTO_INCREMENT, PK |
| user_id | INT | Foreign Key to Users | NOT NULL, FK |
| category_id | INT | Foreign Key to Categories | NOT NULL, FK |
| amount | DECIMAL(15,2) | Budget limit | NOT NULL, > 0 |
| period_type | ENUM | Budget period | weekly/monthly/quarterly/yearly |
| start_date | DATE | Budget start date | NOT NULL |
| end_date | DATE | Budget end date | NOT NULL |
| alert_threshold | DECIMAL(5,2) | Alert percentage | DEFAULT 80.00 |
| is_active | BOOLEAN | Budget status | DEFAULT TRUE |
| created_at | TIMESTAMP | Creation date | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | Last update | AUTO UPDATE |

**Business Rules**:
- Budget amount must be positive
- End date must be after start date
- Alert threshold: 0-100% (triggers warning)
- Each user can have multiple budgets
- Each budget is for one category

---

### **8. Recurring_Payments**
**Purpose**: Track subscriptions and regular payments

| Attribute | Type | Description | Constraints |
|-----------|------|-------------|-------------|
| recurring_id | INT | Primary Key | AUTO_INCREMENT, PK |
| user_id | INT | Foreign Key to Users | NOT NULL, FK |
| category_id | INT | Foreign Key to Categories | NOT NULL, FK |
| account_id | INT | Foreign Key to Accounts | NOT NULL, FK |
| payment_name | VARCHAR(100) | Payment name | NOT NULL |
| amount | DECIMAL(15,2) | Payment amount | NOT NULL, > 0 |
| frequency | ENUM | Payment frequency | daily/weekly/monthly/quarterly/yearly |
| start_date | DATE | First payment date | NOT NULL |
| end_date | DATE | Last payment date | Optional |
| next_payment_date | DATE | Next due date | NOT NULL |
| last_payment_date | DATE | Previous payment date | Optional |
| auto_pay | BOOLEAN | Auto-payment enabled | DEFAULT FALSE |
| is_active | BOOLEAN | Payment status | DEFAULT TRUE |
| description | TEXT | Payment description | Optional |
| created_at | TIMESTAMP | Creation date | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | Last update | AUTO UPDATE |

**Business Rules**:
- Amount must be positive
- Next payment date >= start date
- If end_date provided, must be after start_date
- Used for subscriptions, rent, EMIs, etc.

---

## 🔗 Relationships Between Entities

### **1. Users → Accounts (1:N)**
- **Type**: One-to-Many
- **Description**: One user can have multiple accounts
- **Cardinality**: 1 user → 0 or many accounts
- **Foreign Key**: Accounts.user_id → Users.user_id
- **Delete Rule**: CASCADE (deleting user deletes all their accounts)

### **2. Accounts → Transactions (1:N)**
- **Type**: One-to-Many
- **Description**: One account can have many transactions
- **Cardinality**: 1 account → 0 or many transactions
- **Foreign Key**: Transactions.account_id → Accounts.account_id
- **Delete Rule**: CASCADE (deleting account deletes all its transactions)

### **3. Categories → Transactions (1:N)**
- **Type**: One-to-Many
- **Description**: One category can be used for many transactions
- **Cardinality**: 1 category → 0 or many transactions
- **Foreign Key**: Transactions.category_id → Categories.category_id
- **Delete Rule**: RESTRICT (cannot delete category with existing transactions)

### **4. Transactions ↔ Tags (M:N via Transaction_Tags)**
- **Type**: Many-to-Many
- **Description**: One transaction can have multiple tags, one tag can be on multiple transactions
- **Cardinality**: Many transactions ↔ Many tags
- **Junction Table**: Transaction_Tags
- **Foreign Keys**:
  - Transaction_Tags.transaction_id → Transactions.transaction_id
  - Transaction_Tags.tag_id → Tags.tag_id
- **Delete Rule**: CASCADE (deleting transaction/tag removes junction records)

### **5. Users → Budgets (1:N)**
- **Type**: One-to-Many
- **Description**: One user can create multiple budgets
- **Cardinality**: 1 user → 0 or many budgets
- **Foreign Key**: Budgets.user_id → Users.user_id
- **Delete Rule**: CASCADE

### **6. Categories → Budgets (1:N)**
- **Type**: One-to-Many
- **Description**: One category can have multiple budgets (different time periods)
- **Cardinality**: 1 category → 0 or many budgets
- **Foreign Key**: Budgets.category_id → Categories.category_id
- **Delete Rule**: CASCADE

### **7. Users → Recurring_Payments (1:N)**
- **Type**: One-to-Many
- **Description**: One user can have multiple recurring payments
- **Cardinality**: 1 user → 0 or many recurring payments
- **Foreign Key**: Recurring_Payments.user_id → Users.user_id
- **Delete Rule**: CASCADE

### **8. Categories → Recurring_Payments (1:N)**
- **Type**: One-to-Many
- **Description**: One category can have multiple recurring payments
- **Cardinality**: 1 category → 0 or many recurring payments
- **Foreign Key**: Recurring_Payments.category_id → Categories.category_id
- **Delete Rule**: RESTRICT

### **9. Accounts → Recurring_Payments (1:N)**
- **Type**: One-to-Many
- **Description**: One account can have multiple recurring payments
- **Cardinality**: 1 account → 0 or many recurring payments
- **Foreign Key**: Recurring_Payments.account_id → Accounts.account_id
- **Delete Rule**: CASCADE

### **10. Categories → Categories (Self-Referencing 1:N)**
- **Type**: One-to-Many (Hierarchical)
- **Description**: Categories can have sub-categories
- **Cardinality**: 1 parent category → 0 or many child categories
- **Foreign Key**: Categories.parent_category_id → Categories.category_id
- **Delete Rule**: SET NULL

---

## 📐 ER Diagram (Crow's Foot Notation)

### **Text-Based ER Diagram**

```
┌──────────────┐
│    Users     │
├──────────────┤
│ PK user_id   │
│    username  │
│    email     │
│    password  │
│    full_name │
└──────┬───────┘
       │ 1
       │
       │ N
       ├─────────────────────────────────────────┐
       │                                         │
       │                                         │
┌──────▼───────┐         ┌──────────────┐      │
│   Accounts   │         │   Budgets    │      │
├──────────────┤         ├──────────────┤      │
│ PK account_id│         │ PK budget_id │      │
│ FK user_id   │         │ FK user_id   │      │
│ account_name │         │ FK category_id│     │
│ account_type │         │    amount    │      │
│    balance   │         │  start_date  │      │
└──────┬───────┘         └──────┬───────┘      │
       │ 1                      │               │
       │                        │               │
       │ N                      │ N             │
       │                  ┌─────▼──────┐        │
       │                  │ Categories │        │
       │                  ├────────────┤        │
       │                  │ PK category_id│     │
       │                  │ category_name │     │
       │                  │ category_type │     │
       │                  │ FK parent_id  │─┐   │
       │                  └─────┬─────────┘ │   │
       │                        │ 1         │   │
       │                        │ self-ref  │   │
       │                        │ N         │   │
       │                        └───────────┘   │
       │                        │               │
       │                        │ N             │
┌──────▼───────────┐            │               │
│  Transactions    │◄───────────┘               │
├──────────────────┤                            │
│ PK transaction_id│                            │
│ FK account_id    │                            │
│ FK category_id   │                            │
│     amount       │                            │
│ transaction_type │                            │
│ transaction_date │                            │
└──────┬───────────┘                            │
       │ N                                      │
       │                                        │
       │                                        │
┌──────▼───────────┐                            │
│ Transaction_Tags │                            │
│  (Junction)      │                            │
├──────────────────┤                            │
│ PK trans_tag_id  │                            │
│ FK transaction_id│                            │
│ FK tag_id        │                            │
└──────┬───────────┘                            │
       │ N                                      │
       │                                        │
       │ 1                                      │
┌──────▼───────┐                                │
│    Tags      │                                │
├──────────────┤                                │
│ PK tag_id    │                                │
│   tag_name   │                                │
└──────────────┘                                │
                                                │
┌──────────────────────┐                        │
│ Recurring_Payments   │◄───────────────────────┘
├──────────────────────┤
│ PK recurring_id      │
│ FK user_id           │
│ FK category_id       │
│ FK account_id        │
│    payment_name      │
│    amount            │
│    frequency         │
│    next_payment_date │
└──────────────────────┘
```

---

## 🎨 Draw.io Visual Guide

### **Step-by-Step Instructions to Create ER Diagram in Draw.io**

#### **1. Open Draw.io**
- Go to https://app.diagrams.net/
- Choose "Blank Diagram"
- Select "Entity Relation" template

#### **2. Create Entity Boxes**

For each entity (Users, Accounts, Categories, etc.):

**Visual Structure:**
```
┌─────────────────────┐
│     ENTITY_NAME     │  ← Header (Fill: Light Blue #E3F2FD)
├─────────────────────┤
│ PK attribute_name   │  ← Primary Key (Bold, 🔑 icon)
│ FK attribute_name   │  ← Foreign Key (Italic, 🔗 icon)
│    attribute_name   │  ← Regular attributes
│    attribute_name   │
└─────────────────────┘
```

**Styling:**
- **Header**: Bold, centered, background color #E3F2FD (light blue)
- **PK**: Bold text with 🔑 emoji
- **FK**: Italic text with 🔗 emoji
- **Border**: 2px solid black
- **Font**: Arial, 11pt

#### **3. Add Relationships (Crow's Foot Notation)**

**One-to-Many Relationship**
```
Entity A ────────< Entity B
   (1)              (N)
```

**Draw.io Settings:**
- Line style: Straight or orthogonal
- Start marker: None (or small circle)
- End marker: Crow's foot (looks like ─<)
- Label relationship on the line

**Many-to-Many Relationship**
```
Entity A >────────< Junction Table >────────< Entity B
   (N)                                           (N)
```

#### **4. Color Coding**

| Entity Type | Color | Hex Code |
|-------------|-------|----------|
| User-related | Light Blue | #E3F2FD |
| Financial (Accounts, Transactions) | Light Green | #E8F5E9 |
| Classification (Categories, Tags) | Light Yellow | #FFF9C4 |
| Planning (Budgets, Recurring) | Light Orange | #FFE0B2 |
| Junction Tables | Light Gray | #F5F5F5 |

#### **5. Layout Arrangement**

**Recommended Layout:**

```
┌─────────────────────────────────────────────────┐
│                                                 │
│  ┌─────────┐                                   │
│  │  Users  │                                   │
│  └────┬────┘                                   │
│       │                                         │
│  ┌────┴─────┬──────────┬───────────┐          │
│  │          │          │           │          │
│  ▼          ▼          ▼           ▼          │
│┌──────┐┌────────┐┌────────┐┌──────────────┐  │
││Accounts││Budgets││Recurring││...           │  │
│└──┬───┘└────┬───┘└────────┘└──────────────┘  │
│   │         │                                 │
│   │    ┌────▼──────┐                         │
│   │    │Categories │                         │
│   │    └────┬──────┘                         │
│   │         │                                 │
│   └────┬────┘                                 │
│        │                                      │
│   ┌────▼────────┐                            │
│   │Transactions │                            │
│   └────┬────────┘                            │
│        │                                      │
│   ┌────▼────────────┐                        │
│   │Transaction_Tags │                        │
│   └────┬────────────┘                        │
│        │                                      │
│   ┌────▼────┐                                │
│   │  Tags   │                                │
│   └─────────┘                                │
│                                               │
└───────────────────────────────────────────────┘
```

#### **6. Relationship Labels**

Add labels on relationship lines:
- "has" (Users → Accounts)
- "contains" (Accounts → Transactions)
- "belongs to" (Transactions → Categories)
- "tagged with" (Transactions → Tags)
- "sets" (Users → Budgets)

#### **7. Cardinality Notation**

**Crow's Foot Symbols:**
- `│` = Exactly one
- `○─` = Zero or one
- `─<` = Many
- `○<` = Zero or many

**Examples:**
- Users ─ Accounts: `│──────○<` (One user, zero or many accounts)
- Accounts ─ Transactions: `│──────○<` (One account, zero or many transactions)

---

## 📊 Sample ER Diagram Description (For Drawing)

**Center**: Place **Users** entity at the top center

**Left Branch**:
- Users → Accounts (1:N, one line down)
- Accounts → Transactions (1:N, one line down)
- Transactions → Transaction_Tags (1:N, one line down)
- Transaction_Tags → Tags (N:1, line to the right)

**Right Branch**:
- Users → Budgets (1:N, diagonal line)
- Users → Recurring_Payments (1:N, diagonal line)

**Center Bottom**:
- Categories (connected to Transactions, Budgets, Recurring_Payments)
- Categories self-reference (curved line back to itself)

---

## 🔍 Entity Explanation Summary

| Entity | What It Represents | Real-World Example |
|--------|-------------------|-------------------|
| Users | People using the system | John, Jane, Alex |
| Accounts | Financial accounts | SBI Bank Account, Cash Wallet |
| Categories | Expense/Income types | Food, Salary, Transport |
| Transactions | Money movements | Bought groceries ₹500 |
| Tags | Flexible labels | essential, urgent, work |
| Transaction_Tags | Link transactions to tags | Transaction #45 tagged "urgent" |
| Budgets | Spending limits | ₹5000/month for food |
| Recurring_Payments | Regular bills | Netflix ₹799/month |

---

## 📝 Key Insights

1. **Transactions** is the central table connecting accounts, categories, and tags
2. **Many-to-Many** relationship exists only between Transactions and Tags
3. All other relationships are **One-to-Many**
4. **Cascading deletes** ensure data integrity (deleting user removes all related data)
5. **RESTRICT** on Categories prevents accidental deletion of used categories

---

**This diagram represents a well-normalized, production-ready database schema suitable for a real-world personal finance application.**
