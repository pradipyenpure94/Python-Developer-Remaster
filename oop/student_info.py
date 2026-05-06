"""Student info"""


class Student:
    """Student personal info"""
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        """display info"""
        print(f"Name: {self.name}, Age: {self.age}")

obj = Student(age=33, name="Pradip")
obj.show()
