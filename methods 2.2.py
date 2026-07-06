'''
Python Methods -2
Q1. Create a class Student that:
•	Keeps track of the total number of students created.
•	Determines whether a student passed or failed based on a shared passing mark.
•	Provides a method to curve marks by increasing everyone’s marks by a percentage.
•	Has a utility to convert marks (0–100) into letter grades (A, B, C, etc.).
Demonstrate:
1.	Creating multiple students.
2.	Applying a grading curve.
3.	Displaying updated results with letter grades.'''
print("===1. student curve and grade===")
class Student:
    total_students=0
    passing_marks=40

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.total_students+=1

    def result(self):
        return self.marks>=Student.passing_marks

    @classmethod
    def curve_marks(cls,percent,students):
        for s in students:
            s.marks=s.marks+(s.marks*percent/100)

    @staticmethod
    def grade(m):
        if m>=80:
            return "A"
        elif m>=60:
            return "B"
        else:
            return "C"
s1=Student("Ravi",70)
s2=Student("Anu",50)
Student.curve_marks(10,[s1,s2])
print(s1.marks,Student.grade(s1.marks))
print(s2.marks,Student.grade(s2.marks))
'''77.0 B
55.0 C'''
'''
Q2. Design a class Product that:
•	Maintains a base tax rate applicable to all products.
•	Each product has a name and base price.
•	Has a method to compute final price including tax.
•	Can change tax rate for all products using one method.
•	Includes a function to check whether a given price is valid or not (non-negative and realistic).
Demonstrate:
1.	Creating multiple products.
2.	Changing the tax rate.
3.	Showing updated prices and validity checks.'''
print("=== 2.product price and tax rate ===")
class Product:
    tax_rate=.1

    def __init__(self,name,price):
        self.name=name
        self.price=price

    def final_price(self):
        return self.price+(self.price*self.tax_rate)

    @classmethod
    def change_tax(cls,t):
        cls.tax_rate=t

    @staticmethod
    def valid_price(p):
        return p>=0
p=Product("Laptop",50000)
print(p.final_price())
Product.change_tax(.2)
print(p.final_price())
print(Product.valid_price(100))
'''
55000.0
60000.0
True'''
'''
Q3. Create an Employee class that:
•	Keeps a minimum experience required for promotion (shared across all employees).
•	Stores employee name, experience, and department.
•	Has a method to check eligibility for promotion.
•	Provides a function to update promotion criteria globally.
•	Offers a general tool that checks if a given department is valid (like “HR”, “Tech”, “Admin”).
Demonstrate:
1.	Creating employees from different departments.
2.	Changing promotion criteria.
3.	Displaying eligibility results and department validation.'''
print("=== 3 employee promotion ===")
class Employee:
    min_exp=5

    def __init__(self,name,exp,dept):
        self.name=name
        self.exp=exp
        self.dept=dept

    def eligible(self):
        return self.exp>=Employee.min_exp

    @classmethod
    def update_promotion(cls,x):
        cls.min_exp=x

    @staticmethod
    def valid_dept(d):
        return d in ["HR","Tech","Admin"]
e=Employee("Ram",6,"Tech")
print(e.eligible())
Employee.update_promotion(7)
print(e.eligible())
print(Employee.valid_dept("Tech"))
'''True
False
True'''
'''
Q4. Build a Loan class that:
•	Has a common interest rate for all loans.
•	Each object stores borrower name and principal.
•	Calculates total payable amount.
•	Provides a function to update the interest rate.
•	Provides a static function to check loan eligibility (e.g., salary > certain threshold).
Demonstrate:
1.	Creating multiple loan accounts.
2.	Updating interest rates.
3.	Checking eligibility and total repayment for borrowers.'''
print("=== 4. loan ===")
class Loan:
    rate=.08

    def __init__(self,name,p):
        self.name=name
        self.principal=p

    def payable(self):
        return self.principal+(self.principal*self.rate)

    @classmethod
    def update_rate(cls,r):
        cls.rate=r

    @staticmethod
    def eligible(salary):
        return salary>30000
l=Loan("Amit",100000)
print(l.payable())
Loan.update_rate(.1)
print(l.payable())
print(Loan.eligible(40000))
'''108000.0
110000.0
True'''
'''Q5. Create a class Course that:
•	Tracks total courses created.
•	Each course has a title, duration, and enrolled_students.
•	Provides a method to enroll a new student.
•	Allows updating the minimum duration for a valid course across all instances.
•	Has a static function to check if a given duration is realistic (not negative, not too large).
Demonstrate:
1.	Creating multiple courses.
2.	Enrolling students.
3.	Updating minimum duration and checking durations.'''
print("=== 5.course ===")
class Course:
    total_courses=0
    min_duration=1

    def __init__(self,title,duration):
        self.title=title
        self.duration=duration
        self.enrolled_students=0
        Course.total_courses+=1

    def enroll(self):
        self.enrolled_students+=1

    @classmethod
    def update_duration(cls,d):
        cls.min_duration=d

    @staticmethod
    def valid_duration(d):
        return d>0 and d<60
