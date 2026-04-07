import psycopg2

def connect():
    return psycopg2.connect(

        host = "localhost",
        port = 5432,
        database = "migration_db",
        user = "postgres",
        password = "Dipu98773@"
    )
try:
    conn = connect()
    cursor = conn.cursor()

    print("=" * 55)
    print("MIGRATION TARGET — PostgreSQL Data Verification")
    print("=" * 55)

    cursor.execute("SELECT id, name from departments ORDER BY id")
    departments = cursor.fetchall()
    print(f"\nDepartments ({len(departments)} rows):")
    for row in departments:
        print(f" ID : {row[0]} | Name : {row[1]}")

    cursor.execute("SELECT id, name , department_id, salary FROM employees ORDER BY id")
    employees = cursor.fetchall()
    print(f"\n Employees ({len(employees)} rows):")
    for row in employees:
        print(f"  ID: {row[0]} | Name: {row[1]} | Dept ID: {row[2]} | Salary: ${row[3]:,}")

    cursor.execute("SELECT id, employee_id, amount , pay_date FROM salaries ORDER BY id")
    salaries = cursor.fetchall()
    print(f"\nSalaries ({len(salaries)} rows):")
    for row in salaries:
        print(f"  ID: {row[0]} | Emp ID: {row[1]} | Amount: ${row[2]:,} | Date: {row[3]}")

    cursor.execute("""
        SELECT 
                   e.id,
                   e.name,
                   d.name AS department,
                   e.salary,
                   s.pay_date
        FROM employees e
        JOIN departments d ON e.department_id = d.id
        JOIN salaries s ON e.id = s.employee_id
        ORDER BY e.id
    """)

    joined = cursor.fetchall()
    print(f"\nFULL joined view ({len(joined)} rows):")
    print("-" * 55)
    for row in joined:
        print(f"  {row[1]:<15} | {row[2]:<10} | ${row[3]:>8,} | {row[4]}")
    print("=" * 55)

except psycopg2.Error as e:
    print(f"Error: {e}")

finally:
    try:
        cursor.close()
        conn.close()
        print("\nConnection closed.")
    except:
        pass
