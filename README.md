Income Expense Tracker Readme
Income & Expense Tracker

A simple Python CLI tool to track, manage, and analyze personal income and expenses. Transactions are stored in CSV files, and month-wise summaries are generated for easy financial review.

Features

Add Transactions: Record daily income or expenses with date and type.

View Balance: Check the current balance from all transactions.

View Total Income/Expense: See cumulative totals for income or expenses.

Month-wise Analysis: Generate monthly summaries of income and expenses.

CSV Storage: Transactions are saved in data.csv; summaries are saved in summary.csv.

Simple CLI Interface: Easy to use with clear menu options.

Installation

Clone the repository:

git clone <your-repo-link>

Install dependencies:

pip install pandas

Run the main script:

python main.py

The script will automatically create data.csv if it doesn’t exist.

Usage

Run the script:

python main.py

Choose an option from the menu:

1: Add a new transaction (Income/Expense)

2: View current balance

3: View total income

4: View total expense

5: Generate month-wise analysis and save summary

6: Exit the program

For adding transactions, input:

Amount (integer)

Type (Income or Expense)

Date (MM/DD/YYYY format)

Project Structure
Project_6/
│
├─ main.py           # Main script with classes and CLI logic
├─ data.csv          # CSV storing transactions
├─ summary.csv       # CSV storing month-wise summaries
Future Improvements

Add data visualization (charts using Matplotlib).

Filter transactions by categories or date ranges.

Export reports to Excel or PDF.

Multi-user support with authentication.

License

MIT License
