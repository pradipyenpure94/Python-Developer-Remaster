"""File handling operations"""


with open("file_handling/sample_file.txt", "w", encoding="utf-8") as file:
    file.write("even numbers:")
    for number in range(2,10,2):
        file.write(f"\n{number}")


with open("file_handling/sample_file.txt", "r", encoding="utf-8") as read_data:
    data = read_data.readline()
    numbers = read_data.readlines()
    for number in numbers:
        print(number)

with open("file_handling/sample_file.txt", "a", encoding="utf-8") as append_data:
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for number in numbers:
        append_data.write(f"\n{number}")
