# python methods 2.1
'''1 Create a class Student with instance attributes name and marks.
Add an instance method is_passed() that returns True if marks > 40.
Then create 2 student objects and print whether each has passed or failed.'''

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def is_passed(self):
        return self.marks > 40

s1=Student("Ravi",75)
s2=Student("Asha",32)
print(s1.is_passed())   #true
print(s2.is_passed())   #false
'''
name="Ravi"
marks=75
75>40 True'''

'''Q2. Create a class Employee with attributes name and company_name = "TechCorp".
Add a class method change_company(cls, new_name) to update the company name for all employees.
Demonstrate how this change affects all instances.
'''
class Employee:
    company_name="TechCorp"

    def __init__(self,name):
        self.name=name

    @classmethod
    def change_company(cls,new_name):
        cls.company_name=new_name

e1=Employee("John")
e2=Employee("Sam")
print(e1.company_name)
Employee.change_company("Infosys")
print(e1.company_name)
print(e2.company_name)
'''
TechCorp
Infosys
Infosys'''

'''Q3. Create a class MathOps with a static method is_even(num) that returns True if the number is even.
Then call it both from the class and an instance.
'''
class MathOps:

    @staticmethod
    def is_even(num):
        return num%2==0

print(MathOps.is_even(8))
m=MathOps()
print(m.is_even(5))
'''
True 8 % 2 =0
5 %2 =1  
False
'''

'''Q4. Create a class Car with:
•	instance attribute mileage
•	class attribute wheels = 4
Add an instance method display_specs() that prints mileage and wheels.
Then change wheels using a class method, and print again.
'''
class Car:
    wheels=4

    def __init__(self,mileage):
        self.mileage=mileage

    def display_specs(self):
        print(self.mileage,self.wheels)

    @classmethod
    def change_wheels(cls,w):
        cls.wheels=w
c=Car(18)
c.display_specs()
Car.change_wheels(6)
c.display_specs()
'''
18 4
18 6'''

'''Q5. Create a class Temperature with:
•	instance attribute celsius
•	a static method to_fahrenheit(celsius)
•	an instance method show_conversion() that uses the static method to print both values.
'''
class Temperature:

    def __init__(self,celsius):
        self.celsius=celsius

    @staticmethod
    def to_fahrenheit(c):
        return (c*9/5)+32

    def show_conversion(self):
        print(self.celsius)
        print(self.to_fahrenheit(self.celsius))

t=Temperature(30)
t.show_conversion()
'''
30
86.0'''

'''Q6. Create a class Book with:
•	instance attributes title, author
•	a class variable total_books
•	a class method from_string(cls, book_str) that creates an object from "title-author" format
•	a static method is_valid_title(title) that checks if title has at least 3 characters
•	increment total_books for every book created
'''
class Book:
    total_books=0

    def __init__(self,title,author):
        self.title=title
        self.author=author
        Book.total_books+=1

    @classmethod
    def from_string(cls,s):
        t,a=s.split("-")
        return cls(t,a)

    @staticmethod
    def is_valid_title(title):
        return len(title)>=3
b1=Book("Python","Guido")
b2=Book.from_string("Java-James")
print(Book.total_books)
print(Book.is_valid_title("AI"))
'''
2
False'''

'''Q7. Create a class Employee with:
•	instance attributes: name, base_salary
•	class variable: bonus_rate = 0.1
•	instance method: final_salary() → base_salary + (base_salary × bonus_rate)
•	class method: update_bonus(cls, new_rate) → updates bonus for all employees
•	static method: is_valid_salary(sal) → checks if salary > 0
Create two employees, show final salaries, update bonus rate, and show again.'''
class Employee:
    bonus_rate=.1

    def __init__(self,name,salary):
        self.name=name
        self.base_salary=salary

    def final_salary(self):
        return self.base_salary+(self.base_salary*self.bonus_rate)

    @classmethod
    def update_bonus(cls,r):
        cls.bonus_rate=r

e=Employee("Tom",50000)
print(e.final_salary())
Employee.update_bonus(.2)
print(e.final_salary())
'''
55000.0
60000.0'''

'''Q8. Create a class Course with:
•	class variable total_students
•	instance variable student_name
•	instance method enroll() → increments total_students
•	class method show_total(cls) → prints total students
•	static method is_eligible(age) → returns True if age ≥ 18
Demonstrate enrolling multiple students and show total count.
'''
class Course:
    total_students=0

    def __init__(self,name):
        self.student_name=name

    def enroll(self):
        Course.total_students+=1

    @classmethod
    def show_total(cls):
        print(cls.total_students)

    @staticmethod
    def is_eligible(age):
        return age>=18

a=Course("Ravi")
b=Course("Anu")
a.enroll()
b.enroll()
Course.show_total()
print(Course.is_eligible(20))
'''
2
True'''

'''Q9. Create a class BankAccount with:
•	class variable bank_name
•	instance variables holder and balance
•	instance method deposit(amount)
•	class method change_bank_name(cls, new_name)
•	static method validate_amount(amount) → returns True if amount > 0
Show transactions and how static + class methods work together.
'''
class BankAccount:
    bank_name="SBI"

    def __init__(self,h,b):
        self.holder=h
        self.balance=b

    def deposit(self,a):
        self.balance+=a

    @classmethod
    def change_bank_name(cls,n):
        cls.bank_name=n

    @staticmethod
    def validate_amount(a):
        return a>0
a=BankAccount("Ravi",5000)
a.deposit(2000)
print(a.balance)
BankAccount.change_bank_name("HDFC")
print(a.bank_name)
'''
7000
HDFC'''

'''Q10. Create a class Student with:
•	class variable passing_marks = 40
•	instance attributes name, marks
•	instance method result() → prints pass/fail using class variable
•	class method update_passing_marks(cls, new_marks)
•	static method grade_category(marks) → returns "A", "B", "C" based on score ranges
Use all three in a program that:
1.	Creates students
2.	Updates the passing criteria
3.	Displays grade category and result
'''
class Student:
    passing_marks=40

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def result(self):
        if self.marks>=self.passing_marks:
            print("Pass")
        else:
            print("Fail")

    @classmethod
    def update_passing_marks(cls,m):
        cls.passing_marks=m

    @staticmethod
    def grade_category(m):
        if m>=80:
            return "A"
        elif m>=60:
            return "B"
        else:
            return "C"

s=Student("Naveen",65)
print(Student.grade_category(65))
s.result()
Student.update_passing_marks(70)
s.result()
'''
B
Pass
Fail'''
