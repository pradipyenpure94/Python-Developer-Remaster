"""Fibonacci series"""


try:
    number = int(input("Enter a number: "))
    a, b = 0, 1
    for _ in range(number):
        print(a, end=",")
        a, b = b, a + b
except ValueError:
    print("Invalid input! Please enter an integer.")
