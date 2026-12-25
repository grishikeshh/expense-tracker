import sqlite3
from datetime import date

class Expense:
    def __init__(self, amount, category, note, expense_date=None):
        self.amount = amount
        self.category = category
        self.note = note
        self.date = expense_date or str(date.today())

class ExpenseManager:
    def __init__(self, db_name="expenses.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                note TEXT
            )""")
        self.conn.commit()

    def add(self, e):
        self.conn.execute(
            "INSERT INTO expenses (date, amount, category, note) VALUES (?, ?, ?, ?)",
            (e.date, e.amount, e.category, e.note))
        self.conn.commit()

    def all(self):
        return self.conn.execute(
            "SELECT id, date, amount, category, note FROM expenses ORDER BY date, id"
        ).fetchall()

    def delete(self, expense_id):
        cur = self.conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.conn.commit()
        return cur.rowcount > 0

    def total(self):
        return self.conn.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses").fetchone()[0]

    def total_by_category(self):
        return self.conn.execute(
            "SELECT category, SUM(amount) FROM expenses GROUP BY category").fetchall()

    def monthly_total(self, month):          
        return self.conn.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE date LIKE ?",
            (month + "%",)).fetchone()[0]

    def exp_by_cat(self,cat):
        return self.conn.execute("SELECT COALESCE(SUM(amount),0) FROM expenses WHERE category=?", (cat,)).fetchone()[0]

    def close(self):
        self.conn.close()

def main():
    manager = ExpenseManager()
    while True:
        print("\n1. Add  2. View  3. Delete  4. Total  5. By category  6. Monthly total  7. Expenses in a category 8. Exit")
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
            rows = manager.all()
            if not rows:
                print("No expenses yet.")
            for id_, d, amt, cat, note in rows:
                print(f"[{id_}] {d} | {cat} | Rs.{amt} | {note}")
        elif choice == "3":
            try:
                expense_id = int(input("ID to delete: "))
            except ValueError:
                print("Invalid ID.")
                continue
            print("Deleted." if manager.delete(expense_id) else "No such ID.")
        elif choice == "4":
            print(f"Total: Rs.{manager.total()}")
        elif choice == "5":
            for cat, amt in manager.total_by_category():
                print(f"{cat}: Rs.{amt}")
        elif choice == "6":
            month = input("Month (YYYY-MM): ").strip()
            print(f"Total for {month}: Rs.{manager.monthly_total(month)}")
        elif choice=="7":
            cat=input("Enter the category:").strip()
            print(f"Expenses for the {cat}={manager.exp_by_cat(cat)}")
        elif choice == "8":
            manager.close()
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()