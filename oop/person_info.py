"""Person information"""

class Person:
    """personal information"""
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        """To Return name"""
        return self.__name

obj = Person(name = "Pradip")
print(obj.get_name())
