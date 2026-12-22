import json
import os
from datetime import date

FILE="expenses.json"

def load_expenses():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE) as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses,f,indent=2)

def add_expense(expenses):
    try:
        amount=float(input("Amount:"))
    except ValueError:
        print("Invalid amount")
        return
    category = input("Category(food/travel/books/other):").strip().lower()
    note = input("Note:").strip()
    expenses.append({
        "date":str(date.today()),
        "amount":amount,
        "category":category,
        "note":note,
    })
    save_expenses(expenses)
    print("Expense added")

def view_expenses(expenses):
    if not expenses:
        print("No expenses yet")
        return
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['date']} | {e['category']} | Rs.{e['amount']} | {e['note']}")

def total_expenses(expenses):
    if not expenses:
        print("Total=0")
        return
    total=sum(e["amount"] for e in expenses)
    print("Total=", total)

def del_expense(expenses):
    if not expenses:
        print("No expenses to delete")
        return
    try:
        index = int(input("Enter the index of the item to be popped: "))
    except ValueError:
        print("Invalid index")
        return
    if not (1 <= index <= len(expenses)):
        print("Index out of range")
        return
    expenses.pop(index - 1)
    save_expenses(expenses)
    print("Expense deleted")

def main():
    expenses=load_expenses()
    while True:
        print("\n1. Add expense\n2. View expenses\n3. Exit\n4. Total expenses\n5. Delete expense")
        choice=input("Choose:").strip()
        if choice=="1":
            add_expense(expenses)
        elif choice=="2":
            view_expenses(expenses)
        elif choice=="3":
            break
        elif choice=="4":
            total_expenses(expenses)
        elif choice=="5":
            del_expense(expenses)
        else:
            print("Invalid choice")

main()