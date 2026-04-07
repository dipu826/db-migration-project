import cx_Oracle

cx_Oracle.init_oracle_client(lib_dir=r"C:\oracle\instantclient")

def connect():
    try:
        dsn = cx_Oracle.makedsn(
            host = "localhost",
            port = 1521,
            service_name = "XEPDB1"
        )

        conn = cx_Oracle.connect(
            user = "migration_user",
            password = "migration123",
            dsn = dsn
        )
        print("Connected to oracle database")
        return conn
    
    except cx_Oracle.DatabaseError as e:
        print("Could not connect to the database")
        print(f" Details: {e}")
        return None


conn = connect()

if conn:
    cursor = conn.cursor()

    cursor.execute("SELECT id, name FROM departments ORDER BY id")
    departments = cursor.fetchall()

    print(f"\n departments in Oracle ({len(departments)} rows): ")

    for row in departments:
        print(f" ID: {row[0]} | Name: {row[1]}")


    cursor.execute("SELECT id, name, department_id, salary FROM employees ORDER BY id")
    employees = cursor.fetchall()

    print(f" employees in Oracle ({len(employees)} rows):")
    for row in employees:
        print(f"  ID: {row[0]} | Name: {row[1]} | Dept ID: {row[2]} | Salary: ${row[3]:,}")

    cursor.close()
    conn.close()
    print("\Connection closed.")

   
