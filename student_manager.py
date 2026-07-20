from student import Student
from file_handler import load_students, save_students


class StudentManager:

    def add_student(self):
        students = load_students()

        try:
            student_id = input("Enter Student ID: ").strip()

            # Check duplicate ID
            for student in students:
                if student["student_id"] == student_id:
                    print("Student ID already exists!")
                    return

            name = input("Enter Name: ").strip()

            age = int(input("Enter Age: "))
            if age <= 0:
                print("Age must be greater than 0.")
                return

            course = input("Enter Course: ").strip()

            marks = float(input("Enter Marks: "))
            if marks < 0 or marks > 100:
                print("Marks should be between 0 and 100.")
                return

            new_student = Student(student_id, name, age, course, marks)

            students.append(new_student.to_dict())

            save_students(students)

            print("Student Added Successfully!")

        except ValueError:
            print("Invalid input! Please enter valid age and marks.")

    def view_students(self):
        students = load_students()

        if not students:
            print("No student records found.")
            return

        print("\n================ STUDENT RECORDS ================")
        print("{:<10} {:<20} {:<10} {:<15} {:<10}".format(
            "ID", "Name", "Age", "Course", "Marks"))
        print("-" * 70)

        for student in students:
            print("{:<10} {:<20} {:<10} {:<15} {:<10}".format(
                student["student_id"],
                student["name"],
                student["age"],
                student["course"],
                student["marks"]
            ))

    def search_student(self):
        students = load_students()

        student_id = input("Enter Student ID to Search: ").strip()

        for student in students:
            if student["student_id"] == student_id:
                print("\nStudent Found")
                print("-----------------------------")
                print(f"ID     : {student['student_id']}")
                print(f"Name   : {student['name']}")
                print(f"Age    : {student['age']}")
                print(f"Course : {student['course']}")
                print(f"Marks  : {student['marks']}")
                return

        print("Student not found.")

    def update_student(self):
        students = load_students()

        student_id = input("Enter Student ID to Update: ").strip()

        for student in students:
            if student["student_id"] == student_id:

                student["name"] = input("Enter New Name: ").strip()

                try:
                    student["age"] = int(input("Enter New Age: "))
                    student["course"] = input("Enter New Course: ").strip()
                    student["marks"] = float(input("Enter New Marks: "))

                    save_students(students)

                    print("Student Updated Successfully!")

                except ValueError:
                    print("Invalid age or marks.")

                return

        print("Student not found.")

    def delete_student(self):
        students = load_students()

        student_id = input("Enter Student ID to Delete: ").strip()

        for student in students:
            if student["student_id"] == student_id:
                students.remove(student)

                save_students(students)

                print("Student Deleted Successfully!")
                return

        print("Student not found.")