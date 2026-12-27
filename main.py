from student import Student
from student_manager import StudentManager


# Create manager object
manager = StudentManager()


def display_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def main():

    while True:

        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":

            student_id = input("Enter student ID: ")
            name = input("Enter student name: ")
            department = input("Enter department: ")
            year = input("Enter academic year: ")

            student = Student(
                student_id, name, department, year
            )

            manager.add_student(student)

        elif choice == "2":

            manager.view_students()

        elif choice == "3":

            student_id = input("Enter student ID: ")
            manager.search_student(student_id)

        elif choice == "4":

            student_id = input("Enter student ID: ")
            manager.update_student(student_id)

        elif choice == "5":

            student_id = input("Enter student ID: ")
            manager.delete_student(student_id)

        elif choice == "6":

            print("Thank you for using Student Management System!")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()