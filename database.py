import sqlite3

class ExpenseDatabase:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            amount REAL,
            category TEXT,
            description TEXT
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def add_expense(self, amount, category, description):
        query = "INSERT INTO expenses (amount, category, description) VALUES (?, ?, ?)"
        self.conn.execute(query, (amount, category, description))
        self.conn.commit()

    def delete_expense(self, description):
        query = "DELETE FROM expenses WHERE description = ?"
        self.conn.execute(query, (description,))
        self.conn.commit()

    def fetch_all(self):
        query = "SELECT * FROM expenses"
        return self.conn.execute(query).fetchall()
