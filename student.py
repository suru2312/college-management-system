from person import Person
from sports import Sports
from cultural import Cultural
from prettytable import PrettyTable
from exceptions import InvalidMarksError, InvalidAgeError, StudentNotFoundError, DuplicateRollNumberError

MIN_MARKS = 0
MAX_MARKS = 100

class Student(Person, Sports, Cultural):

    total_students = 0

    def __init__(self, person_id, name, age, gender, mobile,
        roll_number, course, semester, subject_marks, attendance):
        
        super().__init__(person_id, name, age, gender, mobile)

        self.roll_number = roll_number
        self.course = course
        self.semester = semester
        self.subject_marks = subject_marks
        self.attendance = attendance
        self.fee = {"amount": 50000, "paid": False}

        Student.total_students += 1
    
    # ---------------- STATIC METHOD ---------------- #
    
    @staticmethod
    def validate_mobile(mobile):
        if len(mobile) == 10 and mobile.isdigit():
            return True
        return False

    @classmethod
    def from_string(cls, student_string):
        data = student_string.split(",")
        return cls(int(data[0]), data[1], int(data[2]), data[3], data[4],
            data[5], data[6], int(data[7]), {}, {"present": 0, "total_classes": 0})

    # ---------------- PROPERTY ---------------- #

    @property
    def subject_marks(self):
        return self.__subject_marks

    @subject_marks.setter
    def subject_marks(self, value):
        if not isinstance(value, dict):
            raise InvalidMarksError("Subject marks must be a dictionary.")
        for subject, marks in value.items():
            if not (MIN_MARKS <= marks <= MAX_MARKS):
                raise InvalidMarksError(f"{subject} marks must be between {MIN_MARKS} and {MAX_MARKS}")
        self.__subject_marks = value

    # ---------------- METHODS ---------------- #

    def calculate_percentage(self):
        if not self.subject_marks:
            return 0
        return round(sum(self.subject_marks.values()) / len(self.subject_marks), 2)

    def calculate_grade(self):
        percentage = self.calculate_percentage()
        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        else:
            return "F"

    def calculate_attendance(self):
        present = self.attendance["present"]
        total = self.attendance["total_classes"]
        if total == 0:
            return 0
        return round((present / total) * 100, 2)

    def view_result(self):
        table = PrettyTable()
        table.field_names = ["Subject", "Marks"]

        for subject, marks in self.subject_marks.items():
            table.add_row([subject, marks])
        
        print("\n========== STUDENT RESULT ==========\n")
        print(f"Name        : {self.name}")
        print(f"Roll No     : {self.roll_number}")
        print(f"Course      : {self.course}")
        print(f"Semester    : {self.semester}")

        print(table)

        total_marks = sum(self.subject_marks.values())
        maximum_marks = len(self.subject_marks) * 100

        print(f"Total Marks : {total_marks}/{maximum_marks}")
        print(f"Percentage  : {self.calculate_percentage()}%")
        print(f"Grade       : {self.calculate_grade()}")
        print(f"Attendance  : {self.calculate_attendance()}%")

        if self.calculate_percentage() >= 50:
            print("Result      : PASS")
        else:
            print("Result      : FAIL")

    def pay_fee(self):
        if self.fee["paid"]:
            print("\nFee has already been paid.")
        else:
            self.fee["paid"] = True
            print(f"\n₹{self.fee['amount']} Fee Paid Successfully.")

    def display(self):

        super().display()

        print(f"Roll Number : {self.roll_number}")
        print(f"Course      : {self.course}")
        print(f"Semester    : {self.semester}")
        print(f"Fee Status : {'Paid' if self.fee['paid'] else 'Pending'}")

    # ---------------- MAGIC METHODS ---------------- #

    def __str__(self):
        return f"{self.roll_number} - {self.name}"

    def __len__(self):
        return len(self.subject_marks)

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.roll_number == other.roll_number
        return False