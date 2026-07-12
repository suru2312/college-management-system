from exceptions import InvalidMarksError, InvalidAgeError, StudentNotFoundError, DuplicateRollNumberError

class Person:
    """
    Parent class for all people in the college.
    """

    def __init__(self, person_id, name, age, gender, mobile):
        self.person_id = person_id
        self.name = name
        self.age = age
        if age < 18:
            raise InvalidAgeError("Age must be 18 or above.")
        self.gender = gender
        self.mobile = mobile

    def login(self):
        print(f"\n{self.name} logged in successfully.")

    def logout(self):
        print(f"\n{self.name} logged out successfully.")

    def display(self):
        print("\n----- Person Details -----")
        print(f"ID          : {self.person_id}")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Gender      : {self.gender}")
        print(f"Mobile      : {self.mobile}")