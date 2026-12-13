from models.user import User
from models.employee import Employee

from services.auth_service import AuthService
from services.employee_service import EmployeeService
from services.report_service import ReportService

auth_service = AuthService()
employee_service = EmployeeService()
report_service = ReportService()


while True:

    print("\n===== Employee Management System =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        username = input("Enter Username: ")
        password = input("Enter Password: ")
        role = input("Enter Role (ADMIN/USER): ")

        user = User(
            username,
            password,
            role
        )

        auth_service.register_user(user)

    elif choice == "2":

        username = input("Enter Username: ")
        password = input("Enter Password: ")

        login_status = auth_service.login(
            username,
            password
        )

        if login_status:

            while True:

                print("\n===== Employee Menu =====")
                print("1. Add Employee")
                print("2. View Employees")
                print("3. Search Employee")
                print("4. Update Salary")
                print("5. Delete Employee")
                print("6. Highest Salary Report")
                print("7. Average Salary Report")
                print("8. Employee Count By Department")
                print("9. Logout")

                option = input("Enter Choice: ")

                if option == "1":

                    name = input("Enter Name: ")
                    email = input("Enter Email: ")
                    phone = input("Enter Phone: ")

                    salary = float(
                        input("Enter Salary: ")
                    )

                    joining_date = input(
                        "Enter Joining Date (YYYY-MM-DD): "
                    )

                    dept_id = int(
                        input("Enter Department ID: ")
                    )

                    emp = Employee(
                        name,
                        email,
                        phone,
                        salary,
                        joining_date,
                        dept_id
                    )

                    employee_service.add_employee(emp)

                elif option == "2":

                    employee_service.view_employees()

                elif option == "3":

                    email = input(
                        "Enter Employee Email: "
                    )

                    employee_service.search_employee(
                        email
                    )

                elif option == "4":

                    emp_id = int(
                        input("Enter Employee ID: ")
                    )

                    salary = float(
                        input("Enter New Salary: ")
                    )

                    employee_service.update_salary(
                        emp_id,
                        salary
                    )

                elif option == "5":

                    emp_id = int(
                        input("Enter Employee ID: ")
                    )

                    employee_service.delete_employee(
                        emp_id
                    )

                elif option == "6":

                    report_service.highest_salary()

                elif option == "7":

                    report_service.average_salary()

                elif option == "8":

                    report_service.employee_count_by_department()

                elif option == "9":

                    print("Logged Out Successfully")
                    break

                else:

                    print("Invalid Choice")

        else:

            print("Login Failed")

    elif choice == "3":

        print("Thank You")
        break

    else:

        print("Invalid Choice")