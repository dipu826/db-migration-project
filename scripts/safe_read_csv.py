import csv
import os 

input_path = os.path.join("..", "data", "employees.csv")

def parse_employee(row, line_number):
    errors = []

    name = row.get("name", "").strip()
    if not name:
        errors.append(f"Line {line_number}: name empty")

    department = row.get("department").strip()
    if not department:
        errors.append(f" Line {line_number}: department empty")

    try:
        salary = int(row.get("salary", ""))
        if salary <= 0:
            errors.append(f"Line {line_number} : salary must be positive")
    except ValueError:
        salary = 0
        errors.append(f"Line {line_number} : salary ' {row.get('salary')}' is not a number")

    return{
        "id" : row.get("id"),
        "name" : name,
        "department" : department,
        "salary" : salary
    }, errors


def read_employees(filepath):
    invalid_rows = []
    valid_rows = []


    try :
        with open(filepath, mode = "r") as file:
            reader = csv.DictReader(file)
            for line_number, row in enumerate(reader, start = 2):
                employee, errors = parse_employee(row, line_number)
                if errors:
                    invalid_rows.append((row, errors))
                else:
                    valid_rows.append(employee)
    except FileNotFoundError:
        print(f" File {filepath} doest exist")
        return [], []

    return valid_rows, invalid_rows



valid, invalid = read_employees(input_path)

print(f"valid rows : {len(valid)}")
print(f"invalid rows : {len(invalid)}")

if invalid:
    print("Issues found")
    for row, errors in invalid:
        for error in errors:
            print(f" {errors}")

for emp in valid:
    print(f" ID : {emp['id']} | {emp['name']} | {emp['department']} | ${int(emp['salary']):,}")