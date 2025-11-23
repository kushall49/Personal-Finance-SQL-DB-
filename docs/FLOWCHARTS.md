# Process Flowcharts
**Personal Finance & Expense Tracker**

---

## 📋 Table of Contents
1. [Flowchart 1: Add Transaction](#flowchart-1-add-transaction)
2. [Flowchart 2: Calculate Budget Status](#flowchart-2-calculate-budget-status)
3. [Flowchart 3: Generate Monthly Summary](#flowchart-3-generate-monthly-summary)
4. [Flowchart Symbols Guide](#flowchart-symbols-guide)

---

## 📖 Flowchart Symbols Guide

```
┌─────────┐
│  START  │  = Start/End (Oval)
└─────────┘

┌─────────────┐
│   PROCESS   │  = Process/Action (Rectangle)
└─────────────┘

╱──────────╲
│ DECISION  │  = Decision (Diamond)
╲──────────╱

┌───────────────┐
│    INPUT/     │  = Input/Output (Parallelogram)
│    OUTPUT     │
└───────────────┘

┌─────────────────┐
│   SUBROUTINE   │  = Predefined Process (Rectangle with lines)
│═════════════════│
└─────────────────┘

    │
    ▼          = Flow direction (Arrow)
```

---

## 🔄 Flowchart 1: Add Transaction

### Purpose
Shows complete logic flow for adding an expense or income transaction.

### Flowchart

```
              ┌─────────┐
              │  START  │
              └────┬────┘
                   │
                   ▼
         ┌──────────────────┐
         │ User clicks       │
         │ "Add Transaction" │
         └────────┬──────────┘
                  │
                  ▼
         ┌──────────────────┐
         │ Display form      │
         │ with fields:      │
         │ - Amount          │
         │ - Date            │
         │ - Category        │
         │ - Account         │
         │ - Description     │
         └────────┬──────────┘
                  │
                  ▼
         ┌──────────────────┐
         │ User fills form   │
         │ and submits       │
         └────────┬──────────┘
                  │
                  ▼
         ╱──────────────────╲
        ╱  Amount > 0?       ╲
        ╲                    ╱
         ╲──────────────────╱
            │           │
           No          Yes
            │           │
            ▼           ▼
      ┌─────────┐  ╱──────────────────╲
      │ Display │ ╱ Date <= Today?     ╲
      │ Error:  │ ╲                    ╱
      │"Invalid │  ╲──────────────────╱
      │ Amount" │       │           │
      └────┬────┘      No          Yes
           │            │           │
           │            ▼           ▼
           │      ┌─────────┐  ╱──────────────────╲
           │      │ Display │ ╱  Category & Account╲
           │      │ Error:  │ ╲  selected?        ╱
           │      │"Invalid │  ╲──────────────────╱
           │      │  Date"  │       │           │
           │      └────┬────┘      No          Yes
           │           │            │           │
           │           │            ▼           ▼
           │           │      ┌─────────┐  ╱──────────────────╲
           │           │      │ Display │ ╱ Transaction type = ╲
           │           │      │ Error   │ ╲    Expense?       ╱
           │           │      └────┬────┘  ╲──────────────────╱
           │           │           │            │         │
           └───────────┴───────────┘           Yes       No
                                               │         │
                                               ▼         │
                                    ┌═══════════════┐   │
                                    │ SUBROUTINE:   │   │
                                    │ Check Account │   │
                                    │ Balance       │   │
                                    └───────┬───────┘   │
                                            │           │
                                            ▼           │
                                    ╱──────────────╲    │
                                   ╱ Balance >=    ╲   │
                                   ╲   Amount?     ╱   │
                                    ╲──────────────╱    │
                                     │           │      │
                                    No          Yes     │
                                     │           │      │
                                     ▼           │      │
                              ┌──────────┐      │      │
                              │ Display  │      │      │
                              │ Error:   │      │      │
                              │"Insuffic-│      │      │
                              │  ient    │      │      │
                              │ Funds"   │      │      │
                              └────┬─────┘      │      │
                                   │            │      │
                                   └────────────┴──────┘
                                                │
                                                ▼
                                       ┌═════════════════┐
                                       │ INSERT INTO     │
                                       │ Transactions    │
                                       │ Table           │
                                       └────────┬────────┘
                                                │
                                                ▼
                                       ┌═════════════════┐
                                       │ DATABASE        │
                                       │ TRIGGER FIRES:  │
                                       │ Update Account  │
                                       │ Balance         │
                                       └────────┬────────┘
                                                │
                                                ▼
                                       ╱────────────────╲
                                      ╱ Transaction type╲
                                      ╲   = Expense?   ╱
                                       ╲────────────────╱
                                           │         │
                                          Yes       No
                                           │         │
                                           ▼         ▼
                                    ┌──────────┐ ┌──────────┐
                                    │ Balance  │ │ Balance  │
                                    │    =     │ │    =     │
                                    │ Balance -│ │ Balance +│
                                    │  Amount  │ │  Amount  │
                                    └────┬─────┘ └────┬─────┘
                                         │            │
                                         └────┬───────┘
                                              │
                                              ▼
                                     ┌═════════════════┐
                                     │ SUBROUTINE:     │
                                     │ Check Budget    │
                                     │ Alert           │
                                     └────────┬────────┘
                                              │
                                              ▼
                                     ╱────────────────╲
                                    ╱ Budget exists   ╲
                                    ╲ for category?  ╱
                                     ╲────────────────╱
                                         │         │
                                        Yes       No
                                         │         │
                                         ▼         │
                                ┌─────────────┐    │
                                │ Calculate   │    │
                                │ percentage  │    │
                                │ used        │    │
                                └──────┬──────┘    │
                                       │           │
                                       ▼           │
                              ╱────────────────╲   │
                             ╱ Percentage >=   ╲  │
                             ╲  Threshold?     ╱  │
                              ╲────────────────╱   │
                                  │         │      │
                                 Yes       No      │
                                  │         │      │
                                  ▼         │      │
                            ┌──────────┐   │      │
                            │ Insert   │   │      │
                            │ Budget   │   │      │
                            │ Alert    │   │      │
                            └────┬─────┘   │      │
                                 │         │      │
                                 └─────────┴──────┘
                                           │
                                           ▼
                                  ┌─────────────────┐
                                  │ Display Success │
                                  │ Message:        │
                                  │ - Trans. ID     │
                                  │ - New Balance   │
                                  │ - Alert (if any)│
                                  └────────┬────────┘
                                           │
                                           ▼
                                      ┌─────────┐
                                      │   END   │
                                      └─────────┘
```

### Key Decision Points

1. **Amount Validation**: Must be positive number
2. **Date Validation**: Cannot be future date
3. **Balance Check**: Only for expenses on non-credit accounts
4. **Budget Alert**: Triggered if threshold exceeded

---

## 📊 Flowchart 2: Calculate Budget Status

### Purpose
Shows logic for determining if a budget is on track, warning, or exceeded.

### Flowchart

```
              ┌─────────┐
              │  START  │
              └────┬────┘
                   │
                   ▼
         ┌──────────────────┐
         │ INPUT:            │
         │ - user_id         │
         │ - category_id     │
         │ - month           │
         │ - year            │
         └────────┬──────────┘
                  │
                  ▼
         ┌═════════════════════┐
         │ SELECT budget       │
         │ FROM Budgets        │
         │ WHERE user_id = ?   │
         │   AND category_id=? │
         │   AND is_active=TRUE│
         └──────────┬──────────┘
                    │
                    ▼
           ╱────────────────╲
          ╱  Budget found?  ╲
          ╲                 ╱
           ╲────────────────╱
                │         │
               No        Yes
                │         │
                ▼         ▼
          ┌─────────┐  ┌═════════════════════┐
          │ RETURN  │  │ Get budget details: │
          │ "No     │  │ - budget_amount     │
          │ Budget" │  │ - alert_threshold   │
          └────┬────┘  │ - start_date        │
               │       │ - end_date          │
               │       └──────────┬──────────┘
               │                  │
               │                  ▼
               │         ┌═════════════════════┐
               │         │ SELECT SUM(amount)  │
               │         │ FROM Transactions   │
               │         │ WHERE category_id=? │
               │         │   AND type='expense'│
               │         │   AND date BETWEEN  │
               │         │   start & end       │
               │         └──────────┬──────────┘
               │                    │
               │                    ▼
               │           ┌─────────────────┐
               │           │ total_spent =   │
               │           │ SUM result      │
               │           └────────┬────────┘
               │                    │
               │                    ▼
               │           ┌─────────────────┐
               │           │ percentage_used │
               │           │      =          │
               │           │ (total_spent /  │
               │           │ budget_amount)  │
               │           │     * 100       │
               │           └────────┬────────┘
               │                    │
               │                    ▼
               │           ╱────────────────╲
               │          ╱ percentage_used ╲
               │          ╲     >= 100?     ╱
               │           ╲────────────────╱
               │                │         │
               │               Yes       No
               │                │         │
               │                ▼         ▼
               │         ┌──────────┐ ╱──────────────╲
               │         │ status = │╱percentage_used╲
               │         │"EXCEEDED"│╲ >= threshold? ╱
               │         └────┬─────┘ ╲──────────────╱
               │              │          │         │
               │              │         Yes       No
               │              │          │         │
               │              │          ▼         ▼
               │              │   ┌──────────┐ ┌──────────┐
               │              │   │ status = │ │ status = │
               │              │   │"WARNING" │ │"ON_TRACK"│
               │              │   └────┬─────┘ └────┬─────┘
               │              │        │            │
               │              └────────┴────────────┘
               │                       │
               │                       ▼
               │              ┌─────────────────┐
               │              │ remaining =     │
               │              │ budget_amount - │
               │              │ total_spent     │
               │              └────────┬────────┘
               │                       │
               │                       ▼
               │              ┌─────────────────┐
               │              │ OUTPUT:         │
               │              │ - status        │
               │              │ - total_spent   │
               │              │ - budget_amount │
               │              │ - remaining     │
               │              │ - percentage    │
               │              └────────┬────────┘
               │                       │
               └───────────────────────┘
                                       │
                                       ▼
                                  ┌─────────┐
                                  │   END   │
                                  └─────────┘
```

### Status Determination Logic

```
IF percentage_used >= 100 THEN
    status = "EXCEEDED" (Red alert)
ELSE IF percentage_used >= alert_threshold THEN
    status = "WARNING" (Yellow alert)
ELSE
    status = "ON_TRACK" (Green)
END IF
```

### Example Calculations

**Scenario 1: On Track**
- Budget: ₹8,000
- Spent: ₹5,000
- Percentage: 62.5%
- Threshold: 85%
- **Status: ON_TRACK** ✅

**Scenario 2: Warning**
- Budget: ₹8,000
- Spent: ₹7,200
- Percentage: 90%
- Threshold: 85%
- **Status: WARNING** ⚠️

**Scenario 3: Exceeded**
- Budget: ₹8,000
- Spent: ₹8,500
- Percentage: 106.25%
- **Status: EXCEEDED** 🚨

---

## 📈 Flowchart 3: Generate Monthly Summary

### Purpose
Shows process for generating comprehensive monthly financial report.

### Flowchart

```
              ┌─────────┐
              │  START  │
              └────┬────┘
                   │
                   ▼
         ┌──────────────────┐
         │ INPUT:            │
         │ - user_id         │
         │ - month (1-12)    │
         │ - year            │
         └────────┬──────────┘
                  │
                  ▼
         ┌─────────────────┐
         │ Calculate:       │
         │ start_date =     │
         │   YYYY-MM-01     │
         │ end_date =       │
         │   last day of    │
         │   month          │
         └────────┬─────────┘
                  │
                  ▼
         ┌═════════════════════┐
         │ CALL stored proc:   │
         │ sp_GetMonthlySummary│
         │ (user_id, month,    │
         │  year)              │
         └──────────┬──────────┘
                    │
                    ▼
         ┌═════════════════════┐
         │ Query 1:            │
         │ Calculate Total     │
         │ Income              │
         └──────────┬──────────┘
                    │
                    ▼
         ┌═════════════════════┐
         │ SELECT SUM(amount)  │
         │ FROM Transactions t │
         │ JOIN Accounts a     │
         │   ON t.account_id   │
         │ WHERE a.user_id = ? │
         │   AND t.type =      │
         │     'income'        │
         │   AND date BETWEEN  │
         │   start & end       │
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────┐
         │ total_income =  │
         │ result          │
         └────────┬────────┘
                  │
                  ▼
         ┌═════════════════════┐
         │ Query 2:            │
         │ Calculate Total     │
         │ Expenses            │
         └──────────┬──────────┘
                    │
                    ▼
         ┌═════════════════════┐
         │ SELECT SUM(amount)  │
         │ FROM Transactions t │
         │ WHERE type =        │
         │   'expense'         │
         │ Same filters as     │
         │ above               │
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────┐
         │ total_expenses =│
         │ result          │
         └────────┬────────┘
                  │
                  ▼
         ┌─────────────────┐
         │ net_savings =   │
         │ total_income -  │
         │ total_expenses  │
         └────────┬────────┘
                  │
                  ▼
         ┌═════════════════════┐
         │ Query 3:            │
         │ Category Breakdown  │
         └──────────┬──────────┘
                    │
                    ▼
         ┌═════════════════════┐
         │ SELECT              │
         │   c.category_name,  │
         │   SUM(t.amount),    │
         │   COUNT(*)          │
         │ FROM Transactions t │
         │ JOIN Categories c   │
         │ WHERE ...           │
         │ GROUP BY            │
         │   c.category_name   │
         │ ORDER BY            │
         │   SUM DESC          │
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────┐
         │ Store category  │
         │ breakdown array │
         └────────┬────────┘
                  │
                  ▼
         ┌═════════════════════┐
         │ Query 4:            │
         │ Top 5 Expenses      │
         └──────────┬──────────┘
                    │
                    ▼
         ┌═════════════════════┐
         │ SELECT              │
         │   description,      │
         │   amount,           │
         │   category_name     │
         │ FROM Transactions   │
         │ WHERE type =        │
         │   'expense'         │
         │ ORDER BY amount DESC│
         │ LIMIT 5             │
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────┐
         │ Store top       │
         │ expenses array  │
         └────────┬────────┘
                  │
                  ▼
         ┌═════════════════════┐
         │ Query 5:            │
         │ Budget Comparison   │
         └──────────┬──────────┘
                    │
                    ▼
         ┌═════════════════════┐
         │ For each active     │
         │ budget:             │
         │   Get budget amount │
         │   Get actual spent  │
         │   Calculate diff    │
         └──────────┬──────────┘
                    │
                    ▼
         ┌─────────────────┐
         │ Build JSON      │
         │ response with:  │
         │                 │
         │ {               │
         │  summary: {...},│
         │  categories:[..],
         │  topExpenses:[.],
         │  budgets: [...]│
         │ }               │
         └────────┬────────┘
                  │
                  ▼
         ┌─────────────────┐
         │ OUTPUT:         │
         │ Complete        │
         │ monthly report  │
         │ data            │
         └────────┬────────┘
                  │
                  ▼
         ┌──────────────────┐
         │ Frontend renders:│
         │ - Summary cards  │
         │ - Pie chart      │
         │ - Bar chart      │
         │ - Tables         │
         └────────┬─────────┘
                  │
                  ▼
             ┌─────────┐
             │   END   │
             └─────────┘
```

### Sample Output Structure

```json
{
  "summary": {
    "month": "November",
    "year": 2025,
    "totalIncome": 85000.00,
    "totalExpenses": 42350.00,
    "netSavings": 42650.00,
    "savingsRate": "50.18%",
    "transactionCount": 45
  },
  "categoryBreakdown": [
    {"category": "Housing", "amount": 25000, "percentage": "59%"},
    {"category": "Food", "amount": 8500, "percentage": "20%"},
    {"category": "Transport", "amount": 3200, "percentage": "8%"}
  ],
  "topExpenses": [
    {"description": "Monthly Rent", "amount": 25000, "category": "Housing"},
    {"description": "New Laptop", "amount": 50000, "category": "Shopping"}
  ],
  "budgetComparison": [
    {"category": "Food", "budget": 8000, "spent": 7500, "status": "ON_TRACK"},
    {"category": "Transport", "budget": 3000, "spent": 3200, "status": "EXCEEDED"}
  ]
}
```

---

## 🎯 Flowchart Summary

### Key Features Demonstrated

**Flowchart 1: Add Transaction**
- Input validation
- Conditional balance checking
- Automated trigger execution
- Budget alert generation

**Flowchart 2: Budget Status**
- Dynamic threshold checking
- Multi-level status determination
- Percentage calculation

**Flowchart 3: Monthly Summary**
- Multiple database queries
- Data aggregation
- Complex join operations
- Report formatting

### Decision Points Summary

| Flowchart | Key Decisions | Purpose |
|-----------|--------------|---------|
| Add Transaction | Amount > 0?, Date valid?, Balance sufficient? | Data validation & integrity |
| Budget Status | Budget exists?, Threshold exceeded? | Alert generation |
| Monthly Summary | Multiple queries | Data aggregation |

---

## 📝 Teacher-Friendly Explanation

**What is a Flowchart?**
A visual diagram showing step-by-step how a process works, including:
- Actions (rectangles)
- Decisions (diamonds)
- Flow direction (arrows)

**Why Use Flowcharts?**
1. Easy to understand complex logic
2. Helps identify all possible paths
3. Good for debugging
4. Documentation for future developers

**Real-World Example:**
When you add an expense, the system:
1. Checks if amount is valid
2. Checks if you have enough money
3. Saves the transaction
4. Automatically updates your balance
5. Checks if you're exceeding your budget
6. Shows you confirmation

All of this happens in seconds, but the flowchart shows every step!

---

**These flowcharts demonstrate professional system logic design suitable for production-grade financial applications.**
