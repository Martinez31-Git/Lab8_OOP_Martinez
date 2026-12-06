# Step 1: Creating a Class and Object in Python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"


# Create and display a Car object
my_car = Car("Toyota", "Corolla", 2022)
print(my_car.display_info())


# Try It: Laptop
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand}, Processor: {self.processor}, RAM: {self.ram}"


# Create and display a Laptop object
my_laptop = Laptop("Dell", "Intel Core i5", "16GB")
print(my_laptop.get_specs())


# 2. Implementing Encapsulation in Python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        return f"New balance: {self.__balance}"

    def get_balance(self):
        return f"Balance: {self.__balance}"


account = BankAccount("Alice", 5000)
print(account.deposit(1500))
print(account.get_balance())


# Try It: StudentRecord
class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades


student = StudentRecord()
student.add_grade(90)
student.add_grade(85)
student.add_grade(95)
print(student.get_grades())


# 3. Applying Inheritance in Python
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I'm {self.name}."


class Student(Person):
    def introduce(self):
        return f"Hi, I'm {self.name}, and I'm a student."


person = Person("Ychon")
student_person = Student("Ychon")
print(person.introduce())
print(student_person.introduce())


# Try It: Device and Smartphone
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is powering on."


class Smartphone(Device):
    def power_on(self):
        return f"The smartphone {self.device_name} is booting."


base_device = Device("Generic Device")
smartphone = Smartphone("Samsung Galaxy")
print(base_device.power_on())
print(smartphone.power_on())


# 4. Utilizing Polymorphism in Python
class Shape:
    def area(self):
        return "Calculating area..."


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


circle = Circle(5)
rectangle = Rectangle(4, 6)
print(f"Circle area: {circle.area()}")
print(f"Rectangle area: {rectangle.area()}")


# Try It: Polymorphism with devices
class PolyDevice:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is powering on."


class PolySmartphone(PolyDevice):
    def power_on(self):
        return f"The smartphone {self.device_name} is booting."


class LaptopDevice(PolyDevice):
    def power_on(self):
        return f"The laptop {self.device_name} is starting Windows."


def start_device(device):
    print(device.power_on())


smartphone = PolySmartphone("Samsung Galaxy")
laptop = LaptopDevice("Dell Inspiron")
start_device(smartphone)
start_device(laptop)


# 5. Using Object-Oriented Libraries
import datetime

current_time = datetime.datetime.now()
print("Current Date and Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))


# Try It: random and os modules
import random
import os

random_number = random.random()
print("Random floating-point number:", random_number)
print("Operating system:", os.name)


# 6. Working with Class and Static Methods
class MathOperations:
    @staticmethod
    def square(number):
        return number * number


user_input = int(input("Enter a number to square: "))
result = MathOperations.square(user_input)
print("Square of", user_input, ":", result)


# Try It: TemperatureConverter
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32


celsius = float(input("Enter a temperature in Celsius: "))
fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)
print(f"{celsius} degrees Celsius = {fahrenheit} degrees Fahrenheit")


# 7. Operator Overloading in Python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return BankAccount(self.balance + other.balance)


account1 = BankAccount(5000)
account2 = BankAccount(3000)
total_balance = account1 + account2
print(f"Total Balance: P{total_balance.balance}")


# Try It: Vector
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


vector1 = Vector(3, 4)
vector2 = Vector(1, 2)
print("Vector addition:", vector1 + vector2)
print("Vector subtraction:", vector1 - vector2)


# 8. Abstract Classes and Methods in Python
from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class WashingMachine(Appliance):
    def turn_on(self):
        return "Washing machine is now running."


wm = WashingMachine()
print(wm.turn_on())


# Try It: Refrigerator
class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."


refrigerator = Refrigerator()
print(refrigerator.turn_on())


# 9. Implementing Method Resolution Order (MRO)
class MRO_A:
    def show(self):
        return "Class A"


class MRO_B(MRO_A):
    def show(self):
        return "Class B"


class MRO_C(MRO_A):
    def show(self):
        return "Class C"


class MRO_D(MRO_B, MRO_C):
    pass


mro_object = MRO_D()
print(mro_object.show())


# Try It: Four-class MRO hierarchy
class First:
    def show(self):
        return "Message from First"


class Second(First):
    def show(self):
        return "Message from Second"


class Third(First):
    def show(self):
        return "Message from Third"


class Combined(Second, Third):
    pass


combined = Combined()
print(combined.show())
print(Combined.mro())
