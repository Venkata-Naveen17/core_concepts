class A:
    def __init__(self,name):
        self.name=name
        self.__sal=100000#private
    def get_sal(self,pin):#getter method
        if pin==12345:
            return self.__sal
        return None
    def set_sal(self,pin,ns):#setter method
        if pin==12345:
            self.__sal=ns
    @property
    def m1(self):#name masking
        return self.__sal
    @m1.setter
    def m2(self,ns):
        self.__sal=ns
obj=A('A')
# obj._m1()
# print(obj._A__sal)
print(obj.get_sal(12345))
obj.set_sal(12345, 120000)
print(obj.get_sal(12345))
print(obj.m1)
obj.m2=150000
print(obj.m2)


# .Design an Employee class where:
# • salary is hidden # private
# • outsiders cannot read salary directly # private
# • use getter method that logs each access attempt #getter
# • provide a method to update salary but only if the  #setter
# new salary is higher (prevent
# accidental downgrade)

class Employee:
    def __init__(self,name):
        self.name=name
        self.__sal=100000
    def get_sal(self):#logging
        print(f"{self.name} is trying to access salary details")
        return self.__sal
    def set_sal(self,ns):
        if ns>self.__sal:
            self.__sal=ns
e1=Employee('E1')
e2=Employee('E2')
print(e2.get_sal())
e1.set_sal(150000)
print(e1.get_sal())

# 11. Using abc module:
# • Create an abstract class Shape with area(), perimeter()
# • Implement Circle, Rectangle, Triangle
# Demonstrate:
# • why base class should NOT contain calculation logic
# • what happens if a subclass fails to implement one of the methods

from abc import ABC, abstractmethod
import math

# Abstract Base Class
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass
# Circle Class
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius
# Rectangle Class
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2 * (self.length + self.breadth)
# Triangle Class
class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def perimeter(self):
        return self.a + self.b + self.c
    def area(self):
        s = self.perimeter() / 2
        return (s * (s-self.a) * (s-self.b) * (s-self.c)) ** 0.5
c = Circle(5)
print(c.area())
r = Rectangle(4, 6)
print(r.perimeter())

# 12. Design an abstract class PaymentGateway with:
# • authenticate()
# • pay(amount)
# • refund(amount)
# Implement subclasses:
# • UPIPayment
# • CardPayment
# • NetBankingPayment
# Show how abstraction helps your main program call payment methods without caring about
# the payment type.

from abc import ABC, abstractmethod
class PaymentGateway(ABC):
    @abstractmethod
    def authenticate(self):
        pass
    @abstractmethod
    def pay(self, amount):
        pass
    @abstractmethod
    def refund(self, amount):
        pass
class UPIPayment(PaymentGateway):
    def authenticate(self):
        print("UPI Authentication Successful")
    def pay(self, amount):
        print("UPI Payment:", amount)
    def refund(self, amount):
        print("UPI Refund:", amount)
class CardPayment(PaymentGateway):
    def authenticate(self):
        print("Card Verified")
    def pay(self, amount):
        print("Card Payment:", amount)
    def refund(self, amount):
        print("Card Refund:", amount)
class NetBankingPayment(PaymentGateway):
    def authenticate(self):
        print("NetBanking Login Successful")
    def pay(self, amount):
        print("NetBanking Payment:", amount)
    def refund(self, amount):
        print("NetBanking Refund:", amount)
def process_payment(gateway, amount):
    gateway.authenticate()
    gateway.pay(amount)
u = UPIPayment()
c = CardPayment()
process_payment(u, 500)
process_payment(c, 1000)

# 13. Create:
# • Abstract class VehicleControl with methods accelerate(), brake(), steer()
# • Implement CarControl, BikeControl, TruckControl
# Demonstrate calling each through a single interface.

from abc import ABC, abstractmethod

class VehicleControl(ABC):

    @abstractmethod
    def accelerate(self):
        pass

    @abstractmethod
    def brake(self):
        pass

    @abstractmethod
    def steer(self):
        pass


