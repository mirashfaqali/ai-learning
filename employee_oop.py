class Employee:
    salary_threshold = 100000
    def __init__(self,id,name,salary,department):
        self.id = id
        self.name = name
        self.salary = salary
        self.department = department
    def classify_salary(self):
        if self.salary>= self.salary_threshold:
            return "HIGH"
        else:
            return "LOW"
    def calculate_bonus(self):
        return (self.salary*10)/100
class PermanentEmployee(Employee):
    pass
class ContractEmployee(Employee):
    pass
e1=PermanentEmployee(101,"Ali",120000,"IT")
e2=PermanentEmployee(102,"Ahmed",85000,"Finance")
e3=ContractEmployee(103,"John",150000,"IT")
e4=ContractEmployee(104,"David",70000,"HR")
employee_list = []
employee_list.append(e1)
employee_list.append(e2)
employee_list.append(e3)
employee_list.append(e4)
total_salary=0
total_bonus=0
high_sal_count=0
low_sal_count=0
for i in employee_list: 
    i.classification = i.classify_salary()
    i.bonus = i.calculate_bonus()
    total_salary = total_salary + i.salary
    total_bonus = total_bonus + i.bonus
    if i.classification == "HIGH":
        high_sal_count = high_sal_count + 1
    else:
        low_sal_count = low_sal_count + 1
    print(i.id, i.name, i.classification, i.bonus)


print("Total employees: ",len(employee_list))
print("Total salary: ",total_salary)
print("Total bonus: ",total_bonus)
print("Total high sal count: ",high_sal_count)
print("Total low sal count: ",low_sal_count)
