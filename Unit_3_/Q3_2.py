# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 3
# Question: 3.2

class Employee:

    def __init__(self, emp_id, name, dept, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = dept
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.name, self.calculate_salary())


class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, dept, salary, hra, da, bonus):
        super().__init__(emp_id, name, dept, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, dept, rate, hours):
        super().__init__(emp_id, name, dept, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):

    def __init__(self, emp_id, name, dept, stipend, attendance):
        super().__init__(emp_id, name, dept, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance


employees = [
    FullTimeEmployee(1, "Asha", "IT", 30000, 8000, 5000, 2000),
    PartTimeEmployee(2, "Ravi", "HR", 500, 40),
    Intern(3, "Neha", "IT", 12000, 0.9)
]

total = 0

for e in employees:
    e.display_info()
    total += e.calculate_salary()

print("Total Monthly Expenditure:", total)