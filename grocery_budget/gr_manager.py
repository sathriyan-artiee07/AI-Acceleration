
from db_connection import get_connection
from grocery_item import GroceryItem

class GroceryManager:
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
            print("Item added successfully!")
            cursor.close()
            conn.close()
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
                print("Item removed successfully!")
            else:
                print("Item not found!")
            cursor.close()
            conn.close()
    def print_items(self):
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM grocery_items")
            rows = cursor.fetchall()
            if not rows:
                print("No grocery items found!")
            else:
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
