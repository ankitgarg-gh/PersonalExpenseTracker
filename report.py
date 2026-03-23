from tabulate import tabulate

def generate_report(db):
    expenses = db.fetch_all()
    if not expenses:
        print("No expenses found.")
        return

    table = [[row[1], row[2], row[3]] for row in expenses]
    print(tabulate(table, headers=["Amount", "Category", "Description"], tablefmt="grid"))
