
from db_connection import get_connection

class Budgetplanner:
    def set_budget(self, amount):
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM budget LIMIT 1")
            result = cursor.fetchone()
            if result:
                cursor.execute(
                    "UPDATE budget SET budget_amount = %s WHERE id = %s",
                    (amount, result[0])
                )
            else:
                cursor.execute(
                    "INSERT INTO budget (budget_amount) VALUES (%s)",
                    (amount,)
                )
            conn.commit()
            print("Budget saved successfully!")
            cursor.close()
            conn.close()
    def get_budget(self):
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT budget_amount FROM budget ORDER BY id LIMIT 1"
            )
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            if result:
                return float(result[0])
        return 0
    def check_budget(self, total_amount):
        current_budget = self.get_budget()
        print("Your budget:", current_budget)
        print("Total expenses:", total_amount)
        if total_amount <= current_budget:
            print("You are within your budget!")
            print(
                "Remaining balance:",
                current_budget - total_amount
            )
        else:
            print("Budget exceeded!")
            print(
                "Extra amount:",
                total_amount - current_budget
            )
