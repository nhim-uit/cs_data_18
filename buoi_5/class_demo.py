# OOP
class Employee:
    def __init__(self, name, department, salary, active):
        self.name = name
        self.department = department
        self.salary = salary
        self.active = active
    
    
class Manager:
    def __init__(self, name, department, salary, active, employee_list):
        self.name = name
        self.department = department
        self.salary = salary
        self.active = active
        self.employee_list = employee_list
    
    def tong_luong_theo_phong(self):
        salary_by_dept = {}
        
        for emp in self.employee_list:
            salary_by_dept[emp.department] = salary_by_dept.get(emp.department, 0) + emp.salary
            
        return salary_by_dept
    
    def tong_nv_theo_phong(self):
        nv_moi_ban = {}
        
        for emp in self.employee_list:
            nv_moi_ban[emp.department] = nv_moi_ban.get(emp.department, 0) + 1
        
        return nv_moi_ban