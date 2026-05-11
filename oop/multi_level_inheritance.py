"""Multi-level inheritance"""

# class A:
#     """class A"""
#     def show(self):
#         """class A method"""
#         print("class A")

# class B(A):
#     """class B"""
#     pass

# class C(B):
#     """class C"""
#     pass

# obj = C()
# obj.show()

class Person:
    """class person"""
    def __init__(self, name):
        self.name = name

    def display_name(self):
        """display person name"""
        print(f"Name: {self.name}")

class Employee(Person):
    """class employee"""
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary
    def display_employee_info(self):
        """employee information"""
        print(f"Name: {self.name}, Salary: {self.salary}")

class Developer(Employee):
    """class developer"""
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def display_developer_info(self):
        """Developer information"""
        print(f"Name: {self.name}, Salary: {self.salary}, Language: {self.language}")

obj = Developer(name="Pradip", salary=2000000, language="Python")
obj.display_name()
obj.display_employee_info()
obj.display_developer_info()
