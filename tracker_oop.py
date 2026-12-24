import json
import os
from datetime import date

class Expense:
    def __init__(self,amount,category,note,expense_date=None):
        self.amount=amount
        self.category=category
        self.note=note
        self.date=expense_date or str(date.today())

    def to_dict(self):
        return {
            "date":self.date,
            "amount":self.amount,
            "category":self.category,
            "note":self.note,
        }

    @classmethod
    def from_dict(cls,d):
        return cls(d["amount"], d["category"], d["note"], d["date"])

    def __str__(self):
        return f"{self.date} | {self.amount} | {self.category} | {self.note}"

class ExpenseManager:
    def __init__(self,filename="expenses.json"):
        self.filename=filename
        self.expenses=[]
        self.load()

    def load(self):
        if not os.path.exists(self.filename):
            return
        try:
            with open(self.filename) as f:
                self.expenses = [Expense.from_dict(d) for d in json.load(f)]
        except (json.JSONDecodeError, KeyError):
            self.expenses = []

    def save(self):
        with open(self.filename, "w") as f:
            json.dump([e.to_dict() for e in self.expenses], f, indent=2)

    def add(self, expense):
        self.expenses.append(expense)
        self.save()

    def delete(self, number):
        if 1 <= number <= len(self.expenses):
            removed = self.expenses.pop(number - 1)
            self.save()
            return removed
        return None

    def total(self):
        return sum(e.amount for e in self.expenses)

    def total_by_category(self):
        result = {}
        for e in self.expenses:
            result[e.category] = result.get(e.category, 0) + e.amount
        return result

    def total_by_month(self, month):
        return sum(e.amount for e in self.expenses if e.date.startswith(month))

def main():
    manager = ExpenseManager()
    while True:
        print("\n1. Add  2. View  3. Delete  4. Total  5. By category  6. By month 7. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount.")
                continue
            category = input("Category: ").strip().lower()
            note = input("Note: ").strip()
            manager.add(Expense(amount, category, note))
            print("Added.")
        elif choice == "2":
            if not manager.expenses:
                print("No expenses yet.")
            for i, e in enumerate(manager.expenses, start=1):
                print(f"{i}. {e}")
        elif choice == "3":
            try:
                n = int(input("Number to delete: "))
            except ValueError:
                print("Invalid number.")
                continue
            removed = manager.delete(n)
            print(f"Deleted: {removed}" if removed else "No such expense.")
        elif choice == "4":
            print(f"Total: Rs.{manager.total()}")
        elif choice == "5":
            for cat, amt in manager.total_by_category().items():
                print(f"{cat}: Rs.{amt}")
        elif choice == "6":
            month = input("Month (YYYY-MM): ").strip()
            if not month:
                print("Invalid month.")
                continue
            print(f"Total for {month}: Rs.{manager.total_by_month(month)}")
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()