import csv
import os

FILE = "expenses.csv"


# create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "type", "amount"])


while True:
    print("\n=== Expense Tracker ===")
    print("1. Add entry")
    print("2. Show summary")
    print("3. Exit")

    choice = input("Enter choice: ")

    # ---------------- Add entry ----------------
    if choice == "1":
        date = input("Date (YYYY-MM-DD): ")
        t = input("income/expense: ")
        amount = input("Amount: ")

        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([date, t, amount])

        print("Saved!")

    # ---------------- Summary ----------------
    elif choice == "2":
        income = 0
        expense = 0

        with open(FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["type"] == "income":
                    income += float(row["amount"])
                else:
                    expense += float(row["amount"])

        print("Income :", income)
        print("Expense:", expense)
        print("Balance:", income - expense)

    # ---------------- Exit ----------------
    elif choice == "3":
        break

    else:
        print("Invalid choice")