"""star pattern"""

number = 10

for i in range(1, number):
    print(" * "*i)

print("Star reverse pattern".center(50, "-"))

for i in range(number - 1, -1, -1):
    print(" * "* i)
