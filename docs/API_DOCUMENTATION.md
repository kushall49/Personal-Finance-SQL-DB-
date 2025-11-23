# API Documentation
**Personal Finance & Expense Tracker REST API**

---

## 📋 Table of Contents
1. [API Overview](#api-overview)
2. [Authentication](#authentication)
3. [Accounts Endpoints](#accounts-endpoints)
4. [Transactions Endpoints](#transactions-endpoints)
5. [Categories Endpoints](#categories-endpoints)
6. [Budgets Endpoints](#budgets-endpoints)
7. [Recurring Payments Endpoints](#recurring-payments-endpoints)
8. [Reports Endpoints](#reports-endpoints)
9. [Error Handling](#error-handling)

---

## 🌐 API Overview

**Base URL**: `http://localhost:5000/api`  
**API Version**: v1  
**Response Format**: JSON  
**Authentication**: JWT Token (Bearer)

### Standard Response Format

**Success Response:**
```json
{
  "success": true,
  "data": { ... },
  "message": "Operation successful"
}
```

**Error Response:**
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message"
  }
}
```

---

## 🔐 Authentication

### Register New User

**Endpoint**: `POST /api/auth/register`

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john.doe@email.com",
  "password": "SecurePassword123!",
  "full_name": "John Doe",
  "phone": "9876543210"
}
```

**Response** (201 Created):
```json
{
  "success": true,
  "data": {
    "user_id": 1,
    "username": "john_doe",
    "email": "john.doe@email.com",
    "full_name": "John Doe"
  },
  "message": "User registered successfully"
}
```

**Validation Rules:**
- Username: 3-50 characters, alphanumeric + underscore
- Email: Valid email format
- Password: Min 8 characters, 1 uppercase, 1 number, 1 special char
- Phone: 10 digits (optional)

---

### Login

**Endpoint**: `POST /api/auth/login`

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "SecurePassword123!"
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "user_id": 1,
      "username": "john_doe",
      "email": "john.doe@email.com",
      "full_name": "John Doe"
    }
  },
  "message": "Login successful"
}
```

**Error Response** (401 Unauthorized):
```json
{
  "success": false,
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Incorrect username or password"
  }
}
```

---

## 💰 Accounts Endpoints

### Get All Accounts

**Endpoint**: `GET /api/accounts`  
**Authentication**: Required

**Headers:**
```
Authorization: Bearer <token>
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "accounts": [
      {
        "account_id": 1,
        "account_name": "Primary Savings",
        "account_type": "bank",
        "balance": 125000.00,
        "currency": "INR",
        "bank_name": "HDFC Bank",
        "is_active": true,
        "created_at": "2025-01-15T10:30:00Z"
      },
      {
        "account_id": 2,
        "account_name": "Cash Wallet",
        "account_type": "cash",
        "balance": 5000.00,
        "currency": "INR",
        "is_active": true,
        "created_at": "2025-01-15T10:35:00Z"
      }
    ],
    "summary": {
      "total_accounts": 2,
      "total_balance": 130000.00,
      "active_accounts": 2
    }
  }
}
```

---

### Create New Account

**Endpoint**: `POST /api/accounts`  
**Authentication**: Required

**Request Body:**
```json
{
  "account_name": "ICICI Credit Card",
  "account_type": "credit_card",
  "balance": -5000.00,
  "currency": "INR",
  "account_number": "4532********1234",
  "bank_name": "ICICI Bank",
  "description": "Primary credit card for shopping"
}
```

**Response** (201 Created):
```json
{
  "success": true,
  "data": {
    "account_id": 3,
    "account_name": "ICICI Credit Card",
    "account_type": "credit_card",
    "balance": -5000.00,
    "created_at": "2025-11-22T14:20:00Z"
  },
  "message": "Account created successfully"
}
```

**Validation:**
- `account_name`: Required, 3-100 characters
- `account_type`: Required, enum: bank/cash/credit_card/debit_card/digital_wallet/investment
- `balance`: Required, decimal (credit cards should be negative or zero)

---

### Update Account

**Endpoint**: `PUT /api/accounts/:id`  
**Authentication**: Required

**Request Body:**
```json
{
  "account_name": "Updated Account Name",
  "description": "New description"
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "account_id": 1,
    "account_name": "Updated Account Name",
    "updated_at": "2025-11-22T15:00:00Z"
  },
  "message": "Account updated successfully"
}
```

---

### Delete Account

**Endpoint**: `DELETE /api/accounts/:id`  
**Authentication**: Required

**Response** (200 OK):
```json
{
  "success": true,
  "message": "Account deleted successfully"
}
```

**Note**: Deleting an account also deletes all associated transactions (CASCADE).

---

## 💸 Transactions Endpoints

### Get All Transactions

**Endpoint**: `GET /api/transactions`  
**Authentication**: Required

**Query Parameters:**
- `page` (integer, default: 1)
- `limit` (integer, default: 20, max: 100)
- `account_id` (integer, optional)
- `category_id` (integer, optional)
- `type` (string, optional: income/expense)
- `start_date` (date, optional: YYYY-MM-DD)
- `end_date` (date, optional: YYYY-MM-DD)
- `tags` (string, optional: comma-separated)

**Example Request:**
```
GET /api/transactions?page=1&limit=10&type=expense&start_date=2025-11-01&end_date=2025-11-30
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "transactions": [
      {
        "transaction_id": 1,
        "account": {
          "account_id": 1,
          "account_name": "Primary Savings"
        },
        "category": {
          "category_id": 1,
          "category_name": "Food & Dining",
          "category_type": "expense"
        },
        "amount": 1500.00,
        "transaction_type": "expense",
        "transaction_date": "2025-11-15",
        "description": "Dinner at restaurant",
        "tags": ["luxury", "social"],
        "created_at": "2025-11-15T20:30:00Z"
      }
    ],
    "pagination": {
      "current_page": 1,
      "total_pages": 5,
      "total_records": 45,
      "records_per_page": 10
    }
  }
}
```

---

### Add Transaction

**Endpoint**: `POST /api/transactions`  
**Authentication**: Required

**Request Body:**
```json
{
  "account_id": 1,
  "category_id": 2,
  "amount": 500.00,
  "transaction_type": "expense",
  "transaction_date": "2025-11-22",
  "description": "Grocery shopping at BigBasket",
  "notes": "Weekly groceries",
  "tags": ["essential", "planned"]
}
```

**Response** (201 Created):
```json
{
  "success": true,
  "data": {
    "transaction_id": 46,
    "account_id": 1,
    "category_id": 2,
    "amount": 500.00,
    "transaction_type": "expense",
    "transaction_date": "2025-11-22",
    "description": "Grocery shopping at BigBasket",
    "tags": ["essential", "planned"],
    "new_account_balance": 124500.00,
    "budget_alert": {
      "category": "Food & Dining",
      "percentage_used": 92.5,
      "status": "WARNING",
      "message": "You have used 92.5% of your monthly budget"
    }
  },
  "message": "Transaction added successfully"
}
```

**Validation:**
- `account_id`: Required, must exist
- `category_id`: Required, must exist
- `amount`: Required, must be > 0
- `transaction_type`: Required, enum: income/expense/transfer
- `transaction_date`: Required, cannot be future date
- `description`: Optional, max 500 characters
- `tags`: Optional, array of tag names

**Business Rules:**
- For expenses on non-credit accounts: balance must be sufficient
- Account balance automatically updated via database trigger
- Budget alerts generated if threshold exceeded

---

### Update Transaction

**Endpoint**: `PUT /api/transactions/:id`  
**Authentication**: Required

**Request Body:**
```json
{
  "amount": 550.00,
  "description": "Updated grocery amount",
  "tags": ["essential", "planned", "organic"]
}
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "transaction_id": 46,
    "amount": 550.00,
    "description": "Updated grocery amount",
    "old_balance": 124500.00,
    "new_balance": 124450.00,
    "updated_at": "2025-11-22T16:00:00Z"
  },
  "message": "Transaction updated successfully"
}
```

**Note**: Updating transaction amount triggers balance recalculation.

---

### Delete Transaction

**Endpoint**: `DELETE /api/transactions/:id`  
**Authentication**: Required

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "transaction_id": 46,
    "reversed_amount": 550.00,
    "new_account_balance": 125000.00
  },
  "message": "Transaction deleted and balance reversed"
}
```

