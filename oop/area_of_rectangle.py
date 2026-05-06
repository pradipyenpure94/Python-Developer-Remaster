"""Area of Rectangle"""

class Rectangle:
    """Area of Rectangle"""
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area_of_rectangle(self):
        """Area of rectangle"""
        return self.length * self.width

obj = Rectangle(10, 5)
print(f"Area of rectangele:{obj.area_of_rectangle()}")
