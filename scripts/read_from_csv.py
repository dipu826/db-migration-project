import csv
import os

input_path = os.path.join("..", "data", "employees.csv")

employees = []

with open(input_path, mode = "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        employees.append({
            "id": int(row["id"]),
            "name" : row["name"],
            "department" : row["department"],
            "salary" : int(row["salary"])
        })

print(f" Read {len(employees)} employees from CSV\n")

for emp in employees:
    print(f"ID: {emp['id']} | Name: {emp['name']} | Dept: {emp['department']} | Salary: ${emp['salary']:,}")

