# Oracle to PostgreSQL Database Migration

A Python-based ETL pipeline that migrates employee data from Oracle Database to PostgreSQL, including extraction, transformation, loading, and validation.

## Tech Stack

- Python 3.x
- Oracle Database 21c Express Edition
- PostgreSQL 16
- cx_Oracle (Oracle connection)
- psycopg2 (PostgreSQL connection)

## Project Structure
db_migration_project/
│
├── scripts/
│   ├── migrate.py          # Main migration script
│   ├── insert_data.py      # PostgreSQL test data setup
│   └── verify_postgres.py  # PostgreSQL data verification
│
├── data/
│   └── employees.csv       # Sample employee data
│
├── logs/                   # Migration logs (auto-generated)
│
└── README.md

## What It Does

The migration script runs in 5 stages:

1. **Connect** — establishes connections to both Oracle and PostgreSQL
2. **Extract** — pulls all data from Oracle (departments, employees, salaries)
3. **Transform** — converts Oracle data types to PostgreSQL compatible formats
4. **Load** — inserts transformed data into PostgreSQL
5. **Validate** — compares row counts and totals between both databases to confirm migration success

## Database Schema

Three linked tables:

- `departments` — department ID and name
- `employees` — employee details linked to departments
- `salaries` — salary records linked to employees

## How to Run

### Prerequisites

- Python 3.x installed
- Oracle Database 21c XE installed and running
- PostgreSQL 16 installed and running
- Oracle Instant Client installed

### Install dependencies
pip install psycopg2-binary cx_Oracle

### Set up Oracle source database

1. Connect to Oracle as sysdba
2. Create migration_user and grant permissions
3. Create and populate the 3 tables

### Set up PostgreSQL target database

1. Create migration_db database
2. Create the 3 tables

### Run the migration
cd scripts
python migrate.py

### Expected output
Connected to Oracle successfully!
Connected to PostgreSQL successfully!
Both connections ready — starting migration...
--- Stage 2: Extracting data from Oracle ---
--- Stage 3: Transforming data ---
--- Stage 4: Loading data into PostgreSQL ---
--- Stage 5: Validating migration ---
MIGRATION SUCCESSFUL — all checks passed!

A timestamped log file is automatically saved to the `logs/` folder after every run.

## Key Concepts Demonstrated

- ETL pipeline design
- Cross-database migration (Oracle to PostgreSQL)
- Data type transformation
- Foreign key relationship handling
- Transaction management with commit and rollback
- Automated validation and reconciliation
- Structured logging