"""multiple inheritance
Salary + Bonus ---> Employee salary system
"""

class Salary:
    """class salary"""
    def __init__(self, salary):
        self.salary = salary
    def get_basic_salary(self):
        """Return the Basic salary"""
        return self.salary

class Bonus:
    """class bonus"""
    def __init__(self, bonus):
        self.bonus = bonus

    def get_bonus(self):
        """Return the performance bonus"""
        return self.bonus

class TotalSalary(Salary, Bonus):
    """TotalSalary class"""

    def __init__(self, salary, bonus):
        Salary.__init__(self, salary)
        Bonus.__init__(self, bonus)

    def get_total_salary(self):
        """Return the total salary"""
        return self.salary + self.bonus

obj = TotalSalary(35000, 15000)
print(f"Total Salary: {obj.get_total_salary()}")
