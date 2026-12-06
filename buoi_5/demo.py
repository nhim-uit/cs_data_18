keys = ["name", "salary", "role", "active"]
values = ["alex", 1_000, "AI Engineer", True]

d = dict(zip(keys, values))
print(d)

emp = {}
for k, v in zip(keys, values):
    emp[k] = v
    
print(emp)

emp1 = {k:v for k, v in zip(keys, values)}
print(emp1)