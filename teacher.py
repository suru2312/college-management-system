from person import Person
from exceptions import InvalidMarksError, InvalidAgeError, StudentNotFoundError, DuplicateRollNumberError

MIN_MARKS = 0
MAX_MARKS = 100

class Teacher(Person):

    def __init__(self, person_id, name, age, gender, mobile,
        employee_id, subject, salary):
        super().__init__(person_id, name, age, gender, mobile)

        self.employee_id = employee_id
        self.subject = subject
        self.salary = salary

    # ---------------- PROPERTY ---------------- #

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = value

    # ---------------- METHODS ---------------- #

    def add_marks(self, student, marks):
        if self.subject not in student.subject_marks:
            print(f"{self.subject} is not assigned to this student.")
            return

        if MIN_MARKS <= marks <= MAX_MARKS:
            updated_marks = student.subject_marks.copy()
            updated_marks[self.subject] = marks
            student.subject_marks = updated_marks
            print(f"{student.name}'s {self.subject} marks added successfully.")
        else:
            raise ("Marks must be between 0 and 100.")

    def update_marks(self, student, marks):
        self.add_marks(student, marks)

    def take_attendance(self, student, present=True):
        student.attendance["total_classes"] += 1
        if present:
            student.attendance["present"] += 1
        print("Attendance Updated Successfully.")

    def display(self):
        super().display()
        print(f"Employee ID : {self.employee_id}")
        print(f"Subject     : {self.subject}")
        print(f"Salary      : ₹{self.salary}")

    # ---------------- MAGIC METHODS ---------------- #

    def __str__(self):
        return f"{self.employee_id} - {self.name}"

    def __eq__(self, other):
        if isinstance(other, Teacher):
            return self.employee_id == other.employee_id
        return False