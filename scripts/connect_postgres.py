import psycopg2

def connect():
    try:
        conn = psycopg2.connect(
            host     = "localhost",
            port     = 5432,
            database = "migration_db",
            user     = "postgres",
            password = "Dipu98773@"  # replace with your actual password
        )
        print("Connected to PostgreSQL successfully!")
        return conn
    except psycopg2.OperationalError as e:
        print(f"ERROR: Could not connect to PostgreSQL")
        print(f" Details: {e}")
        return None
    
conn = connect()

if conn:
    cursor = conn.cursor()
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ")

    tables = cursor.fetchall()

    print(f" Table found in migration: {len(tables)}")
    for table in tables:
        print(f"  - {table[0]}")

    cursor.close()
    conn.close()
    print("\n Connection Close")

#The full picture in one sentence per part:

# Define a reusable function
# Try to open a connection with your credentials
# If it works, return the connection
# If it fails, print a clear error and return None
# Call the function and store the result
# Only proceed if the connection actually worked
# Create a cursor to send queries
# Send a SQL query asking for table names
# Pull the results into Python as a list of tuples
# Print each table name
# Close cursor and connection cleanly

#to establish a connection with postgreSQL
# "C:\Program Files\PostgreSQL\16\bin\psql.exe" -U postgres -W

