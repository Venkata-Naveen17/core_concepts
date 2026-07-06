
#1.Create a base class Animal with a method sound().
# Create a derived class Dog that overrides the sound() method.
# Demonstrate method overriding.
print("--1. Method Overriding (Animal → Dog)--")
class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

a = Dog()    #Dog Barks
a.sound()

#2. Create class A with method show().
# Create class B(A) that overrides show() and also calls the parent method using super().
print("--2.Using super() (A → B)--")
class A:
    def show(self):
        print("This is class A")

class B(A):
    def show(self):
        print("This is class B")
        super().show()

obj = B()        #this is class B
obj.show()       #this is class A

#3.Create multi-level inheritance with classes A B C, each having a method display() printing the class name.
# Create object of C and call display(), showing method resolution.
print("--3. Multi-Level Inheritance (A → B → C)--")
class A:
    def display(self):
        print("Class A")

class B(A):
    def display(self):
        print("Class B")

class C(B):
    def display(self):
        print("Class C")

obj = C()
obj.display()        #class C
obj.display()

#4.Implement hierarchical inheritance using a base class Vehicle and two child classes Car and Bike,
# each defining a method wheels().
print("--4. Hierarchical Inheritance--")
class Vehicle:
    pass

class Car(Vehicle):
    def wheels(self):
        print("Car has 4 wheels")

class Bike(Vehicle):
    def wheels(self):
        print("Bike has 2 wheels")

c = Car()
b = Bike()

c.wheels()      #Car has 4 wheels
b.wheels()      #Bike has 2 wheels

#5.Create class Employee with an instance method salary().
# Create class Manager (Employee) that overrides salary() and adds an incentive.
# Demonstrate both outputs.
print("--5. Employee → Manager (Override + Extra)--")
class Employee:
    def salary(self):
        salary = 10000
        print("Salary",salary)

class Manager(Employee):
    def salary(self):
        salary = 30000
        incentives = 20000
        s = salary + incentives
        print("Salary + Incentive = ",s)

e = Employee()
m = Manager()

e.salary()      #Salary = 30000
m.salary()      #Salary + Incentive = 50000

#6.Create class University with a class variable and a class method.
# Inherit it into class College and access the parent's class variable from the child class.
print("--6. Class Variable + Class Method--")
class University:
    name = "JNTU"

    @classmethod
    def show(cls):
        print("University:", cls.name)

class College(University):
    pass

print(College.name)   #JNTU
College.show()        #University: JNTU

#7.Create class Mathops with a static method add(a, b).
# Create class. AdvancedOps (Mathops) and use the static method without overriding it.
print("--7. Static Method Inheritance--")
class MathOps:
    @staticmethod
    def add(a, b):
        return a + b

class AdvancedOps(MathOps):
    pass

result = AdvancedOps.add(5, 3)
print(result)       #8

#8.Create two classes Father and Mother, both defining a method skills().
# Create class Child(Father, Mother) and check which skills() runs using MRO.
print("--8. Multiple Inheritance (MRO)--")
class Father:
    def skills(self):
        print("Father skills")

class Mother:
    def skills(self):
        print("Mother skills")

class Child(Father, Mother):
    pass

c = Child()
c.skills()    #Father skills
print("MRO:", Child.__mro__)
#9.Create an abstract class Shape with an abstract method area().
# Create class Rectangle(Shape) that implements the area() method.
print("--9. Abstract Class--")
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        length = 5
        width = 4
        print("Area =", length * width)

r = Rectangle()
r.area()      #Area = 20

#10.Create class Person with a constructor _init_ (name).
# Create class. Student(Person) with constructor _init_ (name, roll).
# Use super() to call the parent constructor.
print("--10.Constructor with super()--")
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

s = Student("Naveen", 101)

print(s.name)
print(s.roll)
#Naveen
#101