import csv
import os
from datetime import date, datetime

FILENAME = "expenses.csv"
FIELDS = ["date", "amount", "category", "description"]

def get_int(prompt, low, high):
    while True:
        text = input(prompt)
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if number < low or number > high:
            print(f"Please enter a number from {low} to {high}.")
            continue
        return number

def add_expense(amount, category, description):
    file_exists = os.path.exists(FILENAME)  #check if the file exists
    with open(FILENAME, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": date.today().isoformat(),
            "amount": amount,
            "category": category,
            "description": description,
        })

def load_expenses():
    if not os.path.exists(FILENAME):
        return []
    expenses = []
    with open(FILENAME, newline="") as f:
        reader = csv.DictReader(f)
        for line_number, row in enumerate(reader, start=2):
            try:
                row["amount"] = float(row["amount"])
            except (ValueError, KeyError, TypeError):
                print(f"Skipping bad row on line {line_number}.")
                continue
            expenses.append(row)
    return expenses

def monthly_total(expenses, year, month):
    total = 0
    for e in expenses:
        d = datetime.strptime(e["date"], "%Y-%m-%d")
        if d.year == year and d.month == month:
            total += e["amount"]
    return total

def totals_by_category(expense):
    totals = {}
    for k in expense:
        category = k['category']
        totals[category] = totals.get(category, 0) + k['amount']
    return totals

def total_by_category(expense):
    return totals_by_category(expense)

def get_category_from_user():
    while True:
        category = input("Category: ").strip().lower()
        if not category:
            print("Category can't be empty.")
            continue
        return category