"""oop introduction"""


# class Student:
#     """student class"""
#     def greet(self):
#         """student info"""
#         print("Hello Student!")

# obj = Student()
# obj.greet()

class Student:
    """Student information"""
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_info(self):
        """Student info"""
        print(f"Name:{self.name} Marks: {self.marks}")

obj = Student("Pradip",95)
obj.display_info()