---

## 📂 Categories Endpoints

### Get All Categories

**Endpoint**: `GET /api/categories`  
**Authentication**: Required

**Query Parameters:**
- `type` (string, optional: income/expense)

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "categories": [
      {
        "category_id": 1,
        "category_name": "Food & Dining",
        "category_type": "expense",
        "description": "Groceries, restaurants, food delivery",
        "icon": "🍔",
        "color": "#FF6384"
      },
      {
        "category_id": 11,
        "category_name": "Salary",
        "category_type": "income",
        "description": "Monthly salary income",
        "icon": "💰",
        "color": "#28A745"
      }
    ]
  }
}
```

---

### Create Category

**Endpoint**: `POST /api/categories`  
**Authentication**: Required

**Request Body:**
```json
{
  "category_name": "Investments",
  "category_type": "income",
  "description": "Stock dividends and capital gains",
  "icon": "📈",
  "color": "#17A2B8"
}
```

**Response** (201 Created):
```json
{
  "success": true,
  "data": {
    "category_id": 16,
    "category_name": "Investments",
    "category_type": "income",
    "created_at": "2025-11-22T14:00:00Z"
  },
  "message": "Category created successfully"
}
```

---

## 📊 Budgets Endpoints

### Get All Budgets

**Endpoint**: `GET /api/budgets`  
**Authentication**: Required

**Query Parameters:**
- `active_only` (boolean, default: true)

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "budgets": [
      {
        "budget_id": 1,
        "category": {
          "category_id": 1,
          "category_name": "Food & Dining"
        },
        "amount": 8000.00,
        "period_type": "monthly",
        "start_date": "2025-11-01",
        "end_date": "2025-11-30",
        "alert_threshold": 85.0,
        "spent": 7400.00,
        "remaining": 600.00,
        "percentage_used": 92.5,
        "status": "WARNING"
      }
    ]
  }
}
```

