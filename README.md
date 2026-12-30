# Smart Expense Tracker Application

A Python-based **Smart Expense Tracker Application** that helps users log, categorize, analyze, and visualize their spending patterns. This project integrates **Control Structures**, **Arrays**, **Object-Oriented Programming (OOP)**, **NumPy**, **Pandas**, **Matplotlib**, and **Seaborn**.

## Features

- **Expense Input & Validation:** Accepts date, amount, category, and description with strict input validation (positive amounts, valid `YYYY-MM-DD` dates, and allowed categories).
- **OOP Architecture (`ExpenseTracker` class):**
  - `add_expense(date, amount, category, description)` — Logs and saves new expenses to `expenses.csv`.
  - `get_summary()` — Calculates total, average, highest, lowest, and category-wise spending using NumPy.
  - `filter_expenses(condition)` — Filters records by category, date range, or amount range.
  - `generate_report()` — Displays monthly average spending, top spending category, top spending month, and monthly trends.
- **Data Handling & Cleaning (Pandas):** Automatically creates a sample `expenses.csv` if missing, cleans invalid entries, and sorts data chronologically.
- **Data Visualization (Matplotlib & Seaborn):** Generates a 2×2 dashboard featuring:
  1. **Bar Chart:** Total expenses by category
  2. **Line Graph:** Spending trends over time
  3. **Pie Chart:** Proportional spending distribution by category
  4. **Histogram:** Frequency distribution of expense amounts

## Project Structure

├── expense_tracker.py   # Main Python application
├── expenses.csv         # Sample expense dataset (auto-generated if missing)
└── README.md            # Project documentation

## Requirements

- Python 3.8+
- Required libraries: `numpy`, `pandas`, `matplotlib`, `seaborn`

Install dependencies using:

pip install numpy pandas matplotlib seaborn


## Dataset Format (`expenses.csv`)

| Column | Description | Example |
| :--- | :--- | :--- |
| `Date` | Date of expense (`YYYY-MM-DD`) | `2026-01-05` |
| `Amount` | Positive numeric value | `450.00` |
| `Category` | Expense category | `Food`, `Transport`, `Utilities`, `Entertainment`, `Shopping`, `Health`, `Other` |
| `Description` | Brief note about the expense | `Grocery shopping` |