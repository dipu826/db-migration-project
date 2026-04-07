import psycopg2
import cx_Oracle
import logging
import os
from datetime import datetime

cx_Oracle.init_oracle_client(lib_dir=r"C:\oracle\instantclient")

# --- LOGGING SETUP ---
log_filename = os.path.join("..", "logs", f"migration_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")

logging.basicConfig(
    level    = logging.INFO,
    format   = "%(asctime)s | %(levelname)s | %(message)s",
    handlers = [
        logging.FileHandler(log_filename),
        logging.StreamHandler()
    ]
)

log = logging.getLogger(__name__)
log.info("Migration started")

def connect_oracle():
    try:
        dsn = cx_Oracle.makedsn(
            host         = "DESKTOP-PMH15E7",
            port         = 1521,
            service_name = "xepdb1"
        )
        conn = cx_Oracle.connect(
            user     = "migration_user",
            password = "oracle",
            dsn      = dsn
        )
        log.info("Connected to Oracle successfully!")
        return conn
    except cx_Oracle.DatabaseError as e:
        log.error(f"ERROR connecting to Oracle: {e}")
        return None

def connect_postgres():
    try:
        conn = psycopg2.connect(
            host     = "localhost",
            port     = 5432,
            database = "migration_db",
            user     = "postgres",
            password = "Dipu98773@"
        )
        log.info("Connected to PostgreSQL successfully!")
        return conn
    except psycopg2.OperationalError as e:
        log.error(f"ERROR connecting to PostgreSQL: {e}")
        return None

oracle_conn = connect_oracle()
pg_conn     = connect_postgres()

