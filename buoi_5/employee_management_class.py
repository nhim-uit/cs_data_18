from class_demo import Employee, Manager

emp1 = Employee("Alice", "HR",  700, True)
emp2 = Employee("Bob", "IT", 1_200, True)
emp3 = Employee("Charlie", "IT", 1_100, False)
emp4 = Employee("Diana", "HR", 800, False)
emp5 = Employee("Eve", "Finance", 950, True)
emp6 = Employee("Frank", "Finance", 1050, False)

emp_list = [emp1, emp2, emp3, emp4, emp5, emp6]

mng = Manager("Alex", "CEO", 5_000, True, emp_list)

print(mng.tong_luong_theo_phong())
print(mng.tong_nv_theo_phong())