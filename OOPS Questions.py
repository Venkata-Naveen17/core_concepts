# 1. Design a banking system with:
# • An abstract base class Account with deposit(), withdraw(),
# calculate_interest().
# • Subclasses: SavingsAccount, CurrentAccount, FixedDepositAccount.
# • Each account must:
# o Encapsulate balance (private)
# o Provide controlled access through properties
# o Override interest calculation differently
# • Include a static method to validate amount.
# • Include a class method to update bank-wide interest policies.
# Demonstrate:
# • Polymorphic behavior by iterating through all account types
# • Preventing direct access to balance
# • Multiple interest strategies

from abc import ABC, abstractmethod
class Account(ABC):
    bank_interest_rate = 5
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance   # private variable

    @property
    def balance(self):
        return self.__balance
    def deposit(self, amount):
        if self.validate_amount(amount):
            self.__balance += amount
            print(f"{amount} deposited")
    def withdraw(self, amount):
        if self.validate_amount(amount) and amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawn")
        else:
            print("Insufficient balance")

    @staticmethod
    def validate_amount(amount):
        return amount > 0
    @classmethod
    def update_interest_policy(cls, rate):
        cls.bank_interest_rate = rate
    @abstractmethod
    def calculate_interest(self):
        pass
class SavingsAccount(Account):
    def calculate_interest(self):
        return self.balance * 0.04
class CurrentAccount(Account):
    def calculate_interest(self):
        return self.balance * 0.02
class FixedDepositAccount(Account):
    def calculate_interest(self):
        return self.balance * 0.08
# Objects
a1 = SavingsAccount("Naveen", 10000)
a2 = CurrentAccount("Ravi", 15000)
a3 = FixedDepositAccount("Sai", 20000)
accounts = [a1, a2, a3]
# Polymorphism
for acc in accounts:
    print(type(acc).__name__, "Interest:", acc.calculate_interest())
# Encapsulation
print(a1.balance)
# print(a1.__balance)   # ERROR
'''
500.0
200.0
800.0'''


# 2. Build:
# • Vehicle base class
# • Car, Bike, Auto subclasses
# • A Driver class that contains a Vehicle
# • A Ride class that:
# o Calculates fare differently depending on the type of vehicle (polymorphism)
# o Stores driver + vehicle combination
# o Protects internal fare formula through encapsulation
# Also:
# • Use __str__ to print readable ride summaries.
# Show how composition + polymorphism interact.

class Vehicle:
    def fare(self, distance):
        return distance * 5
class Car(Vehicle):
    def fare(self, distance):
        return distance * 15
class Bike(Vehicle):
    def fare(self, distance):
        return distance * 8
class Auto(Vehicle):
    def fare(self, distance):
        return distance * 10
class Driver:
    def __init__(self, name, vehicle):
        self.name = name
        self.vehicle = vehicle
class Ride:
    def __init__(self, driver, distance):
        self.driver = driver
        self.__distance = distance

    def calculate_total(self):
        return self.driver.vehicle.fare(self.__distance)

    def __str__(self):
        return f"Driver: {self.driver.name}, Fare: {self.calculate_total()}"
car = Car()
d1 = Driver("Ravi", car)
ride1 = Ride(d1, 10)
print(ride1)
'''Driver: Ravi, Fare: 150'''

# 3. Create:
# • Abstract class PaymentMethod with pay(), validate()
# • Subclasses: CardPayment, WalletPayment, UPIPayment
# • Encapsulate user balance
# • Use @property to control reading available funds
# • Overload + operator to combine two payment methods into “split payment”
# • Demonstrate polymorphism through a checkout loop.

from abc import ABC, abstractmethod
class PaymentMethod(ABC):
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def validate(self):
        pass
    # Operator Overloading
    def __add__(self, other):
        return self.balance + other.balance
class CardPayment(PaymentMethod):

    def pay(self, amount):
        print("Paid using Card")

    def validate(self):
        print("Card Validated")
class WalletPayment(PaymentMethod):

    def pay(self, amount):
        print("Paid using Wallet")

    def validate(self):
        print("Wallet Validated")
class UPIPayment(PaymentMethod):

    def pay(self, amount):
        print("Paid using UPI")

    def validate(self):
        print("UPI Validated")
