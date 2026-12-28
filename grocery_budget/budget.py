
from db_connection import get_connection


class Budgetplanner:

    def set_budget(self, category, amount):
        conn = get_connection()

        if conn:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO category_budgets (category, budget_amount)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE budget_amount = %s
                """,
                (category, amount, amount)
            )

            conn.commit()
            cursor.close()
            conn.close()

    def get_budget(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor(dictionary=True)

            cursor.execute(
                "SELECT * FROM category_budgets ORDER BY category"
            )

            result = cursor.fetchall()

            cursor.close()
            conn.close()

            return result

        return []

    def get_category_status(self):
        conn = get_connection()

        if conn:
            cursor = conn.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT
                    cb.category,
                    cb.budget_amount,
                    COALESCE(SUM(gi.total_price), 0) AS spent
                FROM category_budgets cb
                LEFT JOIN grocery_items gi
                    ON LOWER(cb.category) = LOWER(gi.category)
                GROUP BY cb.id, cb.category, cb.budget_amount
                ORDER BY cb.category
                """
            )

            result = cursor.fetchall()

            cursor.close()
            conn.close()

            return result

        return []
