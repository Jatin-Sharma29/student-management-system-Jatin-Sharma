from student import *
print("="*50)
print("Student Management System".center(50))
print("="*50)
print("1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Update Marks")
print("5. Delete Student")
print("6. Show Topper")
print("7. Exit")
while True:
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            roll_number = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            marks = int(input("Enter Marks: "))
            add_student(roll_number, name, marks)
        case 2:
            view_all_students()
        case 3:
            roll_number=int(input("Enter the Roll Number of Student to Search: "))
            search_student(roll_number)
        case 4:
            roll_number=int(input("Enter the Roll Number: "))
            new_marks=int(input("Enter New Marks: "))
            update_marks(roll_number,new_marks)
        case 5:
            roll_number=int(input("Enter the Roll Number of Student to Delete: "))
            delete_student(roll_number)        
        case 6:
            display_topper()
        case 7:
            print("Exiting....")
            exit(0)