import sqlite3

class ExpenseTracker:

    def __init__(self):
        self.conn = sqlite3.connect("expense.db")
        self.cursor = self.conn.cursor()
        self.create_table()
    
    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_price REAL NOT NULL
        )
        """)
        self.conn.commit()
    
    def add_expense(self):
        item_name = input("Enter Item Name: ")
        quantity = int(input("Enter Quantuty: "))
        unit_price = float(input("Enter Unit Price: "))

        total_price = quantity * unit_price
        
        self.cursor.execute("""
        INSERT INTO expenses(item_name, quantity, unit_price, total_price) 
        VALUES(?, ?, ?, ?)
        """, (item_name, quantity, unit_price, total_price))
      
        self.conn.commit()
        print("Expense Added Sucessfully!")
    
    def view_expenses(self):
        self.cursor.execute("SELECT * FROM expenses")
        records = self.cursor.fetchall()

        if not records:
            print("No expense found.")
            return
        
        print("\n-----Expense List-----")
        for row in records:
            print(
                f"ID:{row[0]} | "
                f"Item:{row[1]} | "
                f"Quantity:{row[2]} | " 
                f"Unit Price: Rs.{row[3]} | "
                f"Total Price: Rs.{row[4]} | "
            )
    def update_expense(self):
        expense_id = int(input("Enter Expense ID to Update: "))

        quantity = int(input("Enter New Quantity: "))
        unit_price = float(input("Enter New Price: "))

        total_price = quantity * unit_price

        self.cursor.execute("""
        UPDATE expenses
        SET quantity=?, unit_price=?, total_price=?
        WHERE id=?
        """,(quantity, unit_price, total_price, expense_id))

        self.conn.commit()
        if self.cursor.rowcount > 0:
            print("Expense Updated Sucessfully!")
        else:
            print("Expense ID not found.")
        
    def delete_expense(self):
        expense_id = int(input("Enter Expense ID to Delete: "))

        self.cursor.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        self.conn.commit()

        if self.cursor.rowcount > 0:
            print("Expense Deleted Successfully!")
        else:
            print("Expense ID not found.")

    def calculate_total_expense(self):
        self.cursor.execute("SELECT SUM(total_price) FROM expenses")
        total = self.cursor.fetchone()[0]

        if total is None:
            total = 0

        print(f"\nTotal Expense = Rs.{total}")

    def close_connection(self):
        self.conn.close()


# Main Program
tracker = ExpenseTracker()

while True:
    print("\n===== Daily Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Calculate Total Expense")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        tracker.add_expense()

    elif choice == "2":
        tracker.view_expenses()

    elif choice == "3":
        tracker.update_expense()

    elif choice == "4":
        tracker.delete_expense()

    elif choice == "5":
        tracker.calculate_total_expense()

    elif choice == "6":
        tracker.close_connection()
        print("Thank You!")
        break

    else:
        print("Invalid choice! Please try again.")