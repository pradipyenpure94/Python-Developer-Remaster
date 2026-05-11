"""single inheritance"""

# class Animal:
#     """parent class"""
#     def speak(self):
#         """parent class method"""
#         print("Animal speaks")

# class Dog(Animal):
#     """child class"""
#     def bark(self):
#         """child class method"""
#         print("dog barks")

# obj = Dog()
# obj.speak()
# obj.bark()

# class Person:
#     """parent class"""
#     def __init__(self, name):
#         self.name = name

#     def display_name(self):
#         """parent class method"""
#         print(f"Name: {self.name}")

# class Student(Person):
#     """child class"""
#     def __init__(self, name, marks):
#         super().__init__(name)
#         self.marks = marks

#     def display(self):
#         """child class method"""
#         print(f"Name: {self.name}, Marks: {self.marks}")

# obj = Student(name="Pradip", marks=96)
# obj.display_name()
# obj.display()

class Employee:
    """parent class"""
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_employee_info(self):
        """Employee information"""
        print(f"Name: {self.name}, Salary: {self.salary}")

class Developer(Employee):
    """child class"""
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def display_developer_info(self):
        """child class method"""
        print(f"Name: {self.name}, Salary: {self.salary}, Language: {self.language}")

obj = Developer(name="Pradip",salary=2000000,language="Python")
obj.display_employee_info()
obj.display_developer_info()
