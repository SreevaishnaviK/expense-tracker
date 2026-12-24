# Expense Tracker

A small command-line expense tracker built with Python's standard library.

## Project structure

```text
expense_tracker/
├── main.py
├── README.md
└── data/
    └── expenses.csv
```

## Requirements

- Python 3.8 or newer
- No third-party packages required

## Run

From the project folder, run:

```bash
python main.py
```

The program loads `data/expenses.csv`, prints basic checks for the loader and
calculation functions, and then displays a menu:

1. Show all expenses
2. Show totals by category
3. Show the biggest expense
4. Show totals by month (`YYYY-MM`)
5. Quit

## CSV format

The CSV file uses these columns:

`date,category,description,amount`

Amounts are converted to `float` when the file is loaded.