c = CardPayment(1000)
w = WalletPayment(500)
print(c + w)
payments = [c, w, UPIPayment(700)]
for p in payments:
    p.pay(100)
'''
1500
Paid using Card
Paid using Wallet
Paid using UPI'''


# 4. Create classes:
# • Person → base
# • MedicalStaff(Person)
# • Doctor(MedicalStaff)
# • Surgeon(Doctor)
# Requirements:
# • Hide sensitive data (e.g., salary, patient notes)
# • Abstract method perform_duty()
# • Each level overrides the method with more specific behavior
# • Use super() to chain constructor calls
# Demonstrate consistency across hierarchy.
from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def perform_duty(self):
        pass
class MedicalStaff(Person):

    def __init__(self, name, salary):
        super().__init__(name)
        self.__salary = salary

    def perform_duty(self):
        print("Medical staff working")
class Doctor(MedicalStaff):

    def perform_duty(self):
        super().perform_duty()
        print("Doctor treating patients")
class Surgeon(Doctor):

    def perform_duty(self):
        super().perform_duty()
        print("Surgeon performing surgery")
s = Surgeon("Ramesh", 90000)
s.perform_duty()

'''Medical staff working
Doctor treating patients
Surgeon performing surgery'''

# 5. Classes:
# • User
# • Instructor(User)
# • Student(User)
# • TeachingAssistant(Student, Instructor)
# Requirements:
# • Track course assignments privately
# • Ensure TAs override submit_work() and grade_work()
# • Print MRO and explain how Python resolves conflicts

class User:
    def submit_work(self):
        print("User submits work")
class Instructor(User):
    def grade_work(self):
        print("Instructor grades work")
class Student(User):
    def submit_work(self):
        print("Student submits assignment")
class TeachingAssistant(Student, Instructor):
    def grade_work(self):
        print("TA grades work")
    def submit_work(self):
        print("TA submits and grades")
ta = TeachingAssistant()
ta.submit_work()
ta.grade_work()
print(TeachingAssistant.mro())

'''TA submits and grades
TA grades work
[TeachingAssistant, Student, Instructor, User, object]'''

# 6. Create:
# • Product class with private price and quantity
# • Warehouse class containing multiple products
# • Overload:
# o + to merge warehouses
# o len() to return number of unique products
# o in operator to check if product exists
# • Provide class method to track total warehouses created

class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price
class Warehouse:
    count = 0
    def __init__(self):
        self.products = []
        Warehouse.count += 1
    def add_product(self, product):
        self.products.append(product)
    # +
    def __add__(self, other):
        new_warehouse = Warehouse()
        new_warehouse.products = self.products + other.products
        return new_warehouse
    # len()
    def __len__(self):
        return len(self.products)
    # in
    def __contains__(self, item):
        for p in self.products:
            if p.name == item:
                return True
        return False
w1 = Warehouse()
w2 = Warehouse()
p1 = Product("Laptop", 50000)
p2 = Product("Phone", 20000)
w1.add_product(p1)
w2.add_product(p2)
w3 = w1 + w2
print(len(w3))
print("Laptop" in w3)

'''2
True'''

# 7. Design:
# • Abstract class MediaFile with play(), stop()
# • Subclasses: MP3File, MP4File, WAVFile
# • Private file path validation done internally
# • A function start_player(media) that works with ANY object that has play()
# (duck typing)
# Demonstrate mixing true polymorphism + duck typing.

