.

📌 Employee Management System
🧾 Project Description

A Python and MySQL based Employee Management System that implements Object-Oriented Programming concepts with a modular layered architecture. It supports authentication, CRUD operations, validations, logging, and reporting features.

⚙️ Tech Stack
Python 3
MySQL 8+
MySQL Connector
OOP (Object-Oriented Programming)
Regex Validation

📁 Project Structure

EmployeeManagement/
│
├── config/            # Database connection
├── models/            # Data models (Employee, User, Department)
├── services/          # Business logic (CRUD operations)
├── utils/             # Validation and logging
├── reports/           # Generated reports
├── main.py            # Entry point
└── requirements.txt

🚀 Features
👤 Authentication
User registration
User login

👨‍💼 Employee Management
Add employee
View employees
Search employee by email
Update salary
Delete employee

🏢 Department Management
Add department
View departments

📊 Reports
Highest salary employee
Average salary report
Department-wise employee count

🔐 Validations
Email validation
Phone number validation
Name validation

📝 Logging
Audit log for employee actions

🛠️ Setup Instructions
1. Clone Repository
git clone https://github.com/your-username/Employee_Management_System.git
cd Employee_Management_System

2. Install Dependencies
pip install mysql-connector-python

3. Setup Database

Create database and tables in MySQL:

CREATE DATABASE employee_db;

Insert departments:

INSERT INTO department(dept_name)
VALUES ('IT'), ('HR'), ('Finance'), ('Marketing');

4. Run Project
python main.py


📌 Skills Demonstrated
Python OOP
MySQL CRUD operations
Exception handling
Modular architecture
Regex validation
Git & GitHub usage


⭐ Future Enhancements
Password hashing (security upgrade)
GUI using Tkinter
REST API using Flask
Role-based access control
