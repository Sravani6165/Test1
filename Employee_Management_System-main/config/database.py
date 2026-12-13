import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="employee_user",
        password="Employee@1234",
        database="employee_db"
    )