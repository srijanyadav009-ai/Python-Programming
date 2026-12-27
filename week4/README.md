# Expense Tracker - Week 4 Mini Project

A small command-line expense tracker written in Python. Expenses are saved to a CSV file, so the data is still there the next time the program runs.

## Features

- Add an expense (date, category, amount) with input checking
- View all expenses in a table
- See the total spent per category
- Monthly summary: total spent, highest category and average per day
- Data saved to `expenses.csv` and loaded automatically at start
- Menu option to load 15 sample expenses

## Files

- `expense_tracker.py` - the full program
- `sample_expenses.csv` - 15 sample expenses (December 2026)

## Sample Output (monthly summary for 2026-12)

```
--- Summary for 2026-12 ---
Total spent       : Rs. 7200.00
Highest category  : Shopping (Rs. 2300.00)
Average per day   : Rs. 232.26
```

## Total Spent per Category (sample data)

```
  Shopping        Rs. 2300.00
  Bills           Rs. 1550.00
  Education       Rs. 1200.00
  Food            Rs. 1110.00
  Entertainment   Rs. 750.00
  Transport       Rs. 290.00
```

## How to Run

Open `expense_tracker.py` in Google Colab or any Python 3 environment and run it. Choose option 5 to load the sample expenses.

**Colab Link:** PASTE YOUR COLAB LINK HERE

## Concepts Used

Functions, lists, tuples, dictionaries, CSV file handling, try-except, datetime and calendar modules, menu loop

## What I Learned and Next Features

Learned: CSV file handling, splitting code into functions, grouping data with dictionaries, input validation, working with dates.
Next: edit/delete expenses, monthly budget warning, charts with matplotlib.
