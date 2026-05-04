"""Student record system mini project"""


def add_student():
    """Add new student record"""
    roll_no = input("Enter a roll no.: ")
    name = input("Enter a name: ")

    with open("file_handling/student_record_system_txt.txt", "a", encoding="utf-8") as file:
        file.write(roll_no+","+name+"\n")

def view_students():
    """Display all students record"""
    with open("file_handling/student_record_system_txt.txt", "r", encoding="utf-8") as file:
        print(file.read())

def delete_student():
    """To delete student record"""
    roll_no = input("Enter roll no. to delete: ")
    with open("file_handling/student_record_system_txt.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    with open("file_handling/student_record_system_txt.txt", "w", encoding="utf-8") as f:
        found = False
        for line in lines:
            stud_id, name = line.strip().split(",")
            if stud_id != roll_no:
                f.write(stud_id+","+name+"\n")
                found = True
    if found:
        print("Student record deleted successfully!")
    else:
        print("Student record not found!")

def search_student():
    """Search student record"""
    roll_no = input("Enter a roll no. to search? ")
    with open("file_handling/student_record_system_txt.txt", "r", encoding="utf-8") as file:
        found = False
        for line in file.readlines():
            stud_id, name = line.strip().split(",")
            if stud_id == roll_no:
                print(stud_id,",",name)
                found = True
    if not found:
        print("student record not found")

while True:
    print("1. Add student")
    print("2. View students")
    print("3. Delete student")
    print("4. Search student")
    print("5. Exit")

    choice = input("Enter your choice (1-5) ?")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        search_student()
    elif choice == "5":
        print("Exit from operations")
        break
    else:
        print("Invalid choice! Please enter valid choice(1-5)")
