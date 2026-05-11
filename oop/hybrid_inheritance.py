"""Hybrid inheritance
            Person
Employee                Student
        WorkingStudent
"""

class Person:
    def __init__(self, name, **kwargs):
        self.name = name
        super().__init__(**kwargs)

    def show_name(self):
        print(f"Name: {self.name}")

class Employee(Person):
    def __init__(self, salary, **kwargs):
        self.salary = salary
        super().__init__(**kwargs)

    def show_salary(self):
        print(f"Salary: {self.salary}")

class Student(Person):
    def __init__(self, marks, **kwargs):
        self.marks = marks
        super().__init__(**kwargs)

    def show_marks(self):
        print(f"Marks: {self.marks}")

class WorkingStudent(Employee, Student):
    def __init__(self, name, salary, marks):
        super().__init__(name=name, salary=salary, marks=marks)

    def show_all_details(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Marks: {self.marks}")

obj = WorkingStudent("Pradip", 2000000, 96)
# obj.show_name()
# obj.show_salary()
# obj.show_marks()
obj.show_all_details()
