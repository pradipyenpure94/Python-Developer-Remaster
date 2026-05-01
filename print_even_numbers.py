"""print even numbers from 1 to 20"""


upto = 20

for i in range(0, upto + 1, 2):
    print(i)

print("*"*50)
i = 0
while i < upto + 1:
    if i % 2 == 0:
        print(i)
    i += 1
