from config.database import get_connection


class DepartmentService:

    def add_department(self, dept_name):

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            INSERT INTO department(dept_name)
            VALUES(%s)
            """

            cursor.execute(query, (dept_name,))
            conn.commit()

            print("Department Added Successfully")

        except Exception as e:
            print("Error:", e)

        finally:
            cursor.close()
            conn.close()

    def view_departments(self):

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM department")

            rows = cursor.fetchall()

            for row in rows:
                print(row)

        except Exception as e:
            print("Error:", e)

        finally:
            cursor.close()
            conn.close()