from student import Student


class StudentManager:

    def __init__(self):
        self.students = []

    # Add student
    def add_student(self, student):
        for s in self.students:
            if s.student_id == student.student_id:
                print("Student ID already exists!")
                return

        self.students.append(student)
        print("Student added successfully!")

    # View students
    def view_students(self):
        if not self.students:
            print("No students found!")
            return

        for student in self.students:
            print("--------------------")
            student.display_info()

    # Search student
    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                student.display_info()
                return

        print("Student not found!")

    # Update student
    def update_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:

                print("1. Update Name")
                print("2. Update Department")
                print("3. Update Year")

                choice = input("Choose what to update: ")

                if choice == "1":
                    student.name = input("Enter new name: ")

                elif choice == "2":
                    student.department = input("Enter new department: ")

                elif choice == "3":
                    student.year = input("Enter new year: ")

                else:
                    print("Invalid choice!")
                    return

                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete student
    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")