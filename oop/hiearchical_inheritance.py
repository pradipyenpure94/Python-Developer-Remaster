"""Hierachical inheritance
Parent -> Child1
Parent -> Child2
"""

# class Parent:
#     def show(self):
#         print("Parent method")

# class Child1(Parent):
#     pass

# class Child2(Parent):
#     pass

# c1 = Child1()
# c2 = Child2()
# c1.show()
# c2.show()

"""Hierachical inheritance
Employee --> Developer
Employee --> Manager
Employee --> Tester
"""

class Employee:
    def __init__(self, name):
        self.name = name
    def show_details(self):
        print(f"Emloyee Name: {self.name}")

class Developer(Employee):
    def show_role(self):
        print(f"{self.name} is Developer")

class Manager(Employee):
    def show_role(self):
        print(f"{self.name} is Manager")

emp = Employee("Sonu")
dev = Developer("Amit")
mgr = Manager("Pradip")

dev.show_role()
mgr.show_role()
