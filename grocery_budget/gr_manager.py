
from db_connection import get_connection
from grocery_item import GroceryItem


class GroceryManager:

    # Add grocery item
    def add(self, item):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            query = """
                INSERT INTO grocery_items
                (name, category, quantity, unit, price_per_unit, total_price)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                item.name,
                item.category,
                item.quantity,
                item.unit,
                item.price_per_unit,
                item.amount()
            )

            cursor.execute(query, values)
            conn.commit()

            cursor.close()
            conn.close()

    # Remove grocery item
    def remove(self, name):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT id FROM grocery_items WHERE name = %s LIMIT 1",
                (name,)
            )

            result = cursor.fetchone()

            if result:
                cursor.execute(
                    "DELETE FROM grocery_items WHERE id = %s",
                    (result[0],)
                )

                conn.commit()

            cursor.close()
            conn.close()

    # Display grocery items in terminal
    def print_items(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM grocery_items")
            rows = cursor.fetchall()

            for row in rows:
                item = GroceryItem(
                    row[1],
                    row[2],
                    float(row[3]),
                    row[4],
                    float(row[5])
                )

                item.print_item()
                print("------------------")

            cursor.close()
            conn.close()

    # Calculate total expenses
    def total_amount(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COALESCE(SUM(total_price), 0) FROM grocery_items"
            )

            total = cursor.fetchone()[0]

            cursor.close()
            conn.close()

            return float(total)

        return 0

    # Get grocery items for Streamlit
    def get_items(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor(dictionary=True)

            cursor.execute("SELECT * FROM grocery_items")
            rows = cursor.fetchall()

            cursor.close()
            conn.close()

            return rows

        return []