---

### Create Budget

**Endpoint**: `POST /api/budgets`  
**Authentication**: Required

**Request Body:**
```json
{
  "category_id": 1,
  "amount": 8000.00,
  "period_type": "monthly",
  "start_date": "2025-12-01",
  "end_date": "2025-12-31",
  "alert_threshold": 80.0
}
```

**Response** (201 Created):
```json
{
  "success": true,
  "data": {
    "budget_id": 7,
    "category_id": 1,
    "amount": 8000.00,
    "period_type": "monthly",
    "start_date": "2025-12-01",
    "end_date": "2025-12-31",
    "alert_threshold": 80.0
  },
  "message": "Budget created successfully"
}
```

---

## 🔄 Recurring Payments Endpoints

### Get Recurring Payments

**Endpoint**: `GET /api/recurring`  
**Authentication**: Required

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "recurring_payments": [
      {
        "recurring_id": 1,
        "payment_name": "Netflix Subscription",
        "category": {
          "category_id": 4,
          "category_name": "Entertainment"
        },
        "account": {
          "account_id": 1,
          "account_name": "Primary Savings"
        },
        "amount": 799.00,
        "frequency": "monthly",
        "next_payment_date": "2025-12-10",
        "days_until_due": 18,
        "auto_pay": true,
        "is_active": true
      }
    ]
  }
}
```

---

### Add Recurring Payment

**Endpoint**: `POST /api/recurring`  
**Authentication**: Required

**Request Body:**
```json
{
  "category_id": 4,
  "account_id": 1,
  "payment_name": "Spotify Premium",
  "amount": 119.00,
  "frequency": "monthly",
  "start_date": "2025-12-01",
  "auto_pay": true,
  "description": "Individual plan"
}
```

**Response** (201 Created):
```json
{
  "success": true,
  "data": {
    "recurring_id": 6,
    "payment_name": "Spotify Premium",
    "amount": 119.00,
    "frequency": "monthly",
    "next_payment_date": "2025-12-01",
    "created_at": "2025-11-22T15:00:00Z"
  },
  "message": "Recurring payment added successfully"
}
```

---

## 📈 Reports Endpoints

### Get Monthly Summary

**Endpoint**: `GET /api/reports/monthly`  
**Authentication**: Required

**Query Parameters:**
- `month` (integer, 1-12, required)
- `year` (integer, required)

**Example:**
```
GET /api/reports/monthly?month=11&year=2025
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "summary": {
      "month": 11,
      "year": 2025,
      "month_name": "November",
      "total_income": 85000.00,
      "total_expenses": 42350.00,
      "net_savings": 42650.00,
      "savings_rate": 50.18,
      "transaction_count": 45,
      "avg_transaction_amount": 2829.44
    },
    "category_breakdown": [
      {
        "category_name": "Housing",
        "category_type": "expense",
        "total_amount": 25000.00,
        "percentage": 59.02,
        "transaction_count": 1
      },
      {
        "category_name": "Food & Dining",
        "category_type": "expense",
        "total_amount": 8500.00,
        "percentage": 20.07,
        "transaction_count": 12
      }
    ],
    "income_breakdown": [
      {
        "category_name": "Salary",
        "total_amount": 85000.00,
        "percentage": 100.0,
        "transaction_count": 1
      }
    ]
  }
}
```

---

### Get Category Report

**Endpoint**: `GET /api/reports/category`  
**Authentication**: Required

**Query Parameters:**
- `start_date` (date, required: YYYY-MM-DD)
- `end_date` (date, required: YYYY-MM-DD)
- `type` (string, optional: income/expense)

**Example:**
```
GET /api/reports/category?start_date=2025-11-01&end_date=2025-11-30&type=expense
```

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "period": {
      "start_date": "2025-11-01",
      "end_date": "2025-11-30"
    },
    "categories": [
      {
        "category_name": "Food & Dining",
        "total_amount": 8500.00,
        "percentage": 20.07,
        "transaction_count": 12,
        "avg_transaction": 708.33,
        "min_transaction": 150.00,
        "max_transaction": 1500.00
      }
    ],
    "chart_data": {
      "labels": ["Food & Dining", "Housing", "Transport"],
      "values": [8500, 25000, 3200]
    }
  }
}
```

