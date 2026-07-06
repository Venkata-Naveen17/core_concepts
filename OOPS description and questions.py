# 1. You are building a notification system for a large-scale application such as a
# banking platform or an online learning portal.
# The system must support sending notifications through multiple channels such
# as email, SMS, and push notifications.
# Design a class named Notifier that represents the idea of sending a notification, not the
# actual implementation.
# This class must:
# • Contain a method named send(message) whose responsibility is to send a message
# to a user.
# • Not provide any implementation for send(), because the way an email is sent is
# fundamentally different from how an SMS or push notification is sent.
# • Force every class that represents a specific notification type to provide its own
# implementation of send().
# Now create three separate classes:
# • EmailNotifier
# • SMSNotifier
# • PushNotifier
# Each of these classes must:
# • Provide its own logic for sending the message.
# • Store sensitive configuration details (such as API keys or server settings) in such a
# way that they cannot be modified directly from outside the class.
# Write client code that:
# • Accepts a list of notifier objects.
# • Calls send() on each object without checking what type of notifier it is.
# Finally, explain within your answer:
# • Why the base Notifier class should not contain any actual sending logic.
# • Why forcing child classes to implement send() is safer than trusting developers to
# remember it.
# • Why writing if/else conditions based on notification type would become a problem
# as the system grows.

from abc import ABC, abstractmethod
# Abstract Base Class
class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass
class EmailNotifier(Notifier):
    def __init__(self):
        self.__api_key = "EMAIL123"
    def send(self, message):
        print("Email Sent:", message)
class SMSNotifier(Notifier):
    def __init__(self):
        self.__api_key = "SMS123"
    def send(self, message):
        print("SMS Sent:", message)
class PushNotifier(Notifier):
    def __init__(self):
        self.__server = "Push Server"
    def send(self, message):
        print("Push Notification:", message)
# Client Code
notifiers = [
    EmailNotifier(),
    SMSNotifier(),
    PushNotifier()
]
for n in notifiers:
    n.send("Welcome User")
'''
Email Sent: Welcome User
SMS Sent: Welcome User
Push Notification: Welcome User'''

# 2. You are developing a payment processing module for an e-commerce website.
# The system supports multiple payment methods, and each payment method follows a
# different processing flow.
# Create a class named PaymentProcessor that represents the general concept of processing
# a payment.
# This class must:
# • Define a method called process_payment(amount) which represents the act of
# charging a user.
# • Not assume how the payment is processed, because card payments, UPI payments,
# and wallet payments all work differently.
# • Contain a helper method used internally for validation, which should not be accessed
# directly from outside the class.
# Create specialized classes for:
# • Credit card payments
# • UPI payments
# • Wallet payments
# Each specialized class must:
# • Provide its own version of process_payment().
# • Reuse shared validation behavior without duplicating code.
# Write client code that:
# • Takes a payment object and processes payment without knowing which payment
# method is being used.
# Explain:
# • Why keeping all payment logic in a single function leads to fragile code.
# • Why allowing subclasses to redefine behavior makes the system easier to extend.
# • Why internal validation methods should not be publicly accessible.

from abc import ABC, abstractmethod
class PaymentProcessor(ABC):
    # Private validation
    def __validate(self, amount):
        return amount > 0
    # Shared helper
    def validate_amount(self, amount):
        return self.__validate(amount)
    @abstractmethod
    def process_payment(self, amount):
        pass
class CreditCardPayment(PaymentProcessor):
    def process_payment(self, amount):
        if self.validate_amount(amount):
            print("Credit Card Payment:", amount)
class UPIPayment(PaymentProcessor):
    def process_payment(self, amount):
        if self.validate_amount(amount):
            print("UPI Payment:", amount)
class WalletPayment(PaymentProcessor):
    def process_payment(self, amount):
        if self.validate_amount(amount):
            print("Wallet Payment:", amount)
# Client Code
def make_payment(payment_obj, amount):
    payment_obj.process_payment(amount)
c = CreditCardPayment()
u = UPIPayment()
w = WalletPayment()
make_payment(c, 1000)
make_payment(u, 500)
make_payment(w, 300)
'''
Credit Card Payment: 1000
UPI Payment: 500
Wallet Payment: 300'''

