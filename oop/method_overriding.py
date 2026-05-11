"""Method overriding"""


class Animal:
    def speak(self):
        print("Animal sound..")

class Dog(Animal):
    def speak(self):
        print("Bird sound")

obj = Dog()
obj.speak()