class CarControl(VehicleControl):

    def accelerate(self):
        print("Car Accelerating")

    def brake(self):
        print("Car Braking")

    def steer(self):
        print("Car Steering")


class BikeControl(VehicleControl):

    def accelerate(self):
        print("Bike Accelerating")

    def brake(self):
        print("Bike Braking")

    def steer(self):
        print("Bike Turning")


class TruckControl(VehicleControl):

    def accelerate(self):
        print("Truck Accelerating")

    def brake(self):
        print("Truck Braking")

    def steer(self):
        print("Truck Steering")


vehicles = [CarControl(), BikeControl(), TruckControl()]

for v in vehicles:
    v.accelerate()
    v.brake()

# 14. Create an abstract class DatabaseDriver with:
# • connect()
# • execute(query)
# • close()
# Implement concrete drivers:
# • MySQLDriver
# • PostgresDriver
# • SQLiteDriver
# Show how abstraction helps switch databases without rewriting main code.

from abc import ABC, abstractmethod

class DatabaseDriver(ABC):

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def execute(self, query):
        pass

    @abstractmethod
    def close(self):
        pass


class MySQLDriver(DatabaseDriver):

    def connect(self):
        print("Connected to MySQL")

    def execute(self, query):
        print("MySQL Executing:", query)

    def close(self):
        print("MySQL Connection Closed")


class PostgresDriver(DatabaseDriver):

    def connect(self):
        print("Connected to PostgreSQL")

    def execute(self, query):
        print("PostgreSQL Executing:", query)

    def close(self):
        print("PostgreSQL Connection Closed")


class SQLiteDriver(DatabaseDriver):

    def connect(self):
        print("Connected to SQLite")

    def execute(self, query):
        print("SQLite Executing:", query)

    def close(self):
        print("SQLite Connection Closed")


def run_database(driver):
    driver.connect()
    driver.execute("SELECT * FROM users")
    driver.close()


run_database(MySQLDriver())
run_database(SQLiteDriver())

# 15. Design a class ReportGenerator (abstract) with:
# • load_data()
# • process()
# • export()
# Implement:
# • PDFReport
# • ExcelReport
# Demonstrate how abstraction enforces a multi-step structure.

from abc import ABC, abstractmethod

class ReportGenerator(ABC):

    @abstractmethod
    def load_data(self):
        pass

    @abstractmethod
    def process(self):
        pass

    @abstractmethod
    def export(self):
        pass


class PDFReport(ReportGenerator):

    def load_data(self):
        print("Loading PDF Data")

    def process(self):
        print("Processing PDF")

    def export(self):
        print("Exporting PDF")


class ExcelReport(ReportGenerator):

    def load_data(self):
        print("Loading Excel Data")

    def process(self):
        print("Processing Excel")

    def export(self):
        print("Exporting Excel")


reports = [PDFReport(), ExcelReport()]

for r in reports:
    r.load_data()
    r.process()
    r.export()

# 16. Create an abstract class RobotCommand with:
# • execute()
# • undo()
# Implement:
# • PickCommand
# • PlaceCommand
# • MoveCommand
# Demonstrate how abstraction cleanly represents commands without revealing details.

from abc import ABC, abstractmethod

class RobotCommand(ABC):

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class PickCommand(RobotCommand):

    def execute(self):
        print("Robot Picking Object")

    def undo(self):
        print("Undo Pick")


class PlaceCommand(RobotCommand):

    def execute(self):
        print("Robot Placing Object")

    def undo(self):
        print("Undo Place")


class MoveCommand(RobotCommand):

    def execute(self):
        print("Robot Moving")

    def undo(self):
        print("Undo Move")


commands = [PickCommand(), PlaceCommand(), MoveCommand()]

for c in commands:
    c.execute()

# 17. Create an abstract class MLModel with:
# • train(data)
# • predict(x)
# • evaluate(test_set)
# Implement models:
# • LinearRegressionModel- some different logic
# • DecisionTreeModel – some logic
# Show how a generic training loop works for any model without caring about details.

from abc import ABC, abstractmethod

