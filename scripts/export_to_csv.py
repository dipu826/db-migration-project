import csv 
import os

employees = [
    { "id" : 1, "name" : "John Doe", "department" :  "IT", "salary" : 55000},
    { "id" : 2, "name" : "Jane Smith", "department" : "HR", "salary" : 50000},
    { "id" : 3, "name" : "Jim Beam", "department" : "Finance", "salary" : 52000},
    { "id" : 4, "name" : "Jill Johnson", "department" : "HR", "salary" : 51000},
    { "id" : 5, "name" : "Jack Daniels", "department" : "IT", "salary" : 53000},
]

output_path =  os.path.join("..", "data", "employees.csv")

with open(output_path, mode = "w", newline = "") as file:
    writer = csv.DictWriter(file, fieldnames = ["id", "name", "department", "salary"])
    writer.writeheader()
    writer.writerows(employees)

print(f"Exported {len(employees)} employees to {output_path}")
