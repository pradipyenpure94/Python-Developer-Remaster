"""Student management mini project"""

FILE_NAME = "oop/students_record_txt.txt"

class Student:
    """Student info"""
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        """student info display"""
        print(f"Name: {self.name}, Marks: {self.marks}")

    def to_line(self):
        """return student record"""
        return f"{self.name},{self.marks}\n"

    @staticmethod
    def from_line(line: str):
        """create student object"""
        name, marks = line.strip().split(",")
        return Student(name, float(marks))
        
def load_students():
    """load data from file"""
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                students.append(Student.from_line(line))
    except FileNotFoundError:
        pass
    return students

def save_students(students):
    """save record"""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for s in students:
            f.write(s.to_line())

students = load_students()
while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice? ")
    if choice == "1":
        name = input("Enter a name: ")
        try:
            marks = float(input("Enter student marks: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue
        obj = Student(name, marks)
        students.append(obj)
        save_students(students)
        print("Student record added successfully!")

    elif choice == "2":
        if not students:
            print("No records found!")
        else:
            for record in students:
                record.display()

    elif choice == "3":
        name = input("Enter a student name to update? ")
        for record in students:
            if record.name.casefold() == name.casefold():
                record.name = input("Enter a name: ")
                try:
                    record.marks = float(input("Enter student marks: "))
                except ValueError:
                    print("Invalid input! Please enter a number.")
                    break
                save_students(students)
                break
        else:
            print("Student not found!")

    elif choice == "4":
        name = input("Enter student name to delete? ")
        for index, s in enumerate(students):
            if s.name.casefold() == name.casefold():
                del students[index]
                print("Record deleted successfully!")
                save_students(students)
                break
        else:
            print("Student record not found!")

    elif choice == "5":
        print("Exit from operations")
        break
    else:
        print("Invalid choice! Please enter valid choice (1-5)")
