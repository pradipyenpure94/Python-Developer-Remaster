"""Exception handling"""
# try:
#     x = int("abc")
# except ValueError:
#     print("Invalid input!Please enter a number")

# try:
#     number = int(input("Enter a number: "))
#     result = 10/number
# except (ZeroDivisionError,ValueError):
#     print("Error: division ny zero or Invalid input")
# else:
#     print(f"Result: {result}")


try:
    with open("file_handling/sample_file.txt", "r", encoding="utf-8") as file:
        data = file.read()
except FileNotFoundError:
    print("File not found")
else:
    print(f"Result: {data}")
finally:
    print("closing program..")
