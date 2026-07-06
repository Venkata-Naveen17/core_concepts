'''1.  Create a BankAccount class that stores:
• account number
• balance (should not be directly modifiable)
You must:
1. Make the balance attribute inaccessible from outside.
2. Provide functions to deposit/withdraw that validate the amount.
3. Prevent withdrawal if balance becomes negative.
4. Show what happens if someone tries to modify balance directly and why
encapsulation prevents it.'''

# 1. BankAccount Class

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance   # private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")

        elif amount > self.__balance:
            print("Insufficient balance")

        else:
            self.__balance -= amount
            print("Withdrawn:", amount)

    def get_balance(self):
        return self.__balance


# Creating object
acc = BankAccount("SB101", 5000)

acc.deposit(1000)
acc.withdraw(2000)

print("Current Balance:", acc.get_balance())

# Trying to modify directly
acc.__balance = 100000

print("After direct modification attempt:")
print(acc.__balance)          # creates new attribute outside class
print(acc.get_balance())      # original balance unchanged

'''2. Design a Student class where marks: 
• should always be between 0 and 100 
• should never be set directly 
Enable updating marks only through a controlled method that performs range 
checks. 
Demonstrate: 
• trying to assign marks manually 
• why encapsulation protects invalid states'''

class Student:
    def __init__(self, name):
        self.name = name
        self.__marks = 0

    def update_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated")
        else:
            print("Invalid marks")

    def get_marks(self):
        return self.__marks


s1 = Student("Naveen")

s1.update_marks(85)
print("Marks:", s1.get_marks())

# Wrong manual assignment
s1.__marks = 500

print("Manual assignment:", s1.__marks)
print("Actual Marks:", s1.get_marks())

'''3. Create a SecureFile class that: 
• stores content privately 
• provides a method read(password) 
• refuses access if the password is incorrect 
• logs an "Unauthorized attempt" internally (cannot be accessed from outside)'''

class SecureFile:
    def __init__(self, content, password):
        self.__content = content
        self.__password = password
        self.__logs = []

    def read(self, password):
        if password == self.__password:
            return self.__content
        else:
            self.__logs.append("Unauthorized attempt")
            return "Access Denied"


file1 = SecureFile("Secret Data", "admin123")

print(file1.read("wrong"))
print(file1.read("admin123"))

# Trying to access logs
# print(file1.__logs)   # Error

'''4.Design an Employee class where: 
• salary is hidden 
• outsiders cannot read salary directly 
• use getter method that logs each access attempt 
• provide a method to update salary but only if the new salary is higher (prevent 
accidental downgrade)'''

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        print("Salary accessed")
        return self.__salary

    def update_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print("Salary updated")
        else:
            print("New salary must be higher")


emp = Employee("Ravi", 50000)

print(emp.get_salary())

emp.update_salary(60000)
print(emp.get_salary())

emp.update_salary(40000)

'''5. Create a Product class where: 
• price cannot be negative 
• discount cannot exceed 70% 
• internal final price calculation should not be directly exposed 
Provide only one public method get_final_price().'''

class Product:
    def __init__(self, price, discount):
        self.__price = 0
        self.__discount = 0

        self.set_price(price)
        self.set_discount(discount)

    def set_price(self, price):
        if price >= 0:
            self.__price = price
        else:
            print("Price cannot be negative")

    def set_discount(self, discount):
        if 0 <= discount <= 70:
            self.__discount = discount
        else:
            print("Discount cannot exceed 70%")

    def __calculate_final_price(self):
        return self.__price - (self.__price * self.__discount / 100)

    def get_final_price(self):
        return self.__calculate_final_price()


p1 = Product(1000, 20)

print("Final Price:", p1.get_final_price())

'''6. Create a Character class with: 
• private _health 
• methods to damage(points) and heal(points) 
• health cannot drop below 0 or exceed max limit 
• expose only current health through a read-only getter'''

class Character:
    def __init__(self, health, max_health):
        self.__health = health
        self.__max_health = max_health

    def damage(self, points):
        self.__health -= points

        if self.__health < 0:
            self.__health = 0

    def heal(self, points):
        self.__health += points

        if self.__health > self.__max_health:
            self.__health = self.__max_health

    @property
    def health(self):
        return self.__health


c1 = Character(80, 100)

c1.damage(50)
print(c1.health)

c1.damage(100)
print(c1.health)

c1.heal(200)
print(c1.health)

'''7. Create: 
• An Engine class with private state like temperature 
• A Car class that uses an Engine but should: 
o Not allow users to manipulate engine temperature 
o Only expose methods like start_car() or cool_engine() 
Demonstrate why giving direct engine access is dangerous.'''

class Engine:
    def __init__(self):
        self.__temperature = 25

    def heat_up(self):
        self.__temperature += 50

    def cool_down(self):
        self.__temperature -= 30

        if self.__temperature < 25:
            self.__temperature = 25

    def get_temperature(self):
        return self.__temperature


class Car:
    def __init__(self):
        self.__engine = Engine()

    def start_car(self):
        self.__engine.heat_up()
        print("Car started")

    def cool_engine(self):
        self.__engine.cool_down()
        print("Engine cooled")

    def engine_status(self):
        print("Temperature:", self.__engine.get_temperature())


car = Car()

car.start_car()
car.engine_status()

car.cool_engine()
car.engine_status()

# Dangerous direct access
# car.__engine.__temperature = 1000

'''8. Create a ShoppingCart class where: 
• items are stored privately 
• users cannot directly modify item list 
• only add/remove methods are allowed 
• provide a method to get a safe copy of the cart items (not direct reference to internal 
list)'''

class ShoppingCart:
    def __init__(self):
        self.__items = []

    def add_item(self, item):
        self.__items.append(item)

    def remove_item(self, item):
        if item in self.__items:
            self.__items.remove(item)

    def get_items(self):
        return self.__items.copy()


cart = ShoppingCart()

cart.add_item("Laptop")
cart.add_item("Mouse")

items = cart.get_items()

print(items)

# modifying copied list
items.append("Hacked Item")

print("Copied List:", items)
print("Original Cart:", cart.get_items())

'''9. Implement a class incorrectly first: 
• Attendance stored in a list 
• Exposed directly so any outside code can modify it 
Then redesign properly: 
• Make attendance private 
• Provide controlled methods for marking attendance only 
Explain the difference.'''
# wrong design
class BadAttendance:
    def __init__(self):
        self.attendance = []


a1 = BadAttendance()

a1.attendance.append("Present")
a1.attendance.append("Fake Entry")

print(a1.attendance)

# correct design
class GoodAttendance:
    def __init__(self):
        self.__attendance = []

    def mark_present(self, student):
        self.__attendance.append((student, "Present"))

    def get_attendance(self):
        return self.__attendance.copy()


g1 = GoodAttendance()

g1.mark_present("Naveen")

print(g1.get_attendance())

# g1.__attendance.append("Fake")

'''10. Create a class using @property and @setter for a private attribute. 
Then: 
1. Show correct usage 
2. Show how forgetting to use underscore prefix breaks encapsulation 
3. Show what happens if you implement a setter without validation 
Focus: Python-specific encapsulation pitfalls, misuse of properties. '''

class Person:
    def __init__(self, age):
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value >= 0:
            self.__age = value
        else:
            print("Invalid age")


p1 = Person(20)

# Correct usage
p1.age = 25
print(p1.age)

# Invalid value
p1.age = -5
print(p1.age)

