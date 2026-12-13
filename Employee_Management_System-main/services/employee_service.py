from config.database import get_connection
from utils.logger import log_action
from utils.validation import validate_email, validate_phone,validate_name

class EmployeeService:

    def add_employee(self, emp):
        conn = None
        cursor = None

        try:
            if not validate_email(emp.email):
                print("Invalid Email Format")
                return

            if not validate_phone(emp.phone):
                print("Invalid Phone Number")
                return
            if not validate_name(emp.name):
                print("Invalid Name")
                return
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM employee WHERE email=%s",
                (emp.email,))

            existing = cursor.fetchone()

            if existing:
                print("Employee with this email already exists")
                return


            query = """
            INSERT INTO employee
            (
                emp_name,
                email,
                phone,
                salary,
                joining_date,
                dept_id
            )
            VALUES(%s,%s,%s,%s,%s,%s)
            """

            values = (
                emp.name,
                emp.email,
                emp.phone,
                emp.salary,
                emp.joining_date,
                emp.dept_id
            )

            cursor.execute(query, values)
            conn.commit()

            log_action("Employee Added")

            print("Employee Added Successfully")

        except Exception as e:
            print("Error:", e)

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
   
    def view_employees(self):

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            SELECT
                e.emp_id,
                e.emp_name,
                e.email,
                e.phone,
                e.salary,
                d.dept_name
            FROM employee e
            JOIN department d
            ON e.dept_id = d.dept_id
            """

            cursor.execute(query)

            rows = cursor.fetchall()

            for row in rows:
                print(row)

        except Exception as e:
            print("Error:", e)

        finally:
            cursor.close()
            conn.close()

    def search_employee(self, email):

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            SELECT *
            FROM employee
            WHERE email=%s
            """

            cursor.execute(query, (email,))

            employee = cursor.fetchone()

            if employee:
                print(employee)
            else:
                print("Employee Not Found")

        except Exception as e:
            print("Error:", e)

        finally:
            cursor.close()
            conn.close()

    def update_salary(self, emp_id, salary):

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            UPDATE employee
            SET salary=%s
            WHERE emp_id=%s
            """

            cursor.execute(query, (salary, emp_id))
            conn.commit()

            log_action("Salary Updated")

            print("Salary Updated Successfully")

        except Exception as e:
            print("Error:", e)

        finally:
            cursor.close()
            conn.close()

    def delete_employee(self, emp_id):

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            DELETE FROM employee
            WHERE emp_id=%s
            """

            cursor.execute(query, (emp_id,))
            conn.commit()

            log_action("Employee Deleted")

            print("Employee Deleted Successfully")

        except Exception as e:
            print("Error:", e)

        finally:
            cursor.close()
            conn.close()