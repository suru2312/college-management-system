from teacher import Teacher
from student import Student

marks = {
    "Python": 85,
    "Java": 80
}

attendance = {
    "present": 90,
    "total_classes": 100
}

student = Student(
    1,
    "Rahul",
    20,
    "Male",
    "9876543210",
    "S101",
    "BCA",
    3,
    marks,
    attendance
)

teacher = Teacher(
    101,
    "Amit",
    35,
    "Male",
    "9876543211",
    "T101",
    "Python",
    50000
)

teacher.display()

teacher.update_marks(student, 95)

student.view_result()

teacher.take_attendance(student)

print(student.calculate_attendance())