from flask import Flask, render_template, request, redirect
import csv
from datetime import datetime

app = Flask(__name__)

FILE_NAME = 'expenses.csv'
STARTING_BALANCE = 50000.0

# Initialize CSV
def initialize_file():
    try:
        with open(FILE_NAME, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Date', 'Item', 'Amount'])
    except FileExistsError:
        pass

# Read expenses
def read_expenses():
    expenses = []
    total = 0
    try:
        with open(FILE_NAME, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['Amount'] = float(row['Amount'])
                total += row['Amount']
                expenses.append(row)
    except FileNotFoundError:
        pass
    return expenses, total, STARTING_BALANCE - total

# Add expense
def add_expense(item, amount):
    with open(FILE_NAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime('%Y-%m-%d'), item, amount])

@app.route('/')
def index():
    expenses, total, balance = read_expenses()
    return render_template('index.html', expenses=expenses, total=total, balance=balance)

@app.route('/add', methods=['POST'])
def add():
    item = request.form['item']
    amount = float(request.form['amount'])
    add_expense(item, amount)
    return redirect('/')

if __name__ == '__main__':
    initialize_file()
    app.run(debug=True)