---

### Get Budget Status

**Endpoint**: `GET /api/reports/budget-status`  
**Authentication**: Required

**Query Parameters:**
- `month` (integer, 1-12, required)
- `year` (integer, required)

**Response** (200 OK):
```json
{
  "success": true,
  "data": {
    "budgets": [
      {
        "category_name": "Food & Dining",
        "budget_amount": 8000.00,
        "actual_spending": 7400.00,
        "remaining": 600.00,
        "percentage_used": 92.5,
        "alert_threshold": 85.0,
        "status": "WARNING",
        "period": "monthly"
      },
      {
        "category_name": "Transport",
        "budget_amount": 3000.00,
        "actual_spending": 2800.00,
        "remaining": 200.00,
        "percentage_used": 93.33,
        "status": "ON_TRACK"
      }
    ],
    "overall": {
      "total_budgeted": 15000.00,
      "total_spent": 12500.00,
      "total_remaining": 2500.00,
      "on_track_count": 3,
      "warning_count": 2,
      "exceeded_count": 0
    }
  }
}
```

---

## ⚠️ Error Handling

### Standard Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_INPUT` | 400 | Request validation failed |
| `UNAUTHORIZED` | 401 | Invalid or missing authentication |
| `FORBIDDEN` | 403 | User lacks permission |
| `NOT_FOUND` | 404 | Resource not found |
| `CONFLICT` | 409 | Duplicate resource (e.g., email already exists) |
| `INSUFFICIENT_BALANCE` | 400 | Account has insufficient funds |
| `INVALID_DATE` | 400 | Future date or invalid format |
| `BUDGET_EXCEEDED` | 400 | Transaction would exceed budget |
| `SERVER_ERROR` | 500 | Internal server error |

### Error Response Examples

**Validation Error:**
```json
{
  "success": false,
  "error": {
    "code": "INVALID_INPUT",
    "message": "Validation failed",
    "details": {
      "amount": ["Amount must be greater than 0"],
      "transaction_date": ["Date cannot be in the future"]
    }
  }
}
```

**Authentication Error:**
```json
{
  "success": false,
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Invalid or expired token"
  }
}
```

**Insufficient Balance:**
```json
{
  "success": false,
  "error": {
    "code": "INSUFFICIENT_BALANCE",
    "message": "Transaction rejected: Account would have negative balance",
    "details": {
      "current_balance": 5000.00,
      "transaction_amount": 6000.00,
      "shortfall": 1000.00
    }
  }
}
```

---

## 🔧 Rate Limiting

**Limits:**
- 100 requests per minute per user
- 1000 requests per hour per user

**Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1700655600
```

---

## 📝 API Testing with cURL

### Add Expense Example
```bash
curl -X POST http://localhost:5000/api/transactions \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "account_id": 1,
    "category_id": 2,
    "amount": 500.00,
    "transaction_type": "expense",
    "transaction_date": "2025-11-22",
    "description": "Grocery shopping",
    "tags": ["essential", "planned"]
  }'
```

### Get Monthly Report Example
```bash
curl -X GET "http://localhost:5000/api/reports/monthly?month=11&year=2025" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

**This API documentation provides complete reference for building frontend applications or integrating with the Personal Finance Tracker system.**
