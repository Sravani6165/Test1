from config.database import get_connection


class ReportService:

    def highest_salary(self):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT *
        FROM employee
        ORDER BY salary DESC
        LIMIT 1
        """

        cursor.execute(query)

        print(cursor.fetchone())

        cursor.close()
        conn.close()

    def average_salary(self):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT AVG(salary)
        FROM employee
        """

        cursor.execute(query)

        print(cursor.fetchone())

        cursor.close()
        conn.close()

    def employee_count_by_department(self):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        SELECT
            d.dept_name,
            COUNT(*)
        FROM employee e
        JOIN department d
        ON e.dept_id=d.dept_id
        GROUP BY d.dept_name
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        for row in rows:
            print(row)

        cursor.close()
        conn.close()