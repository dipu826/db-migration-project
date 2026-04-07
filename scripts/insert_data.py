
import psycopg2

def connect():
    return psycopg2.connect(
        host     = "localhost",
        port     = 5432,
        database = "migration_db",
        user     = "postgres",
        password = "Dipu98773@"
    )

departments = [
    {"id": 1, "name": "IT"},
    {"id": 2, "name": "HR"},
    {"id": 3, "name": "Finance"},
]

employees = [
    {"id": 1, "name": "John Doe",     "department_id": 1, "salary": 55000},
    {"id": 2, "name": "Jane Smith",   "department_id": 2, "salary": 50000},
    {"id": 3, "name": "Jim Beam",     "department_id": 3, "salary": 52000},
    {"id": 4, "name": "Jill Johnson", "department_id": 2, "salary": 51000},
    {"id": 5, "name": "Jack Daniels", "department_id": 1, "salary": 53000},
]

salaries = [
    {"employee_id": 1, "amount": 55000, "pay_date": "2024-01-01"},
    {"employee_id": 2, "amount": 50000, "pay_date": "2024-01-01"},
    {"employee_id": 3, "amount": 52000, "pay_date": "2024-01-01"},
    {"employee_id": 4, "amount": 51000, "pay_date": "2024-01-01"},
    {"employee_id": 5, "amount": 53000, "pay_date": "2024-01-01"},
]

try:
    conn   = connect()
    cursor = conn.cursor()

    print("Inserting departments...")
    for dept in departments:
        cursor.execute(
            "INSERT INTO departments (id, name) VALUES (%s, %s)",
            (dept["id"], dept["name"])
        )
    print(f"  {len(departments)} departments inserted")

    print("Inserting employees...")
    for emp in employees:
        cursor.execute(
            "INSERT INTO employees (id, name, department_id, salary) VALUES (%s, %s, %s, %s)",
            (emp["id"], emp["name"], emp["department_id"], emp["salary"])
        )
    print(f"  {len(employees)} employees inserted")

    print("Inserting salaries...")
    for sal in salaries:
        cursor.execute(
            "INSERT INTO salaries (employee_id, amount, pay_date) VALUES (%s, %s, %s)",
            (sal["employee_id"], sal["amount"], sal["pay_date"])
        )
    print(f"  {len(salaries)} salaries inserted")

    conn.commit()
    print("\nAll data committed successfully!")

except psycopg2.Error as e:
    print(f"ERROR: {e}")
    conn.rollback()
    print("Transaction rolled back.")

finally:
    cursor.close()
    conn.close()
    print("Connection closed.")