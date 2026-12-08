"""Define the MySQLPersistenceWrapper class."""

from mysql.connector.pooling import MySQLConnectionPool


class MySQLPersistenceWrapper:
    """Save and read expenses in MySQL."""

    def __init__(self, config: dict) -> None:
        self._db_config = config["db"]
        self._db_pool = MySQLConnectionPool(
            pool_name=self._db_config["pool"]["pool_name"],
            pool_size=self._db_config["pool"]["pool_size"],
            pool_reset_session=self._db_config["pool"]["pool_reset_session"],
            connection_timeout=self._db_config["pool"]["connection_timeout"],
            autocommit=self._db_config["pool"]["autocommit"],
            host=self._db_config["connection"]["host"],
            port=self._db_config["connection"]["port"],
            database=self._db_config["connection"]["database"],
            user=self._db_config["connection"]["user"],
            password=self._db_config["connection"]["password"],
        )

        # SQL query constants
        self._SELECT_ALL_EXPENSES = \
            f"SELECT expenses.id, expenses.`date`, categories.category, " \
            f"expenses.description, expenses.amount " \
            f"FROM expenses " \
            f"JOIN categories ON expenses.fk_category = categories.id"

        self._INSERT_EXPENSE = \
            f"INSERT INTO expenses (fk_category, `date`, description, amount) " \
            f"SELECT id, %s, %s, %s FROM categories WHERE category = %s"

    def get_all_expenses(self):
        """Read all expenses from MySQL."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor(prepared=True) as cursor:
                    cursor.execute(self._SELECT_ALL_EXPENSES)
                    results = cursor.fetchall()
                    return self._populate_expense_list(results)
        except Exception as e:
            print(f"Problem accessing database: {e}")
            return []

    def create_expense(self, expense):
        """Save one new expense in MySQL."""
        try:
            with self._db_pool.get_connection() as connection:
                with connection.cursor(prepared=True) as cursor:
                    cursor.execute(self._INSERT_EXPENSE,
                                   (expense["date"], expense["description"],
                                    expense["amount"], expense["category"]))
                    connection.commit()
                    return cursor.rowcount
        except Exception as e:
            print(f"Problem accessing database: {e}")
            return 0

    # Private utility methods

    def _populate_expense_list(self, results):
        """Turn MySQL rows into the same dictionaries the JSON file uses."""
        expense_list = []
        for row in results:
            expense_list.append({
                "date": str(row[1]),
                "category": row[2],
                "description": row[3],
                "amount": float(row[4]),
            })
        return expense_list