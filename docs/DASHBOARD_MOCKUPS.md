# Dashboard & UI Mockups
**Personal Finance & Expense Tracker - Interface Design**

---

## 📱 Dashboard Layout Overview

This document describes the visual layout and components of the Personal Finance Tracker dashboard. All mockups are text-based representations suitable for implementation in web/mobile applications.

---

## 🏠 Main Dashboard

### Layout Structure

```
┌─────────────────────────────────────────────────────────────────────────┐
│  🏦 Personal Finance Tracker                          👤 John Doe  🔔 3 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  📊 SUMMARY CARDS                                                        │
│  ┌──────────────────┬──────────────────┬──────────────────────────┐   │
│  │   TOTAL BALANCE  │  MONTHLY INCOME  │  MONTHLY EXPENSES         │   │
│  │                  │                  │                           │   │
│  │   ₹1,25,000     │   ₹85,000       │    ₹42,350               │   │
│  │   ━━━━━━━━━━━━   │   ━━━━━━━━━━━━   │    ━━━━━━━━━━━━          │   │
│  │   +2.5% ↑       │   Same as last   │    -5.2% ↓               │   │
│  │   from last     │   month          │    from last month       │   │
│  │   month         │                  │                           │   │
│  └──────────────────┴──────────────────┴──────────────────────────┘   │
│                                                                          │
│  📈 INCOME VS EXPENSE CHART                                              │
│  ┌────────────────────────────────────────────────────────────────┐   │
│  │  Bar Chart: Last 6 Months                                       │   │
│  │                                                                  │   │
│  │  ₹100k│        ██                                               │   │
│  │        │        ██  ██                                          │   │
│  │  ₹75k │  ██    ██  ██    ██    ██                              │   │
│  │        │  ██    ██  ██    ██    ██    ██                        │   │
│  │  ₹50k │  ██ ▓▓ ██ ▓▓ ██ ▓▓ ██ ▓▓ ██ ▓▓                         │   │
│  │        │  ██ ▓▓ ██ ▓▓ ██ ▓▓ ██ ▓▓ ██ ▓▓                         │   │
│  │  ₹25k │  ██ ▓▓ ██ ▓▓ ██ ▓▓ ██ ▓▓ ██ ▓▓                         │   │
│  │        └────────────────────────────────────                   │   │
│  │         Jun  Jul  Aug  Sep  Oct  Nov                           │   │
│  │                                                                  │   │
│  │         Legend: ██ Income   ▓▓ Expense                          │   │
│  └────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  🍕 CATEGORY BREAKDOWN PIE CHART        📋 RECENT TRANSACTIONS          │
│  ┌─────────────────────────────────┐   ┌─────────────────────────────┐│
│  │         ╭────╮                  │   │ Today                        ││
│  │      ╭──┤ 🏠 ├──╮               │   │ 🛒 Grocery Store   -₹500    ││
│  │     │   ╰────╯   │              │   │    Food & Dining             ││
│  │    ╭┤   59.0%    ├╮             │   │                              ││
│  │   │ ╰────────────╯ │            │   │ Yesterday                    ││
│  │  ╭┤  🍔 20.1%      ├╮           │   │ 💰 Monthly Salary  +₹85,000 ││
│  │  │╰────────────────╯│           │   │    Salary                    ││
│  │  │   🚗 7.5%  💡4.2%│           │   │                              ││
│  │  ╰──────────────────╯           │   │ ⛽ Fuel Station     -₹1,200  ││
│  │                                  │   │    Transport                 ││
│  │  Legend:                         │   │                              ││
│  │  🏠 Housing - ₹25,000 (59.0%)   │   │ Nov 18                       ││
│  │  🍔 Food - ₹8,500 (20.1%)       │   │ 🏠 Monthly Rent    -₹25,000 ││
│  │  🚗 Transport - ₹3,200 (7.5%)   │   │    Housing                   ││
│  │  💡 Utilities - ₹1,800 (4.2%)   │   │                              ││
│  │  🎬 Entertainment - ₹1,650       │   │ View All →                   ││
│  │  🏥 Healthcare - ₹1,200          │   │                              ││
│  └─────────────────────────────────┘   └─────────────────────────────┘│
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 💳 Accounts View

### Account Cards Layout

```
┌─────────────────────────────────────────────────────────────────────────┐
│  💼 MY ACCOUNTS                                              + Add Account│
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────────────────────┐  ┌──────────────────────────────┐   │
│  │  🏦 HDFC Bank                │  │  💳 ICICI Credit Card        │   │
│  │  Primary Savings             │  │  **** **** **** 1234         │   │
│  │                               │  │                               │   │
│  │  Balance: ₹1,25,000          │  │  Outstanding: ₹5,000         │   │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━  │  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━  │   │
│  │  Account: ****7890            │  │  Limit: ₹2,00,000            │   │
│  │  Type: Savings                │  │  Available: ₹1,95,000        │   │
│  │  Currency: INR                │  │  Due Date: Dec 10            │   │
│  │                               │  │                               │   │
│  │  [View Details] [Transactions]│  │  [View Details] [Pay Bill]   │   │
│  └──────────────────────────────┘  └──────────────────────────────┘   │
│                                                                          │
│  ┌──────────────────────────────┐  ┌──────────────────────────────┐   │
│  │  💵 Cash Wallet              │  │  📱 PayTM Wallet             │   │
│  │  Daily Expenses              │  │  Digital Payments            │   │
│  │                               │  │                               │   │
│  │  Balance: ₹5,000             │  │  Balance: ₹2,500             │   │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━  │  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━  │   │
│  │  Last Updated: Today          │  │  UPI ID: john@paytm          │   │
│  │  Type: Cash                   │  │  Type: Digital Wallet        │   │
│  │  Currency: INR                │  │  Currency: INR               │   │
│  │                               │  │                               │   │
│  │  [View Details] [Transactions]│  │  [View Details] [Top Up]     │   │
│  └──────────────────────────────┘  └──────────────────────────────┘   │
│                                                                          │
│  📊 TOTAL NET WORTH: ₹1,27,500                                          │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

