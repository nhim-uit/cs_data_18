emp = {
    "name": "Alex",
    "department": "AI",
    "salary": 1000,
    "active": True,
}

emp["salary"] = 1_200
emp["role"] = "AI Engineer"
print(emp["name"])
print(emp["salary"])

emp.pop("salary", None)
print(emp)

for key, value in emp.items():
    if value == "AI Engineer":
        print(key)