class MLModel(ABC):

    @abstractmethod
    def train(self, data):
        pass

    @abstractmethod
    def predict(self, x):
        pass

    @abstractmethod
    def evaluate(self, test_set):
        pass


class LinearRegressionModel(MLModel):

    def train(self, data):
        print("Training Linear Regression")

    def predict(self, x):
        return x * 2

    def evaluate(self, test_set):
        print("Evaluating Linear Regression")


class DecisionTreeModel(MLModel):

    def train(self, data):
        print("Training Decision Tree")

    def predict(self, x):
        return x + 10

    def evaluate(self, test_set):
        print("Evaluating Decision Tree")


models = [
    LinearRegressionModel(),
    DecisionTreeModel()
]

for model in models:
    model.train("data")
    print(model.predict(5))
    model.evaluate("test")

# 18. Design a system without abstraction first:
# • Write separate functions for EmailSender, SMSSender, PushSender
# Show how the main program becomes a mess with constant if/else.
# Then:
# • Redesign using an abstract base class Notifier.

from abc import ABC, abstractmethod

class Notifier(ABC):

    @abstractmethod
    def send(self, msg):
        pass


class EmailSender(Notifier):

    def send(self, msg):
        print("Email:", msg)


class SMSSender(Notifier):

    def send(self, msg):
        print("SMS:", msg)


class PushSender(Notifier):

    def send(self, msg):
        print("Push:", msg)


def notify(service, msg):
    service.send(msg)


notify(EmailSender(), "Welcome")
notify(SMSSender(), "OTP")

# 19. Create an abstract MediaPlayer with:
# • load()
# • play()
# • stop()
# Implement:
# • MP3Player
# • WAVPlayer
# • AACPlayer
# Demonstrate calling each via a unified interface.

from abc import ABC, abstractmethod

class MediaPlayer(ABC):

    @abstractmethod
    def load(self):
        pass

    @abstractmethod
    def play(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class MP3Player(MediaPlayer):

    def load(self):
        print("MP3 Loaded")

    def play(self):
        print("Playing MP3")

    def stop(self):
        print("Stopping MP3")


class WAVPlayer(MediaPlayer):

    def load(self):
        print("WAV Loaded")

    def play(self):
        print("Playing WAV")

    def stop(self):
        print("Stopping WAV")


class AACPlayer(MediaPlayer):

    def load(self):
        print("AAC Loaded")

    def play(self):
        print("Playing AAC")

    def stop(self):
        print("Stopping AAC")


players = [MP3Player(), WAVPlayer(), AACPlayer()]

for p in players:
    p.load()
    p.play()

# 20. Design:
# • Abstract base class Sensor with functions read_value() and calibrate()
# • Subclasses: TemperatureSensor, PressureSensor, HumiditySensor
# Encapsulate:
# • internal raw sensor readings
# • calibration factor
# Hide all raw operations and allow only a public, clean get_reading() method.

from abc import ABC, abstractmethod

class Sensor(ABC):

    def __init__(self):
        self.__raw_value = 0
        self.__calibration_factor = 1

    @abstractmethod
    def read_value(self):
        pass

    @abstractmethod
    def calibrate(self):
        pass

    def get_reading(self):
        value = self.read_value()
        return value * self.__calibration_factor

    def _set_raw(self, value):
        self.__raw_value = value

    def _get_raw(self):
        return self.__raw_value

    def _set_calibration(self, factor):
        self.__calibration_factor = factor


class TemperatureSensor(Sensor):

    def read_value(self):
        self._set_raw(30)
        return self._get_raw()

    def calibrate(self):
        self._set_calibration(1.1)


class PressureSensor(Sensor):

    def read_value(self):
        self._set_raw(100)
        return self._get_raw()

    def calibrate(self):
        self._set_calibration(0.9)


class HumiditySensor(Sensor):

    def read_value(self):
        self._set_raw(70)
        return self._get_raw()

    def calibrate(self):
        self._set_calibration(1.05)


t = TemperatureSensor()
t.calibrate()

print("Temperature:", t.get_reading())