c=Course("Python",6)
c.enroll()
c.enroll()
print(c.enrolled_students)
print(Course.valid_duration(6))
'''2
True'''

'''Q6. Design a class Vehicle that:
•	Keeps a record of service charge rate common to all vehicles.
•	Each vehicle has a model, kilometers_run, and service history.
•	Has a function to calculate service charge based on km and rate.
•	Provides a method to update the service rate for all vehicles.
•	Provides a static tool to check if a vehicle model is eligible for service (not older than 15 years).
Demonstrate:
1.	Creating vehicles with different km and models.
2.	Updating the service rate.
3.	Showing charges and eligibility checks.'''
print("=== 6. vehicle ===")
class Vehicle:
    service_rate=2

    def __init__(self,model,km):
        self.model=model
        self.km=km

    def charge(self):
        return self.km*self.service_rate

    @classmethod
    def update_rate(cls,r):
        cls.service_rate=r

    @staticmethod
    def eligible(years):
        return years<=15
v=Vehicle("Honda",1000)
print(v.charge())
Vehicle.update_rate(3)
print(v.charge())
print(Vehicle.eligible(10))
'''2000
3000
True'''

'''Q7. Build an Inventory class that:
•	Tracks the total number of items across all inventories.
•	Each instance maintains its own stock dictionary ({"item": quantity}).
•	Provides a method to add or remove stock.
•	Allows updating a minimum stock threshold globally.
•	Offers a static checker to verify if a stock level is below threshold.
Demonstrate:
1.	Managing multiple inventories.
2.	Adjusting stock threshold.
3.	Using static validation inside the instance logic.'''
print("=== 7. inventory ===")
class Inventory:
    min_stock=5

    def __init__(self):
        self.stock={}

    def add_stock(self,item,q):
        self.stock[item]=q

    @classmethod
    def update_threshold(cls,t):
        cls.min_stock=t

    @staticmethod
    def below_threshold(q):
        return q<Inventory.min_stock
i=Inventory()
i.add_stock("Pen",3)
print(i.stock)
print(Inventory.below_threshold(3))
'''
{'Pen': 3}
True'''

'''Q8. Create a HotelRoom class that:
•	Keeps a base price per night (shared).
•	Each room has room_number, nights_booked, and guest_name.
•	Has a method to calculate total bill.
•	Allows updating the base price across all rooms.
•	Provides a static utility to check if a number of nights is valid (e.g., positive integer only).
Demonstrate:
1.	Creating rooms and bookings.
2.	Changing base price.
3.	Checking bill updates and validation.'''
print("=== 8. hotel room ===")
class HotelRoom:
    base_price=2000

    def __init__(self,room,nights):
        self.room=room
        self.nights=nights

    def bill(self):
        return self.nights*self.base_price

    @classmethod
    def update_price(cls,p):
        cls.base_price=p

    @staticmethod
    def valid_nights(n):
        return n>0
r=HotelRoom(101,3)
print(r.bill())
HotelRoom.update_price(2500)
print(r.bill())
'''6000
7500'''

'''Q9. Design a LibraryMember class that:
•	Tracks total active members.
•	Each member has a name and books_borrowed count.
•	Has a function to borrow books, with borrowing limit common to all.
•	Allows updating borrowing limit globally.
•	Has a static function to check if book title is valid (non-empty string, reasonable length).
Demonstrate:
1.	Borrowing books for multiple users.
2.	Changing borrowing limits.
3.	Validating book titles before borrowing.'''
print("=== 9. library member ===")
class LibraryMember:
    borrow_limit=3

    def __init__(self,name):
        self.name=name
        self.books_borrowed=0

    def borrow(self):
        if self.books_borrowed<self.borrow_limit:
            self.books_borrowed+=1

    @classmethod
    def update_limit(cls,x):
        cls.borrow_limit=x

    @staticmethod
    def valid_title(t):
        return len(t)>0 and len(t)<30
m=LibraryMember("Naveen")
m.borrow()
m.borrow()
print(m.books_borrowed)
print(LibraryMember.valid_title("Python"))
'''2
True'''

'''Q10. Create a class Member that:
•	Has a shared BMI limit for “fit” status.
•	Each member stores name, height, weight.
•	Has a method to calculate BMI and check fit status.
•	Provides a function to update BMI limit for all members.
•	Offers a tool to check if height and weight entered are valid numbers.
Demonstrate:
1.	Creating multiple members.
2.	Updating BMI standard.
3.	Displaying fit status and input validity.'''
print("=== 10. BMI member ===")
class Member:
    bmi_limit=25

    def __init__(self,name,h,w):
        self.name=name
        self.height=h
        self.weight=w

    def bmi(self):
        return self.weight/(self.height**2)

    def fit(self):
        return self.bmi()<self.bmi_limit

    @classmethod
    def update_limit(cls,l):
        cls.bmi_limit=l

    @staticmethod
    def valid(h,w):
        return h>0 and w>0
m=Member("Raj",1.7,65)
print(round(m.bmi(),2))
print(m.fit())
Member.update_limit(22)
print(m.fit())
'''22.49
True
False'''