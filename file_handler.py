import database

def save_students():
    with open("students.txt", "w") as file:
        for student in database.students:
            marks = ";".join(
                [
                    f"{subject}:{marks}"
                    for subject, marks in student.subject_marks.items()
                ]
            )
            file.write(
                f"{student.person_id},"
                f"{student.name},"
                f"{student.roll_number},"
                f"{student.course},"
                f"{student.semester},"
                f"{marks}\n"
            )

def save_teachers():
    with open("teachers.txt", "w") as file:
        for teacher in database.teachers:
            file.write(
                f"{teacher.employee_id},"
                f"{teacher.name},"
                f"{teacher.subject},"
                f"{teacher.salary}\n"
            )