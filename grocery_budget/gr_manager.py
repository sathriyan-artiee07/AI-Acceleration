
from db_connection import get_connection
from grocery_item import GroceryItem


class GroceryManager:

    def add(self, item):
        conn = get_connection()

        if conn:
            cursor = None

            try:
                cursor = conn.cursor(buffered=True)

                cursor.execute(
                    """
                    SELECT id, quantity
                    FROM grocery_items
                    WHERE LOWER(name) = LOWER(%s)
                    LIMIT 1
                    """,
                    (item.name,)
                )

                result = cursor.fetchone()
                cursor.close()

                cursor = conn.cursor()

                if result:
                    item_id = result[0]
                    old_quantity = float(result[1])

                    new_quantity = old_quantity + item.quantity
                    total_price = new_quantity * item.price_per_unit

                    cursor.execute(
                        """
                        UPDATE grocery_items
                        SET quantity = %s,
                            price_per_unit = %s,
                            total_price = %s
                        WHERE id = %s
                        """,
                        (
                            new_quantity,
                            item.price_per_unit,
                            total_price,
                            item_id
                        )
                    )

                else:
                    cursor.execute(
                        """
                        INSERT INTO grocery_items
                        (name, category, quantity, unit,
                         price_per_unit, total_price)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """,
                        (
                            item.name,
                            item.category,
                            item.quantity,
                            item.unit,
                            item.price_per_unit,
                            item.amount()
                        )
                    )

                conn.commit()

            finally:
                if cursor:
                    cursor.close()

                conn.close()

    def remove(self, name):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            try:
                cursor.execute(
                    """
                    DELETE FROM grocery_items
                    WHERE LOWER(name) = LOWER(%s)
                    """,
                    (name,)
                )

                conn.commit()

            finally:
                cursor.close()
                conn.close()

    def print_items(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            try:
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

            finally:
                cursor.close()
                conn.close()

    def total_amount(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            try:
                cursor.execute(
                    """
                    SELECT COALESCE(SUM(total_price), 0)
                    FROM grocery_items
                    """
                )

                total = cursor.fetchone()[0]

                return float(total)

            finally:
                cursor.close()
                conn.close()

        return 0

    def get_items(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor(dictionary=True)

            try:
                cursor.execute("SELECT * FROM grocery_items")
                rows = cursor.fetchall()

                return rows

            finally:
                cursor.close()
                conn.close()

        return []
