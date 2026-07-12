import database

from student import Student
from teacher import Teacher
from admin import Admin
from principal import Principal

def load_sample_data():
    # Prevent duplicate loading
    if database.students:
        return
    # ---------------- STUDENTS ---------------- #
    student1 = Student(
        1,
        "Rahul Sharma",
        20,
        "Male",
        "9876543210",
        "S101",
        "BCA",
        3,
        {
            "Python": 85,
            "Java": 90,
            "DBMS": 88,
            "Operating System": 80,
            "Computer Networks": 92
        },
        {
            "present": 90,
            "total_classes": 100
        }
    )

    student2 = Student(
        2,
        "Priya Singh",
        21,
        "Female",
        "9876543211",
        "S102",
        "BCA",
        3,
        {
            "Python": 91,
            "Java": 95,
            "DBMS": 90,
            "Operating System": 89,
            "Computer Networks": 94
        },
        {
            "present": 95,
            "total_classes": 100
        }
    )

    student3 = Student(
        3,
        "Aman Verma",
        20,
        "Male",
        "9876543212",
        "S103",
        "BCA",
        3,
        {
            "Python": 70,
            "Java": 75,
            "DBMS": 68,
            "Operating System": 72,
            "Computer Networks": 78
        },
        {
            "present": 85,
            "total_classes": 100
        }
    )

    student4 = Student(
        4,
        "Sneha Patel",
        22,
        "Female",
        "9876543213",
        "S104",
        "BCA",
        3,
        {
            "Python": 96,
            "Java": 94,
            "DBMS": 98,
            "Operating System": 95,
            "Computer Networks": 97
        },
        {
            "present": 98,
            "total_classes": 100
        }
    )

    student5 = Student(
        5,
        "Rohit Kumar",
        21,
        "Male",
        "9876543214",
        "S105",
        "BCA",
        3,
        {
            "Python": 60,
            "Java": 62,
            "DBMS": 65,
            "Operating System": 58,
            "Computer Networks": 61
        },
        {
            "present": 80,
            "total_classes": 100
        }
    )

    database.students.extend([
        student1,
        student2,
        student3,
        student4,
        student5
    ])

    # ---------------- TEACHERS ---------------- #

    teacher1 = Teacher(
        101,
        "Amit Sharma",
        35,
        "Male",
        "9876543201",
        "T101",
        "Python",
        50000
    )

    teacher2 = Teacher(
        102,
        "Neha Kapoor",
        40,
        "Female",
        "9876543202",
        "T102",
        "Java",
        55000
    )

    database.teachers.extend([
        teacher1,
        teacher2
    ])

    # ---------------- ADMIN ---------------- #

    admin = Admin(
        201,
        "Admin User",
        40,
        "Male",
        "9876543299",
        "A101"
    )

    database.admins.append(admin)

    # ---------------- PRINCIPAL ---------------- #

    principal = Principal(
        301,
        "Dr. Rajesh Mehta",
        55,
        "Male",
        "9876543288",
        "P101"
    )

    database.principals.append(principal)

    print("\nSample data loaded successfully.")