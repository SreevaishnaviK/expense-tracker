# Expense Tracker — Week 2

An object-oriented command-line expense tracker built with Python's standard library.

## Project structure
- `main.py` — menu and user interaction
- `tracker.py` — `Expense` and `ExpenseTracker` classes
- `storage.py` — CSV loading/saving and JSON export
- `data/expenses.csv` — sample expense data
- `report.json` — generated category report

## Run
Requires Python 3.8 or newer. No third-party packages are needed.

```bash
python main.py
```

## Features
- Load CSV rows and skip blank or invalid amounts, reporting the skipped count
- Normalise category whitespace and capitalisation
- Show all expenses, total spending, category totals and biggest expense
- Add expenses with amount validation and save them to CSV
- Search descriptions without case sensitivity
- Export category totals to `report.json`
