from library import Library
from accounts import Accounts
from classroom import Classroom

class College:
    def __init__(self):
        self.library = Library()
        self.accounts = Accounts()
        self.classroom = Classroom()