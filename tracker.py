import argparse
from database import ExpenseDatabase
from report import generate_report

def main():
    parser = argparse.ArgumentParser(description="Personal Expense Tracker")
    parser.add_argument("action", choices=["add", "delete", "report"], help="Action to perform")
    parser.add_argument("--amount", type=float, help="Expense amount")
    parser.add_argument("--category", type=str, help="Expense category")
    parser.add_argument("--description", type=str, help="Expense description")
    args = parser.parse_args()

    db = ExpenseDatabase("expenses.db")

    if args.action == "add":
        if args.amount and args.category:
            db.add_expense(args.amount, args.category, args.description)
            print("Expense added successfully.")
        else:
            print("Amount and category are required to add an expense.")
    elif args.action == "delete":
        db.delete_expense(args.description)
        print("Expense deleted successfully.")
    elif args.action == "report":
        generate_report(db)

if __name__ == "__main__":
    main()
