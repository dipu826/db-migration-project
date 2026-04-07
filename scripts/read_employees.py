employees = [
    { "id" : 1, "name": "John Doe", "department": "IT", "salary": 55000},
    { "id" : 2, "name": "Jane Smith", "department": "HR", "salary": 50000},
    { "id" : 3, "name": "Jim Beam", "department": "Finance", "salary": 52000},
    { "id" : 4, "name": "Jill Johnson", "department": "HR", "salary": 51000},
    { "id" : 5, "name": "Jack Daniels", "department": "IT", "salary": 53000},
]

print("Employee Report")
print("-" * 40)

for emp in employees:
    print(f" ID: {emp['id']} | Name : {emp['name']} | Department : {emp['department']} | Salary : {emp['salary']}")

print("-" * 40)
print(f" Total Employees  : {len(employees)}" )
