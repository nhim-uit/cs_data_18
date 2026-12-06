employees = [
    {"name": "Alex", "department": "HR", "salary": 700},
    {"name": "Bob", "department": "IT", "salary": 1_200},
    {"name": "Frank", "department": "Finance", "salary": 1050},
    {"name": "Eve", "department": "Finance", "salary": 950},
]

print(employees[1]["name"])

# 1 tinh tong luong theo phong ban
salary_by_dept = {}

for i in employees:    
    salary_by_dept[i["department"]] = salary_by_dept.get(i["department"], 0) + i["salary"]
    
print(salary_by_dept)
