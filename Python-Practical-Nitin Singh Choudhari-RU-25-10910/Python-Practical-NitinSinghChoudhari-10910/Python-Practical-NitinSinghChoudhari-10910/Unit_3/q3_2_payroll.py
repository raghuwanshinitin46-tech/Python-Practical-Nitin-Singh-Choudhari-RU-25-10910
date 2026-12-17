# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<10}{self.department:<10}"
              f"{type(self).__name__:<18}{self.calculate_salary():>10.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = 0.20 * self.base_salary
        da = 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance  # 0.0 to 1.0

    def calculate_salary(self):
        return self.base_salary * self.attendance


staff = [
    FullTimeEmployee("E01", "Aman", "CS", 40000, 3000),
    PartTimeEmployee("E02", "Neha", "Maths", 500, 60),
    Intern("E03", "Ravi", "IT", 10000, 0.9),
    FullTimeEmployee("E04", "Priya", "Physics", 45000, 2000),
]

print("MONTHLY PAYROLL REPORT")
print(f"{'ID':<6}{'Name':<10}{'Dept':<10}{'Type':<18}{'Salary':>10}")
for employee in staff:
    employee.display_info()
print(f"Total expenditure: {sum(e.calculate_salary() for e in staff):.2f}")