if oracle_conn and pg_conn:
    log.info("Both connections ready — starting migration...")

    oracle_cursor = oracle_conn.cursor()
    pg_cursor     = pg_conn.cursor()

    # --- STAGE 2: EXTRACT from Oracle ---
    log.info("--- Stage 2: Extracting data from Oracle ---")

    oracle_cursor.execute("SELECT id, name FROM departments ORDER BY id")
    departments = oracle_cursor.fetchall()
    log.info(f"  Extracted {len(departments)} departments")

    oracle_cursor.execute("SELECT id, name, department_id, salary FROM employees ORDER BY id")
    employees = oracle_cursor.fetchall()
    log.info(f"  Extracted {len(employees)} employees")

    oracle_cursor.execute("SELECT id, employee_id, amount, pay_date FROM salaries ORDER BY id")
    salaries = oracle_cursor.fetchall()
    log.info(f"  Extracted {len(salaries)} salaries")

    # --- STAGE 3: TRANSFORM ---
    log.info("--- Stage 3: Transforming data ---")

    transformed_departments = []
    for row in departments:
        transformed_departments.append({
            "id":   int(row[0]),
            "name": str(row[1]).strip()
        })
    log.info(f"  Transformed {len(transformed_departments)} departments")

    transformed_employees = []
    for row in employees:
        transformed_employees.append({
            "id":            int(row[0]),
            "name":          str(row[1]).strip(),
            "department_id": int(row[2]),
            "salary":        float(row[3])
        })
    log.info(f"  Transformed {len(transformed_employees)} employees")

    transformed_salaries = []
    for row in salaries:
        pay_date = row[3]
        if hasattr(pay_date, 'date'):
            pay_date = pay_date.date()
        transformed_salaries.append({
            "id":          int(row[0]),
            "employee_id": int(row[1]),
            "amount":      float(row[2]),
            "pay_date":    pay_date
        })
    log.info(f"  Transformed {len(transformed_salaries)} salaries")

    # --- STAGE 4: LOAD into PostgreSQL ---
    log.info("--- Stage 4: Loading data into PostgreSQL ---")

    try:
        pg_cursor.execute("DELETE FROM salaries")
        pg_cursor.execute("DELETE FROM employees")
        pg_cursor.execute("DELETE FROM departments")
        log.info("  Cleared existing data from PostgreSQL")

        for dept in transformed_departments:
            pg_cursor.execute(
                "INSERT INTO departments (id, name) VALUES (%s, %s)",
                (dept["id"], dept["name"])
            )
        log.info(f"  Loaded {len(transformed_departments)} departments")

        for emp in transformed_employees:
            pg_cursor.execute(
                "INSERT INTO employees (id, name, department_id, salary) VALUES (%s, %s, %s, %s)",
                (emp["id"], emp["name"], emp["department_id"], emp["salary"])
            )
        log.info(f"  Loaded {len(transformed_employees)} employees")

        for sal in transformed_salaries:
            pg_cursor.execute(
                "INSERT INTO salaries (id, employee_id, amount, pay_date) VALUES (%s, %s, %s, %s)",
                (sal["id"], sal["employee_id"], sal["amount"], sal["pay_date"])
            )
        log.info(f"  Loaded {len(transformed_salaries)} salaries")

        pg_conn.commit()
        log.info("  All data committed to PostgreSQL successfully!")

    except psycopg2.Error as e:
        pg_conn.rollback()
        log.error(f"  ERROR loading data: {e}")
        log.error("  Transaction rolled back.")

    # --- STAGE 5: VALIDATE ---
    log.info("--- Stage 5: Validating migration ---")

    validation_passed = True

    oracle_cursor.execute("SELECT COUNT(*) FROM departments")
    oracle_dept_count = oracle_cursor.fetchone()[0]
    pg_cursor.execute("SELECT COUNT(*) FROM departments")
    pg_dept_count = pg_cursor.fetchone()[0]
    status = "PASS" if oracle_dept_count == pg_dept_count else "FAIL"
    if status == "FAIL":
        validation_passed = False
    log.info(f"  Departments — Oracle: {oracle_dept_count} | PostgreSQL: {pg_dept_count} | {status}")

    oracle_cursor.execute("SELECT COUNT(*) FROM employees")
    oracle_emp_count = oracle_cursor.fetchone()[0]
    pg_cursor.execute("SELECT COUNT(*) FROM employees")
    pg_emp_count = pg_cursor.fetchone()[0]
    status = "PASS" if oracle_emp_count == pg_emp_count else "FAIL"
    if status == "FAIL":
        validation_passed = False
    log.info(f"  Employees  — Oracle: {oracle_emp_count} | PostgreSQL: {pg_emp_count} | {status}")

    oracle_cursor.execute("SELECT COUNT(*) FROM salaries")
    oracle_sal_count = oracle_cursor.fetchone()[0]
    pg_cursor.execute("SELECT COUNT(*) FROM salaries")
    pg_sal_count = pg_cursor.fetchone()[0]
    status = "PASS" if oracle_sal_count == pg_sal_count else "FAIL"
    if status == "FAIL":
        validation_passed = False
    log.info(f"  Salaries   — Oracle: {oracle_sal_count} | PostgreSQL: {pg_sal_count} | {status}")

    oracle_cursor.execute("SELECT SUM(amount) FROM salaries")
    oracle_total = float(oracle_cursor.fetchone()[0])
    pg_cursor.execute("SELECT SUM(amount) FROM salaries")
    pg_total = float(pg_cursor.fetchone()[0])
    status = "PASS" if oracle_total == pg_total else "FAIL"
    if status == "FAIL":
        validation_passed = False
    log.info(f"  Total salary amount — Oracle: ${oracle_total:,.2f} | PostgreSQL: ${pg_total:,.2f} | {status}")

    log.info("=" * 50)
    if validation_passed:
        log.info("  MIGRATION SUCCESSFUL — all checks passed!")
    else:
        log.error("  MIGRATION FAILED — some checks did not pass!")
    log.info("=" * 50)

    oracle_cursor.close()
    oracle_conn.close()
    pg_cursor.close()
    pg_conn.close()
    log.info("All connections closed.")

else:
    log.error("Could not establish both connections. Exiting.")