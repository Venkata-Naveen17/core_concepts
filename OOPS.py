#Q1. Create a class Animal with make_sound() and derived classes Dog, Cat, Cow
# that override it.
# Demonstrate polymorphism by iterating over a list of different animal objects and
# calling make_sound().
class Animal:
    def make_sound(self):
        print("Some generic sound")

class Dog(Animal):
    def make_sound(self):
        print("Dog barks")

class Cat(Animal):
    def make_sound(self):
        print("Cat meows")

class Cow(Animal):
    def make_sound(self):
        print("Cow moos")

animals = [Dog(), Cat(), Cow()]
for a in animals:
    a.make_sound()
'''Dog barks
Cat meows
Cow moos'''

#Q2. Write a function operate(device) that calls device.start().
#Pass in objects of Car, Computer, and WashingMachine — all of which define a start()
#method, but share no inheritance relationship.
#Show that Python’s polymorphism works through behavior, not type.
class Car:
    def start(self):
        print("Car starts")

class Computer:
    def start(self):
        print("Computer boots")

class WashingMachine:
    def start(self):
        print("Washing machine starts")

def operate(device):
    device.start()

operate(Car())
operate(Computer())
operate(WashingMachine())
'''Car starts
Computer boots
Washing machine starts'''

#Q3. Create a Vector class that supports:
#• + operator → add coordinates
#• == operator → compare equality
#Show how operator overloading gives natural polymorphism to user-defined classes.
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def display(self):
        print(self.x, self.y)

v1 = Vector(2, 3)
v2 = Vector(4, 5)

v3 = v1 + v2
v3.display()

print(v1 == v2)
'''6 8
False'''

#Q4. Create a base class Transport with move() and derived classes Bus and Bike that
#override it but also call the parent implementation using super().
#Show the combination of reuse + custom behavior.
class Transport:
    def move(self):
        print("Transport is moving")

class Bus(Transport):
    def move(self):
        super().move()
        print("Bus moves on road")

class Bike(Transport):
    def move(self):
        super().move()
        print("Bike moves fast")

Bus().move()
Bike().move()
'''Transport is moving
Bus moves on road
Transport is moving
Bike moves fast'''

#Q5. Using the abc module, create an abstract class Notification with send().
#Implement subclasses EmailNotification, SMSNotification, PushNotification — each
#with its own send() logic.
#Demonstrate polymorphism by looping over all and calling send().
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self):
        pass

class EmailNotification(Notification):
    def send(self):
        print("Email sent")

class SMSNotification(Notification):
    def send(self):
        print("SMS sent")

class PushNotification(Notification):
    def send(self):
        print("Push notification sent")

notifications = [EmailNotification(), SMSNotification(), PushNotification()]

for n in notifications:
    n.send()
'''Email sent
SMS sent
Push notification sent'''

#Q6. Design:
#• Base class Payment with process(amount)
#• Subclass CreditCardPayment adds process(amount, card_type)
#Demonstrate what happens when overriding with different signatures
# and how Python handles it.
class Payment:
    def process(self, amount):
        print("Processing:", amount)

class CreditCardPayment(Payment):
    def process(self, amount, card_type):
        print("Processing:", amount, "with", card_type)

p = Payment()
p.process(100)

c = CreditCardPayment()
c.process(100, "Visa")
'''Processing: 100
Processing: 100 with Visa'''

#Q7. Create: • Class Sorter with change(strategy) method. Separate strategy classes: BS, MS, QS,
#each implementing a different logic method.
#Demonstrate how polymorphism can be achieved without inheritance by using
#interchangeable strategy objects.
class BS:
    def sort(self):
        print("Bubble Sort")

class MS:
    def sort(self):
        print("Merge Sort")

class QS:
    def sort(self):
        print("Quick Sort")

class Sorter:
    def change(self, strategy):
        self.strategy = strategy

    def execute(self):
        self.strategy.sort()
s = Sorter()
s.change(BS())
s.execute()
s.change(MS())
s.execute()
s.change(QS())
s.execute()
'''Bubble Sort
Merge Sort
Quick Sort'''

#Q8. Create:
#• Base Account → withdraw()
#• Subclass SavingsAccount → modifies withdraw()
#• Subclass PremiumSavingsAccount → overrides again but calls parent using super()
#Show how polymorphism works across multiple levels.
class Account:
    def withdraw(self):
        print("Withdraw from Account")

class SavingsAccount(Account):
    def withdraw(self):
        print("Withdraw from Savings")

class PremiumSavingsAccount(SavingsAccount):
    def withdraw(self):
        super().withdraw()
        print("Extra benefits applied")

p = PremiumSavingsAccount()
p.withdraw()
'''Withdraw from Savings
Extra benefits applied'''

#Q9. Create a function draw(shape) that works for objects of classes Circle,
# Square, and Rectangle,
#each implementing a draw() method.
#Add another unrelated class Car with draw() and pass it — what happens and why?
class Circle:
    def draw(self):
        print("Drawing Circle")

class Square:
    def draw(self):
        print("Drawing Square")

class Rectangle:
    def draw(self):
        print("Drawing Rectangle")

class Car:
    def draw(self):
        print("Drawing Car")

def draw(shape):
    shape.draw()

draw(Circle())
draw(Square())
draw(Rectangle())
draw(Car())
'''Drawing Circle
Drawing Square
Drawing Rectangle
Drawing Car'''

#Q10. Design a polymorphic system for payment handling (UPI, Card, Cash) — all have a
#pay() method.
#Now implement a version that checks types explicitly using isinstance() before calling
#pay().
#Compare both designs and explain why one breaks the spirit of polymorphism.
#Good Design
class UPI:
    def pay(self):
        print("Paid via UPI")

class Card:
    def pay(self):
        print("Paid via Card")

class Cash:
    def pay(self):
        print("Paid via Cash")
payments = [UPI(), Card(), Cash()]
for p in payments:
    p.pay()
#bad design
def pay_method(p):
    if isinstance(p, UPI):
        print("UPI payment")
    elif isinstance(p, Card):
        print("Card payment")
0    elif isinstance(p, Cash):
        print("Cash payment")
'''
#Polymorphism Version
Paid via UPI
Paid via Card
Paid via Cash

#isinstance() Version
If you run:
pay_method(UPI())
pay_method(Card())
pay_method(Cash())

Output:
UPI payment
Card payment
Cash payment'''