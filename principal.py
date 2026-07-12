from person import Person
from prettytable import PrettyTable

import database

class Principal(Person):

    def __init__(self, person_id, name, age, gender, mobile,
        principal_id):
        super().__init__(person_id, name, age, gender, mobile)
        self.principal_id = principal_id

    # ---------------- REPORTS ---------------- #

    def top_three_students(self):
        students = sorted(
            database.students, 
            key=lambda student: student.calculate_percentage(), 
            reverse=True
        )
        table = PrettyTable()
        table.field_names = ["Rank", "Roll No", "Name", "Percentage", "Grade"]
        for rank, student in enumerate(students[:3], start=1):
            table.add_row([
                rank,
                student.roll_number,
                student.name,
                student.calculate_percentage(),
                student.calculate_grade()
            ])
        print("\nTOP 3 STUDENTS\n")
        print(table)

    def highest_percentage(self):
        if not database.students:
            print("No students available.")
            return
        topper = max(
            database.students,
            key=lambda student: student.calculate_percentage()
        )
        print("\nHighest Scorer")
        print("----------------")
        print(f"Name       : {topper.name}")
        print(f"Roll No    : {topper.roll_number}")
        print(f"Percentage : {topper.calculate_percentage()}%")

    def average_percentage(self):
        if not database.students:
            return 0
        average = sum(
            student.calculate_percentage()
            for student in database.students
        ) / len(database.students)
        print(f"\nCollege Average Percentage : {round(average,2)}%")

    def pass_fail_report(self):
        table = PrettyTable()
        table.field_names = [
            "Roll No",
            "Name",
            "Percentage",
            "Result"
        ]
        for student in database.students:
            result = (
                "PASS"
                if student.calculate_percentage() >= 50
                else "FAIL"
            )
            table.add_row([
                student.roll_number,
                student.name,
                student.calculate_percentage(),
                result
            ])
        print(table)

    # ---------------- DISPLAY ---------------- #

    def display(self):
        super().display()
        print(f"Principal ID : {self.principal_id}")

    # ---------------- MAGIC METHOD ---------------- #

    def __str__(self):
        return f"{self.principal_id} - {self.name}"