from abc import ABC, abstractmethod
class MediaFile(ABC):
    @abstractmethod
    def play(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class MP3File(MediaFile):
    def play(self):
        print("Playing MP3")
    def stop(self):
        print("Stopping MP3")
class MP4File(MediaFile):
    def play(self):
        print("Playing MP4")
    def stop(self):
        print("Stopping MP4")
class WAVFile(MediaFile):
    def play(self):
        print("Playing WAV")
    def stop(self):
        print("Stopping WAV")
def start_player(media):
    media.play()
m1 = MP3File()
m2 = MP4File()
start_player(m1)
start_player(m2)

'''
Playing MP3
Playing MP4'''

# 8. Create:
# • Abstract class StatementFormatter
# • Subclasses: PDFFormatter, JSONFormatter, TextFormatter
# • Overload __call__() so that formatters can be used like functions
# • Overload __repr__ for debugging
# • Demonstrate polymorphic behavior in a reporting pipeline

from abc import ABC, abstractmethod
class StatementFormatter(ABC):
    @abstractmethod
    def format(self, data):
        pass
    # Object can be called like function
    def __call__(self, data):
        return self.format(data)
    # Debugging
    def __repr__(self):
        return "Formatter Object"
class PDFFormatter(StatementFormatter):
    def format(self, data):
        return f"PDF Format: {data}"
class JSONFormatter(StatementFormatter):
    def format(self, data):
        return f"JSON Format: {data}"
class TextFormatter(StatementFormatter):
    def format(self, data):
        return f"TEXT Format: {data}"
formats = [
    PDFFormatter(),
    JSONFormatter(),
    TextFormatter()
]
for f in formats:
    print(f("Report Data"))

'''
PDF Format: Report Data
JSON Format: Report Data
TEXT Format: Report Data'''

# 9. Classes:
# • LightDevice
# • SecurityDevice
# • SmartCamera(LightDevice, SecurityDevice)
# Requirements:
# • Resolve method conflicts using MRO
# • Encapsulate internal camera logs
# • SmartCamera overrides both parents’ behaviors
# • Use super() responsibly in multiple inheritance

class LightDevice:
    def turn_on(self):
        print("Light Device ON")
class SecurityDevice:
    def turn_on(self):
        print("Security Device ON")
class SmartCamera(LightDevice, SecurityDevice):
    def __init__(self):
        self.__logs = []
    def turn_on(self):
        super().turn_on()
        print("Smart Camera ON")
s = SmartCamera()
s.turn_on()
print(SmartCamera.mro())

'''
Light Device ON
Smart Camera ON
[SmartCamera, LightDevice, SecurityDevice, object]'''

# 10. Create:
# • Abstract class MenuItem with get_price()
# • Subclasses: Pizza, Burger, Drink
# • Order class containing a list of items (composition)
# • Encapsulate the list internally
# • Override methods to apply custom pricing logic for each food type

from abc import ABC, abstractmethod
class MenuItem(ABC):
    @abstractmethod
    def get_price(self):
        pass
class Pizza(MenuItem):
    def get_price(self):
        return 200
class Burger(MenuItem):
    def get_price(self):
        return 120
class Drink(MenuItem):
    def get_price(self):
        return 50
class Order:
    def __init__(self):
        self.__items = []
    def add_item(self, item):
        self.__items.append(item)
    def total_bill(self):
        total = 0
        for item in self.__items:
            total += item.get_price()
        return total
o = Order()
o.add_item(Pizza())
o.add_item(Burger())
o.add_item(Drink())
print(o.total_bill())

'''370'''

# 11. Create:
# • Class Applicant with private skills list
# • Overload:
# o + to add skill
# o - to remove skill
# o == to compare applicants who have identical skill sets
# • Use inheritance to create ExperiencedApplicant with additional fields

class Applicant:
    def __init__(self, name):
        self.name = name
        self.__skills = []
    def show_skills(self):
        print(self.__skills)
    # +
    def __add__(self, skill):
        self.__skills.append(skill)
        return self
    # -
    def __sub__(self, skill):
        if skill in self.__skills:
            self.__skills.remove(skill)
        return self
    # ==
    def __eq__(self, other):
        return self.__skills == other.__skills
class ExperiencedApplicant(Applicant):
    def __init__(self, name, years):
        super().__init__(name)
        self.years = years
a1 = Applicant("Ravi")
a2 = Applicant("Kiran")
a1 + "Python"
a1 + "Java"
a2 + "Python"
a2 + "Java"
print(a1 == a2)
a1.show_skills()

'''True
['Python', 'Java']'''

# 12. Create:
# • Character → base class
# • Warrior, Archer, Mage subclasses
# Each subclass:
# • Overrides attack()
# • Encapsulates health with @property
# • Prevents negative HP
# • Uses class attributes for shared attributes (e.g., stamina_cost)
# Demonstrate polymorphic combat simulation.

class Character:
    stamina_cost = 10
    def __init__(self, health):
        self.__health = health
    @property
    def health(self):
        return self.__health
    @health.setter
    def health(self, value):
        if value >= 0:
            self.__health = value
    def attack(self):
        print("Character attacks")
class Warrior(Character):
    def attack(self):
        print("Warrior attacks with sword")
class Archer(Character):
    def attack(self):
        print("Archer attacks with arrow")
class Mage(Character):
    def attack(self):
        print("Mage attacks with magic")
players = [
    Warrior(100),
    Archer(90),
    Mage(80)
]
for p in players:
    p.attack()

'''Warrior attacks with sword
Archer attacks with arrow
Mage attacks with magic'''

# 13. Build:
# • Transport abstract class
# • Subclasses: Taxi, Bus, Train
# • Each implements:
# o calculate_fare() differently
# • Use static method to validate distance
# • Encapsulate fare state
# • Add class method to update government tax slab

from abc import ABC, abstractmethod
class Transport(ABC):
    tax = 5
    def __init__(self):
        self.__fare = 0
    @staticmethod
    def validate_distance(distance):
        return distance > 0
    @classmethod
    def update_tax(cls, value):
        cls.tax = value
    @abstractmethod
    def calculate_fare(self, distance):
        pass
class Taxi(Transport):
    def calculate_fare(self, distance):
        return distance * 15
class Bus(Transport):
    def calculate_fare(self, distance):
        return distance * 5
class Train(Transport):
    def calculate_fare(self, distance):
        return distance * 2
t1 = Taxi()
t2 = Bus()
t3 = Train()
print(t1.calculate_fare(10))
print(t2.calculate_fare(10))
print(t3.calculate_fare(10))

'''
150
50
20'''

# 14. Design:
# • Abstract class Model with train(), predict()
# • Implement LinearRegressionModel and DecisionTreeModel(just print or
# write a logic, focus on calling and concept)
# • A Pipeline class that:
# o Accepts any model
# o Uses composition to chain transformations
# o Overloads __call__() to run predictions
# • Encapsulates internal steps

from abc import ABC, abstractmethod
class Model(ABC):
    @abstractmethod
    def train(self):
        pass
    @abstractmethod
    def predict(self):
        pass
class LinearRegressionModel(Model):
    def train(self):
        print("Linear Regression Training")
    def predict(self):
        return "Linear Regression Prediction"
class DecisionTreeModel(Model):
    def train(self):
        print("Decision Tree Training")
    def predict(self):
        return "Decision Tree Prediction"
class Pipeline:
    def __init__(self, model):
        self.__model = model
    def __call__(self):
        return self.__model.predict()
m1 = LinearRegressionModel()
p1 = Pipeline(m1)
m1.train()
print(p1())

'''Linear Regression Training
Linear Regression Prediction'''

# 15. Classes:
# • User
# Create a mini version of Amazon with:
# • Product
# • Seller(User)
# • Buyer(User)
# • Order
# • Cart

from abc import ABC, abstractmethod
class User(ABC):
    total_users = 0
    def __init__(self, name, password):
        self.name = name
        self.__password = password
        User.total_users += 1
    @abstractmethod
    def get_role(self):
        pass
class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.__price = price
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, value):
        if value > 0:
            self.__price = value
    @staticmethod
    def validate_product_id(pid):
        return len(pid) > 0
    def __str__(self):
        return f"{self.name} - {self.price}"
class Cart:
    def __init__(self):
        self.__items = []
    # +
    def __add__(self, product):
        self.__items.append(product)
        return self
    # -
    def __sub__(self, product):
        if product in self.__items:
            self.__items.remove(product)
        return self
    def show_cart(self):
        for item in self.__items:
            print(item)
class Seller(User):
    def get_role(self):
        return "Seller"
class Buyer(User):
    def __init__(self, name, password):
        super().__init__(name, password)
        self.cart = Cart()
    def get_role(self):
        return "Buyer"
p1 = Product("P101", "Laptop", 50000)
p2 = Product("P102", "Phone", 20000)
b1 = Buyer("Ravi", "1234")
b1.cart + p1
b1.cart + p2
b1.cart.show_cart()
print("Role:", b1.get_role())
print("Total Users:", User.total_users)

'''
Laptop - 50000
Phone - 20000
Role: Buyer
Total Users: 1'''