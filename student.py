students_data = []


def format_student(student):
    return (
        "---------------------------------\n"
        f"Roll No : {student.roll_number}\n"
        f"Name    : {student.name}\n"
        f"Marks   : {student.marks}\n"
        f"Grade   : {student.grade}\n"
        "---------------------------------"
    )


class Student:
    def __init__(self, roll_number, name, marks):
        self.roll_number = roll_number
        self.name = name
        self.marks = marks
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if 90 <= self.marks <= 100:
            return "A+"
        elif 80 <= self.marks <= 89:
            return "A"
        elif 70 <= self.marks <= 79:
            return "B"
        elif 60 <= self.marks <= 69:
            return "C"
        elif 40 <= self.marks <= 59:
            return "D"
        elif self.marks < 40:
            return "Fail"


def add_student(roll_number, name, marks):
    if marks < 0 or marks > 100:
        print("Marks should be between 0 and 100.")
        return
    for student in students_data:
        if student.roll_number == roll_number:
            print("Roll Number must be unique.")
            return
    students_data.append(Student(roll_number, name, marks))
    print("Student Added Successfully.")

def view_all_students():
    for student in students_data:
        print(format_student(student))


def search_student(roll_number):
    for student in students_data:
        if student.roll_number == roll_number:
            print(format_student(student))
            return
    print("Student not found.")


def update_marks(roll_number, new_marks):
    for student in students_data:
        if student.roll_number == roll_number:
            student.marks = new_marks
            student.grade = student.calculate_grade()
            print("Marks updated successfully.")
            return
    print("Student not found.")


def delete_student(roll_number):
    for student in students_data:
        if student.roll_number == roll_number:
            students_data.remove(student)
            print("Student Deleted Successfully")
            return
    print("Student Not Found")


def display_topper():
    if not students_data:
        print("Student not found.")
        return
    topper = max(student.marks for student in students_data)
    print("Topper(s)")
    for student in students_data:
        if student.marks == topper:
            print(format_student(student))
