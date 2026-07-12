from sample_data import load_sample_data
from student import Student
from teacher import Teacher
from admin import Admin
from principal import Principal
import database
from file_handler import save_students, save_teachers

# ---------------- LOAD SAMPLE DATA ---------------- #

load_sample_data()
admin = database.admins[0]
teacher = database.teachers[0]
principal = database.principals[0]

# ---------------- MAIN MENU ---------------- #

while True:
    print("\n" + "=" * 60)
    print("        COLLEGE MANAGEMENT SYSTEM")
    print("=" * 60)
    print("1. Admin")
    print("2. Teacher")
    print("3. Student")
    print("4. Principal")
    print("5. Save Data")
    print("6. Exit")

    choice = input("\nEnter your choice : ")

    # =====================================================
    # ADMIN
    # =====================================================

    if choice == "1":
        while True:
            print("\n" + "=" * 60)
            print("               ADMIN MENU")
            print("=" * 60)
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Add Teacher")
            print("6. View Teachers")
            print("7. Back")

            admin_choice = input("\nEnter your choice : ")

            # ---------------- ADD STUDENT ---------------- #
            if admin_choice == "1":
                try:
                    person_id = int(input("Person ID : "))
                    name = input("Name : ")
                    age = int(input("Age : "))
                    gender = input("Gender : ")
                    mobile = input("Mobile : ")
                    roll_number = input("Roll Number : ")
                    course = input("Course : ")
                    semester = int(input("Semester : "))
                    number = int(input("Number of Subjects : "))
                    subject_marks = {}
                    for i in range(number):
                        subject = input(f"Subject {i+1} Name : ")
                        marks = int(input(f"{subject} Marks : "))
                        subject_marks[subject] = marks
                    attendance = {
                        "present": 0,
                        "total_classes": 0
                    }
                    student = Student(
                        person_id,
                        name,
                        age,
                        gender,
                        mobile,
                        roll_number,
                        course,
                        semester,
                        subject_marks,
                        attendance
                    )
                    admin.add_student(student)
                except Exception as e:
                    print(e)

            # ---------------- VIEW STUDENTS ---------------- #
            elif admin_choice == "2":
                admin.view_students()

            # ---------------- SEARCH STUDENT ---------------- #

            elif admin_choice == "3":
                print("\n1. Search by Name")
                print("2. Search by Name & Course")
                print("3. Search by Name, Course & Semester")
                option = input("Choice : ")
                if option == "1":
                    name = input("Name : ")
                    admin.search_student(name)
                elif option == "2":
                    name = input("Name : ")
                    course = input("Course : ")
                    admin.search_student(name, course)
                elif option == "3":
                    name = input("Name : ")
                    course = input("Course : ")
                    semester = int(input("Semester : "))
                    admin.search_student(
                        name,
                        course,
                        semester
                    )

            # ---------------- DELETE STUDENT ---------------- #

            elif admin_choice == "4":
                roll = input("Roll Number : ")
                admin.delete_student(roll)

            # ---------------- ADD TEACHER ---------------- #

            elif admin_choice == "5":
                try:
                    person_id = int(input("Person ID : "))
                    name = input("Name : ")
                    age = int(input("Age : "))
                    gender = input("Gender : ")
                    mobile = input("Mobile : ")
                    employee_id = input("Employee ID : ")
                    subject = input("Subject : ")
                    salary = float(input("Salary : "))
                    teacher_obj = Teacher(
                        person_id,
                        name,
                        age,
                        gender,
                        mobile,
                        employee_id,
                        subject,
                        salary
                    )
                    admin.add_teacher(teacher_obj)
                except Exception as e:
                    print(e)

            # ---------------- VIEW TEACHERS ---------------- #

            elif admin_choice == "6":
                admin.view_teachers()
            elif admin_choice == "7":
                break
            else:
                print("Invalid Choice")

    # =====================================================
    # TEACHER
    # =====================================================

    elif choice == "2":
        while True:
            print("\n" + "=" * 60)
            print("               TEACHER MENU")
            print("=" * 60)
            print("1. Add Marks")
            print("2. Update Marks")
            print("3. Take Attendance")
            print("4. View Students")
            print("5. Back")

            teacher_choice = input("\nEnter your choice : ")
            if teacher_choice == "1":
                roll = input("Enter Student Roll Number : ")
                student = None
                for s in database.students:
                    if s.roll_number == roll:
                        student = s
                        break
                if student:
                    try:
                        marks = int(
                            input(f"Enter {teacher.subject} Marks : ")
                        )
                        teacher.add_marks(student, marks)
                    except Exception as e:
                        print(e)
                else:
                    print("Student Not Found.")

            elif teacher_choice == "2":
                roll = input("Enter Student Roll Number : ")
                student = None
                for s in database.students:
                    if s.roll_number == roll:
                        student = s
                        break
                if student:
                    try:
                        marks = int(
                            input(f"Updated {teacher.subject} Marks : ")
                        )
                        teacher.update_marks(student, marks)
                    except Exception as e:
                        print(e)
                else:
                    print("Student Not Found.")
            elif teacher_choice == "3":
                roll = input("Enter Student Roll Number : ")
                student = None
                for s in database.students:
                    if s.roll_number == roll:
                        student = s
                        break
                if student:
                    status = input(
                        "Present? (Y/N) : "
                    ).upper()
                    teacher.take_attendance(
                        student,
                        status == "Y"
                    )
                else:
                    print("Student Not Found.")
            elif teacher_choice == "4":
                admin.view_students()
            elif teacher_choice == "5":
                break
            else:
                print("Invalid Choice")

    # =====================================================
    # STUDENT
    # =====================================================

    elif choice == "3":
        roll = input("\nEnter Roll Number : ")
        student = None
        for s in database.students:
            if s.roll_number == roll:
                student = s
                break
        if student is None:
            print("Student Not Found.")
            continue

        while True:
            print("\n" + "=" * 60)
            print("              STUDENT MENU")
            print("=" * 60)
            print("1. View Result")
            print("2. Pay Fee")
            print("3. Display Details")
            print("4. Play Sport")
            print("5. Perform Dance")
            print("6. Back")

            student_choice = input("\nEnter your choice : ")
            if student_choice == "1":
                student.view_result()
            elif student_choice == "2":
                student.pay_fee()
            elif student_choice == "3":
                student.display()
            elif student_choice == "4":
                student.play_sport()
            elif student_choice == "5":
                student.perform_dance()
            elif student_choice == "6":
                break
            else:
                print("Invalid Choice")

    # =====================================================
    # PRINCIPAL
    # =====================================================

    elif choice == "4":
        while True:
            print("\n" + "=" * 60)
            print("             PRINCIPAL MENU")
            print("=" * 60)
            print("1. Top 3 Students")
            print("2. Highest Percentage")
            print("3. Average Percentage")
            print("4. Pass/Fail Report")
            print("5. Display Details")
            print("6. Back")
            principal_choice = input("\nEnter your choice : ")
            if principal_choice == "1":
                principal.top_three_students()
            elif principal_choice == "2":
                principal.highest_percentage()
            elif principal_choice == "3":
                principal.average_percentage()
            elif principal_choice == "4":
                principal.pass_fail_report()
            elif principal_choice == "5":
                principal.display()
            elif principal_choice == "6":
                break
            else:
                print("Invalid Choice")

    # =====================================================
    # SAVE
    # =====================================================

    elif choice == "5":
        save_students()
        save_teachers()
        print("\nData Saved Successfully.")
    elif choice == "6":
        print("\nThank You!")
        break
    else:
        print("Invalid Choice")