**Component Details:**

1. **Account Card**
   - Card-style layout with rounded corners
   - Icon representing account type (bank, credit card, cash, digital wallet)
   - Account name (user-defined)
   - Balance prominently displayed
   - Secondary information (account number, type, currency)
   - Action buttons (View Details, Transactions, Pay Bill, Top Up)

2. **Color Scheme**
   - Positive balances: Green accent (#28A745)
   - Negative balances (credit cards): Red accent (#DC3545)
   - Neutral: Blue accent (#17A2B8)

---

## 💸 Add Transaction Modal

```
┌──────────────────────────────────────────────────────────┐
│  ✏️ Add New Transaction                            ✕     │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  Transaction Type:                                        │
│  ┌──────────┬──────────┬──────────┐                      │
│  │ 💸 Expense│ 💰 Income│ 🔄 Transfer│  ◀─ Tabs          │
│  └──────────┴──────────┴──────────┘                      │
│                                                           │
│  Amount *                                                 │
│  ┌────────────────────────────────────┐                  │
│  │ ₹  [____________500.00____________]│                  │
│  └────────────────────────────────────┘                  │
│                                                           │
│  Account *                                                │
│  ┌────────────────────────────────────┐                  │
│  │ 🏦 Primary Savings          ▼      │  ◀─ Dropdown     │
│  └────────────────────────────────────┘                  │
│  Current Balance: ₹1,25,000                              │
│                                                           │
│  Category *                                               │
│  ┌────────────────────────────────────┐                  │
│  │ 🍔 Food & Dining            ▼      │                  │
│  └────────────────────────────────────┘                  │
│                                                           │
│  Date *                                                   │
│  ┌────────────────────────────────────┐                  │
│  │ 2025-11-22                  📅     │  ◀─ Date Picker  │
│  └────────────────────────────────────┘                  │
│                                                           │
│  Description                                              │
│  ┌────────────────────────────────────┐                  │
│  │ Grocery shopping at BigBasket      │                  │
│  │                                     │                  │
│  └────────────────────────────────────┘                  │
│                                                           │
│  Tags (Optional)                                          │
│  ┌────────────────────────────────────┐                  │
│  │ 🏷️ essential  planned  organic  + │  ◀─ Tag Input    │
│  └────────────────────────────────────┘                  │
│                                                           │
│  Notes                                                    │
│  ┌────────────────────────────────────┐                  │
│  │ Weekly groceries including...       │                  │
│  └────────────────────────────────────┘                  │
│                                                           │
│  ⚠️ Projected Balance: ₹1,24,500                         │
│                                                           │
│  ┌────────────┐  ┌────────────┐                          │
│  │  Cancel    │  │ 💾 Save    │                          │
│  └────────────┘  └────────────┘                          │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

**Features:**
- Tab-based transaction type selection
- Real-time balance calculation
- Category icons for visual identification
- Tag chips with remove option
- Form validation (required fields marked with *)
- Projected balance preview

---

## 📊 Budget Tracking View

```
┌─────────────────────────────────────────────────────────────────────────┐
│  💰 BUDGET TRACKING - November 2025                    + Create Budget   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Overall Budget Status                                                   │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  Total Budgeted: ₹15,000  |  Total Spent: ₹12,500  |  Remaining: ₹2,500│
│  │  ████████████████████████░░░░░░░░░░░░░ 83.3%                    │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Individual Category Budgets                                             │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  🍔 Food & Dining                                     ⚠️ WARNING│    │
│  │  Budget: ₹8,000  |  Spent: ₹7,400  |  Remaining: ₹600         │    │
│  │  ████████████████████████████████████░░░░ 92.5%                │    │
│  │  Alert Threshold: 85%  |  Period: Monthly                       │    │
│  │  [Edit] [View Transactions]                                     │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  🚗 Transport                                        ✅ ON TRACK│    │
│  │  Budget: ₹3,000  |  Spent: ₹2,800  |  Remaining: ₹200          │    │
│  │  ████████████████████████████████░░░░░░░ 93.3%                 │    │
│  │  Alert Threshold: 85%  |  Period: Monthly                       │    │
│  │  [Edit] [View Transactions]                                     │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  🎬 Entertainment                                    ✅ ON TRACK│    │
│  │  Budget: ₹2,000  |  Spent: ₹1,500  |  Remaining: ₹500          │    │
│  │  ██████████████████████░░░░░░░░░░░░ 75.0%                      │    │
│  │  Alert Threshold: 85%  |  Period: Monthly                       │    │
│  │  [Edit] [View Transactions]                                     │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  💡 Utilities                                        ✅ ON TRACK│    │
│  │  Budget: ₹2,000  |  Spent: ₹1,800  |  Remaining: ₹200          │    │
│  │  ████████████████████████████░░░░░░░ 90.0%                     │    │
│  │  Alert Threshold: 85%  |  Period: Monthly                       │    │
│  │  [Edit] [View Transactions]                                     │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  📋 Budget Alerts (3)                                                    │
│  • ⚠️ Food & Dining budget at 92.5% - Nov 22, 2025                      │
│  • ⚠️ Transport budget at 93.3% - Nov 21, 2025                          │
│  • ℹ️ Budget period ends in 8 days - Nov 20, 2025                       │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

**Status Indicators:**
- ✅ **ON_TRACK** (Green): Below 85% threshold
- ⚠️ **WARNING** (Yellow): 85-100% usage
- 🚫 **EXCEEDED** (Red): Above 100% usage

**Visual Elements:**
- Progress bars with percentage
- Color-coded status badges
- Alert list at bottom
- Real-time remaining days counter

---

## 📈 Reports View

```
┌─────────────────────────────────────────────────────────────────────────┐
│  📊 MONTHLY REPORT - November 2025                       📅 Change Month │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Financial Summary                                                       │
│  ┌───────────────┬───────────────┬───────────────┬──────────────┐     │
│  │ Total Income  │ Total Expenses│ Net Savings   │ Savings Rate │     │
│  │ ₹85,000       │ ₹42,350       │ ₹42,650       │ 50.18%       │     │
│  │ 💰            │ 💸            │ 💵            │ 📈           │     │
│  └───────────────┴───────────────┴───────────────┴──────────────┘     │
│                                                                          │
│  Income Breakdown                                                        │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  Category              Amount      %      Transactions          │    │
│  │  ─────────────────────────────────────────────────────────      │    │
│  │  💼 Salary             ₹85,000    100%          1              │    │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━                       │    │
│  │                                                                 │    │
│  │  Total Income: ₹85,000                                          │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Expense Breakdown (Top Categories)                                      │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  Category              Amount      %      Transactions  Avg     │    │
│  │  ─────────────────────────────────────────────────────────────  │    │
│  │  🏠 Housing            ₹25,000    59.0%         1       ₹25,000│    │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━         │    │
│  │                                                                 │    │
│  │  🍔 Food & Dining      ₹8,500     20.1%        12       ₹708   │    │
│  │  ━━━━━━━━━━━━━━━━━━                                            │    │
│  │                                                                 │    │
│  │  🚗 Transport          ₹3,200      7.5%         8       ₹400   │    │
│  │  ━━━━━━                                                         │    │
│  │                                                                 │    │
│  │  💡 Utilities          ₹1,800      4.2%         3       ₹600   │    │
│  │  ━━━                                                            │    │
│  │                                                                 │    │
│  │  🎬 Entertainment      ₹1,650      3.9%         5       ₹330   │    │
│  │  ━━━                                                            │    │
│  │                                                                 │    │
│  │  🏥 Healthcare         ₹1,200      2.8%         2       ₹600   │    │
│  │  ━━                                                             │    │
│  │                                                                 │    │
│  │  [View All Categories]                                          │    │
│  │                                                                 │    │
│  │  Total Expenses: ₹42,350                                        │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Monthly Trend (Last 6 Months)                                           │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │         Income        Expenses      Savings                     │    │
│  │  Jun    ₹80,000       ₹45,000       ₹35,000                    │    │
│  │  Jul    ₹80,000       ₹42,000       ₹38,000                    │    │
│  │  Aug    ₹85,000       ₹48,000       ₹37,000                    │    │
│  │  Sep    ₹85,000       ₹44,000       ₹41,000                    │    │
│  │  Oct    ₹85,000       ₹46,000       ₹39,000                    │    │
│  │  Nov    ₹85,000       ₹42,350       ₹42,650 ⭐ Best Month!     │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Actions: [📥 Download PDF] [📧 Email Report] [📤 Share]                │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🔔 Notifications Panel

```
┌──────────────────────────────────────┐
│  🔔 Notifications (3 unread)    ✕    │
├──────────────────────────────────────┤
│                                       │
│  Today                                │
│  ┌─────────────────────────────────┐ │
│  │ ⚠️ Budget Alert                 │ │
│  │ Food & Dining budget at 92.5%   │ │
│  │ 2 hours ago                      │ │
│  └─────────────────────────────────┘ │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │ 📅 Recurring Payment Due        │ │
│  │ Netflix (₹799) due in 3 days    │ │
│  │ 5 hours ago                      │ │
│  └─────────────────────────────────┘ │
│                                       │
│  Yesterday                            │
│  ┌─────────────────────────────────┐ │
│  │ 💰 Large Transaction            │ │
│  │ Rent payment ₹25,000 processed  │ │
│  │ Yesterday at 10:30 AM            │ │
│  └─────────────────────────────────┘ │
│                                       │
│  Nov 20                               │
│  ┌─────────────────────────────────┐ │
│  │ ℹ️ Budget Period Ending         │ │
│  │ Monthly budget ends in 8 days   │ │
│  │ Nov 20, 2025                     │ │
│  └─────────────────────────────────┘ │
│                                       │
│  [Mark All as Read] [Settings]        │
│                                       │
└──────────────────────────────────────┘
```

---

## 🔄 Recurring Payments View

```
┌─────────────────────────────────────────────────────────────────────────┐
│  🔄 RECURRING PAYMENTS                                  + Add Recurring   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Upcoming Payments (Next 30 Days)                                        │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  📅 Due in 3 days - Nov 25, 2025                               │    │
│  │  🎬 Netflix Subscription                              ₹799.00   │    │
│  │  Account: Primary Savings  |  Category: Entertainment           │    │
│  │  Frequency: Monthly  |  Auto-Pay: ✅ Enabled                    │    │
│  │  [Edit] [Deactivate] [Pay Now]                                  │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  📅 Due in 6 days - Nov 28, 2025                               │    │
│  │  🛒 Amazon Prime                                     ₹1,499.00  │    │
│  │  Account: Primary Savings  |  Category: Shopping                │    │
│  │  Frequency: Monthly  |  Auto-Pay: ✅ Enabled                    │    │
│  │  [Edit] [Deactivate] [Pay Now]                                  │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  📅 Due in 15 days - Dec 7, 2025                               │    │
│  │  💡 Electricity Bill                                 ₹1,200.00  │    │
│  │  Account: Primary Savings  |  Category: Utilities               │    │
│  │  Frequency: Monthly  |  Auto-Pay: ❌ Disabled                   │    │
│  │  [Edit] [Activate Auto-Pay] [Pay Now]                           │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Payment History (Last 3 Months)                                         │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  Date       Payment Name            Amount      Status          │    │
│  │  ──────────────────────────────────────────────────────────     │    │
│  │  Nov 10     Netflix                 ₹799.00     ✅ Paid        │    │
│  │  Nov 10     Amazon Prime            ₹1,499.00   ✅ Paid        │    │
│  │  Nov 7      Electricity Bill        ₹1,200.00   ✅ Paid        │    │
│  │  Oct 10     Netflix                 ₹799.00     ✅ Paid        │    │
│  │  Oct 10     Amazon Prime            ₹1,499.00   ✅ Paid        │    │
│  │                                                                 │    │
│  │  [View Full History]                                            │    │
│  └────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Monthly Summary                                                         │
│  • Total Recurring: ₹3,498/month                                        │
│  • Active Subscriptions: 3                                              │
│  • Auto-Pay Enabled: 2                                                  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🎨 Design System

### Color Palette

**Primary Colors:**
- Primary Blue: `#007BFF`
- Success Green: `#28A745`
- Warning Yellow: `#FFC107`
- Danger Red: `#DC3545`
- Info Cyan: `#17A2B8`

**Background Colors:**
- Light Background: `#F8F9FA`
- Card Background: `#FFFFFF`
- Border Gray: `#DEE2E6`

**Text Colors:**
- Primary Text: `#212529`
- Secondary Text: `#6C757D`
- Muted Text: `#ADB5BD`

### Typography

**Font Family:**
- Primary: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto

**Font Sizes:**
- Heading 1: 32px (bold)
- Heading 2: 24px (bold)
- Heading 3: 18px (semibold)
- Body: 16px (regular)
- Small: 14px (regular)
- Caption: 12px (regular)

### Icons

**Icon Set:** Material Design Icons or Font Awesome

**Common Icons:**
- 🏦 Banks
- 💳 Credit Cards
- 💵 Cash
- 📱 Digital Wallets
- 🍔 Food
- 🚗 Transport
- 🏠 Housing
- 💡 Utilities
- 🎬 Entertainment
- 💰 Income
- 💸 Expense
- ⚠️ Warning
- ✅ Success

---

## 📱 Responsive Design

### Mobile View (< 768px)

```
┌────────────────────┐
│ 🏦 Finance Tracker │
│                    │
│  💰 Total Balance  │
│     ₹1,25,000     │
│     +2.5% ↑       │
│                    │
│  📊 This Month     │
│  Income: ₹85,000  │
│  Expense: ₹42,350 │
│  Savings: ₹42,650 │
│                    │
│  🍕 Top Categories │
│  Housing: ₹25,000 │
│  Food: ₹8,500     │
│  Transport: ₹3,200│
│                    │
│  📋 Recent         │
│  🛒 Grocery -₹500 │
│  💰 Salary +₹85k  │
│  ⛽ Fuel -₹1,200  │
│                    │
│  [➕ Add]          │
│                    │
└────────────────────┘
```

**Mobile Navigation:**
- Bottom Tab Bar: Dashboard, Transactions, Add (+), Budgets, More
- Hamburger menu for secondary options
- Swipe gestures for navigation

---

## 🎯 Key UI/UX Principles

**1. Visual Hierarchy:**
- Most important info (balance) at top
- Clear section separation
- Consistent spacing

**2. Color Psychology:**
- Green: Income, success, on-track
- Red: Expense, warning, exceeded
- Blue: Neutral, informational
- Yellow: Caution, alerts

**3. Progressive Disclosure:**
- Show summary first
- Details available on click
- Drill-down navigation

**4. Real-Time Feedback:**
- Instant balance updates
- Loading indicators
- Success/error messages
- Toast notifications

**5. Accessibility:**
- High contrast text
- Large touch targets (44px minimum)
- Screen reader support
- Keyboard navigation

---

**This dashboard design ensures users can quickly understand their financial status and take action efficiently.**
