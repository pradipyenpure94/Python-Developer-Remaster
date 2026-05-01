"""check armstrong number"""


try:
    number = int(input("Enter a number: "))
    if number < 0:
        raise ValueError("Armstrong number is not defined for negative number")
    temp = number
    power = len(str(temp))
    total = 0
    i = 0
    while  temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10
    if number == total:
        print(f"{number} is an armstrong number.")
    else:
        print(f"{number} is not armstrong number.")
except ValueError:
    print("Invalid input! Please enter integer.")
