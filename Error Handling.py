#1 • Create a class Person whose constructor takes age as an argument.
# Raise a ValueError if the age is less than 0.

class Person:
    def __init__(self, age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.age = age
# Example
try:
    p1 = Person(25)
    print("Person age:", p1.age)
    p2 = Person(-5)
except ValueError as e:
    print("Error:", e)

'''Person age: 25
Error: Age cannot be negative'''

# 2• Write a function named find_length(obj) that uses a loop to calculate the
# length of the given object without using the built-in len() function. The
# function should return the calculated length if the object is iterable. If a
# non-iterable object such as an integer is passed, the function should raise and
# handle a TypeError, and print an appropriate error message explaining what
# happens when an integer is sent as input.

def find_length(obj):
    try:
        count = 0
        for i in obj:
            count += 1
        return count
    except TypeError:
        print("Error: Integer object is not iterable")
# Example
print(find_length([1, 2, 3, 4]))
print(find_length("Python"))
find_length(10)
'''
4
6
Error: Integer object is not iterable'''

#3 • Create a class Student with an attribute marks. Implement a method
# set_marks(marks) that raises a ValueError if marks are not in the range 0 to
# 100.

class Student:
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks should be between 0 and 100")
        self.marks = marks
        print("Marks stored:", self.marks)
# Example
s = Student()
try:
    s.set_marks(85)
    s.set_marks(120)
except ValueError as e:
    print("Error:", e)
'''
Marks stored: 85
Error: Marks should be between 0 and 100'''

#4 • Create a custom exception named InvalidAgeError. Create a class Voter with a
# method check_eligibility(age) that raises this exception if age is less than 18.

class InvalidAgeError(Exception):
    pass
class Voter:
    def check_eligibility(self, age):
        if age < 18:
            raise InvalidAgeError("Age must be 18 or above")
        print("Eligible to vote")
# Example
v = Voter()
try:
    v.check_eligibility(16)
except InvalidAgeError as e:
    print("Error:", e)
'''
Error: Age must be 18 or above'''

#5 • Create a class BankAccount with an attribute balance. Implement a method
# withdraw(amount) that raises an exception if the withdrawal amount is greater
# than the available balance.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        if amount > self.balance:
            raise Exception("Insufficient balance")
        self.balance -= amount
        print("Remaining balance:", self.balance)
# Example
b = BankAccount(5000)
try:
    b.withdraw(2000)
    b.withdraw(4000)
except Exception as e:
    print("Error:", e)
'''
Remaining balance: 3000
Error: Insufficient balance'''

#6 • Create a class PasswordValidator with a method validate(password). Raise an
# exception if the password length is less than 8 characters.

class PasswordValidator:
    def validate(self, password):
        if len(password) < 8:
            raise Exception("Password must contain at least 8 characters")
        print("Valid Password")
# Example
p = PasswordValidator()
try:
    p.validate("abc123")
except Exception as e:
    print("Error:", e)
'''
Error: Password must contain at least 8 characters'''

#7 • Create a class UserInput with a method get_integer(value). Handle ValueError
# and TypeError using separate except blocks.

class UserInput:
    def get_integer(self, value):
        try:
            number = int(value)
            print("Integer value:", number)
        except ValueError:
            print("ValueError: Cannot convert to integer")
        except TypeError:
            print("TypeError: Invalid type given")
# Example
u = UserInput()
u.get_integer("25")
u.get_integer("hello")
u.get_integer(None)
'''
Integer value: 25
ValueError: Cannot convert to integer
TypeError: Invalid type given'''

#8 • Create a base class Shape with a method area() that raises
# NotImplementedError. Create a child class Rectangle that overrides and
# implements the area method.

class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area() method")
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
# Example
r = Rectangle(10, 5)
print("Area of Rectangle:", r.area())
'''
Area of Rectangle: 50'''

#9 • Create a class Service with a method that calls another method which raises an
# exception. Catch and handle the exception in the Service class.

class Service:
    def divide(self):
        number = 10 / 0
    def execute(self):
        try:
            self.divide()
        except Exception as e:
            print("Handled Error:", e)
# Example
s = Service()
s.execute()
'''
Handled Error: division by zero'''

#10 • Create a class Transaction with a method process() that uses try, except, and
# finally blocks to ensure a cleanup message is always printed.

class Transaction:
    def process(self):
        try:
            print("Transaction Started")
            amount = 1000 / 0
        except Exception as e:
            print("Error:", e)
        finally:
            print("Cleanup message always printed")
# Example
t = Transaction()
t.process()
'''
Transaction Started
Error: division by zero
Cleanup message always printed'''

#11 • Create a class LoginSystem with a method login(password) that raises an
# exception for an incorrect password and handles the exception outside the class.

class LoginSystem:
    def login(self, password):
        correct_password = "admin123"
        if password != correct_password:
            raise Exception("Incorrect Password")
        print("Login Successful")
# Example
l = LoginSystem()
try:
    l.login("wrongpass")
except Exception as e:
    print("Error:", e)
'''
Error: Incorrect Password'''