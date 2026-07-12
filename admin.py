from person import Person
from student import Student
from teacher import Teacher
from prettytable import PrettyTable

import database

class Admin(Person):

    def __init__(self, person_id, name, age, gender, mobile,
        admin_id):
        super().__init__(person_id, name, age, gender, mobile)
        self.admin_id = admin_id

    # ---------------- STUDENT ---------------- #

    def add_student(self, student):
        database.students.append(student)
        print(f"\n{student.name} added successfully.")

    def view_students(self):
        table = PrettyTable()
        table.field_names = ["Roll No", "Name", "Course", "Semester", "Percentage"]

        for student in database.students:
            table.add_row([
                student.roll_number,
                student.name,
                student.course,
                student.semester,
                student.calculate_percentage()
            ])
        print(table)

    def search_student(self, *args):
        found = []
        if len(args) == 1:
            name = args[0]
            found = [student for student in database.students if student.name.lower() == name.lower()]
        elif len(args) == 2:
            name, course = args
            found = [student for student in database.students if student.name.lower() == name.lower() and student.course.lower() == course.lower()]
        elif len(args) == 3:
            name, course, semester = args
            found = [student for student in database.students if student.name.lower() == name.lower()and student.course.lower() == course.lower() and student.semester == semester]
        if found:
            for student in found:
                student.display()
        else:
            print("Student not found.")

    def delete_student(self, roll_number):
        for student in database.students:
            if student.roll_number == roll_number:
                database.students.remove(student)
                print("Student deleted successfully.")
                return
        print("Student not found.")

    # ---------------- TEACHER ---------------- #

    def add_teacher(self, teacher):
        database.teachers.append(teacher)
        print(f"\n{teacher.name} added successfully.")

    def view_teachers(self):
        table = PrettyTable()
        table.field_names = ["Employee ID", "Name", "Subject"]
        for teacher in database.teachers:
            table.add_row([teacher.employee_id, teacher.name, teacher.subject])
        print(table)

    # ---------------- DISPLAY ---------------- #
    
    def display(self):
        super().display()
        print(f"Admin ID : {self.admin_id}")

    # ---------------- MAGIC METHOD ---------------- #

    def __str__(self):
        return f"{self.admin_id} - {self.name}"