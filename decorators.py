from functools import wraps

def welcome(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("*" * 50)
        print("WELCOME TO COLLEGE MANAGEMENT SYSTEM")
        print("*" * 50)
        return func(*args, **kwargs)
    return wrapper