# 3. You are building an employee payroll system.
# Create a class Employee that stores:
# • An employee’s name (should be freely accessible).
# • The department they work in (should be accessible only to subclasses).
# • The employee’s salary (should never be directly accessed or modified from outside
# the class).
# Ensure that:
# • The salary value cannot be accidentally overridden or accessed using its original
# name.
# • Any attempt to access salary directly from outside clearly demonstrates how Python
# internally alters such names.
# Create a subclass Manager that:
# • Introduces its own salary-related logic.
# • Demonstrates what happens when a subclass defines an attribute with the same name
# as one in the parent class.
# Explain:
# • Why Python intentionally makes private variables harder (not impossible) to access.
# • How this protects large systems from accidental misuse.
# • Why naming rules matter in inheritance hierarchies.'''

class Employee:
    def __init__(self, name, department, salary):
        self.name = name          # Public
        self._department = department   # Protected
        self.__salary = salary    # Private
class Manager(Employee):
    def __init__(self, name, department, salary):
        super().__init__(name, department, salary)
        # Different variable
        self.__salary = salary + 5000
e = Employee("Ravi", "IT", 50000)
print(e.name)
# Accessing protected
print(e._department)
# Direct access fails
# print(e.__salary)
# Python name mangling
print(e._Employee__salary)
'''
Ravi
IT
50000'''

# 4. You are tasked with designing a logging system for an enterprise application.
# The system must support writing logs to:
# • Files
# • Databases
# • External monitoring systems
# Instead of creating a deep inheritance hierarchy, design the system such that:
# • A Logger object does not directly know how logs are written.
# • The responsibility of writing logs is delegated to another object.
# Create separate writer classes, each responsible for a specific destination.
# Your design must allow:
# • Switching the logging destination at runtime.
# • Adding new log destinations without modifying existing code.
# Explain:
# • Why inheriting one logger from another would tightly couple the system.
# • Why delegating responsibilities produces a more flexible design.
# • Why this approach is easier to test and maintain.'''

class FileWriter:
    def write(self, message):
        print("Writing to File:", message)
class DatabaseWriter:
    def write(self, message):
        print("Writing to Database:", message)
class CloudWriter:
    def write(self, message):
        print("Writing to Cloud:", message)
class Logger:
    def __init__(self, writer):
        self.writer = writer
    def log(self, message):
        self.writer.write(message)
f = FileWriter()
d = DatabaseWriter()
logger = Logger(f)
logger.log("System Started")
# Change at runtime
logger.writer = d
logger.log("Database Connected")
'''
Writing to File: System Started
Writing to Database: Database Connected'''

# 5. You are creating a system that calculates the area of different geometric shapes.
# Design a base class that represents the concept of a shape.
# This class must:
# • Define a method named area().
# • Not provide any formula, because the formula depends entirely on the shape type.
# • Prevent the creation of objects that do not define how area is calculated.
# Create concrete shape classes such as rectangle, circle, and triangle.
# Write code that:
# • Stores different shapes in a single collection.
# • Calculates area without checking which shape it is.
# Explain:
# • Why forcing every shape to implement area() avoids runtime errors.
# • Why using condition-based logic is harder to scale.
# • Why this design makes future shapes easy to add.'''

from abc import ABC, abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b
    def area(self):
        return self.l * self.b
class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return math.pi * self.r * self.r
class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b
        self.h = h
    def area(self):
        return 0.5 * self.b * self.h
shapes = [
    Rectangle(10, 5),
    Circle(7),
    Triangle(4, 8)
]
for s in shapes:
    print(s.area())

'''
50
153.93804002589985
16.0'''

# 6. You are designing an order pricing system.
# An order’s final price depends on:
# • Base price
# • Discounts
# • Taxes
# Design separate classes that:
# • Each handle exactly one responsibility.
# • Can be combined together to compute the final price.
# Create a final order class that:
# • Inherits behavior from multiple pricing-related classes.
# • Clearly demonstrates how Python decides which method to execute when multiple
# classes define the same method.
# Explain:
# • How Python determines execution order.
# • Why careless multiple inheritance can introduce bugs.
# • Why this pattern should be used sparingly.'''

