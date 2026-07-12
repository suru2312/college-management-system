from library import Library
from accounts import Accounts
from classroom import Classroom

class College:
    def __init__(self, students=None):
        self.students = students if students else []
        self.library = Library()
        self.accounts = Accounts()
        self.classroom = Classroom()