class Discount:
    def calculate(self, amount):
        return amount - 100
class Tax:
    def calculate(self, amount):
        return amount + 50
class FinalOrder(Discount, Tax):
    pass
o = FinalOrder()
print(o.calculate(1000))
print(FinalOrder.mro())
'''
900
[FinalOrder, Discount, Tax, object]
'''

# 7. You are building a plugin system for a software platform.
# A plugin is considered valid if it:
# • Provides a method named run().
# Do not enforce inheritance from a base class.
# Write code that:
# • Accepts any object as a plugin.
# • Executes run() without checking the object’s type or class hierarchy.
# Explain:
# • Why this approach makes the system more flexible.
# • Why checking behavior is better than checking type.
# • Why this pattern fits Python better than rigid class hierarchies.'''

class VideoPlugin:
    def run(self):
        print("Video Plugin Running")
class AudioPlugin:
    def run(self):
        print("Audio Plugin Running")
class AIPlugin:
    def run(self):
        print("AI Plugin Running")
def start_plugin(plugin):
    plugin.run()
start_plugin(VideoPlugin())
start_plugin(AudioPlugin())
start_plugin(AIPlugin())
'''
Video Plugin Running
Audio Plugin Running
AI Plugin Running
'''

# 8. Design a BankAccount class.
# The balance:
# • Must not be directly modified.
# • Must always be validated before updating.
# Expose balance access in a way that:
# • Looks like normal attribute access.
# • Internally executes validation logic.
# Explain:
# • Why direct attribute access can corrupt system state.
# • Why controlled access is essential in financial systems.
# • Why this approach is more Pythonic than traditional getter/setter methods.'''

class BankAccount:
    def __init__(self):
        self.__balance = 0
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid Amount")
b = BankAccount()
b.balance = 5000
print(b.balance)
b.balance = -100
'''
5000
Invalid Amount
'''

# 9. You are designing a vehicle system.
# Initially, all vehicles are assumed to have engines.
# Later, electric vehicles are introduced.
# Design a system where:
# • Subclasses can replace base classes without breaking functionality.
# • No subclass is forced to implement meaningless behavior.
# Explain:
# • What goes wrong when assumptions are baked into base classes.
# • How redesigning abstractions fixes the issue.
# • Why poor base class design causes long-term damage.'''

from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def move(self):
        pass
class Car(Vehicle):
    def move(self):
        print("Car Moving")
class Bike(Vehicle):
    def move(self):
        print("Bike Moving")
class ElectricScooter(Vehicle):
    def move(self):
        print("Electric Scooter Moving")
vehicles = [
    Car(),
    Bike(),
    ElectricScooter()
]
for v in vehicles:
    v.move()
'''
Car Moving
Bike Moving
Electric Scooter Moving
'''

# 10. Design an authentication system for a SaaS application.
# The system must:
# • Support multiple authentication mechanisms.
# • Protect sensitive credentials.
# • Allow future authentication methods without modifying existing logic.
# Your design should naturally demonstrate:
# • Separation of responsibility
# • Controlled data access
# • Flexible behavior extension
# • Safe reuse of logic
# Explain:
# • Why a single procedural authentication function is dangerous.
# • Why this design is scalable and secure.
# • Why real-world systems rely on these principles. '''

from abc import ABC, abstractmethod
class Authentication(ABC):
    def __init__(self, username, password):
        self.username = username
        self.__password = password
    @abstractmethod
    def login(self):
        pass
class PasswordAuth(Authentication):
    def login(self):
        print("Login using Password")
class OTPAuth(Authentication):
    def login(self):
        print("Login using OTP")
class GoogleAuth(Authentication):
    def login(self):
        print("Login using Google")
def authenticate(user):
    user.login()
users = [
    PasswordAuth("Ravi", "123"),
    OTPAuth("Kiran", "456"),
    GoogleAuth("Anu", "789")
]
for u in users:
    authenticate(u)
'''
Login using Password
Login using OTP
Login using Google'''