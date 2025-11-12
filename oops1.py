# ====================================================================
# 🌟 OBJECT-ORIENTED PROGRAMMING IN PYTHON (with C++ & Java parallels)
# ====================================================================

# --------------------------------------------------------------------
# 1. CLASSES AND OBJECTS: Basic Structure and Attributes
# --------------------------------------------------------------------
# In C++: class Demo {};    Demo d1;
# In Java: class Demo {}    Demo d1 = new Demo();

class Demo:
    pass  # Minimal class for demonstration

d1 = Demo()

class Employee:
    '''This is the documentation string (Docstring)'''

    # Constructor: special method called when an object is created
    # In C++: Employee(string nm, int ag) { name = nm; age = ag; }
    # In Java: Employee(String nm, int ag) { this.name = nm; this.age = ag; }
    def __init__(self, nm, ag):
        self.name = nm   # Instance attribute
        self.age = ag    # Instance attribute

    def display(self):
        # Instance method accessing instance attributes
        print(f"Name is: {self.name} and age is {self.age}")


e1 = Employee('Arpit', 21)
e2 = Employee('Omkar', 26)

# Built-in attributes and functions
print("\n--- 1. Employee Class Basics ---")
print(f"__doc__: {Employee.__doc__}")           # Class documentation string
print(f"__dict__: {e1.__dict__}")               # Instance attribute dictionary
print(f"__module__: {Employee.__module__}")     # Module name where class is defined
print(f"isinstance(e1, Employee): {isinstance(e1, Employee)}") # True
print(f"isinstance(e1, Demo): {isinstance(e1, Demo)}")         # False

# --------------------------------------------------------------------
# 2. CLASS METHODS, INSTANCE METHODS & STATIC METHODS
# --------------------------------------------------------------------

class Productt:
    tax_rate = 0.18  # Class attribute

    def __init__(self, nm, pr):
        self.name = nm
        self.price = pr  # Instance attribute

    # Class Method → works with class-level data
    @classmethod
    def cal_final_price_class(cls, price):
        return price + (cls.tax_rate * price)

    # Instance Method → works with object-level data
    def cal_final_price_instance(self):
        return self.price + (Productt.tax_rate * self.price)

    # Static Method → doesn’t access class or instance data directly
    @staticmethod
    def greet():
        print("Welcome to Product Management System!")


print("\n--- 2. Methods Example ---")
Productt.greet()  # Static method
print(f"Class method final price: {Productt.cal_final_price_class(60000)}")
product1 = Productt('Laptop', 60000)
print(f"Instance method final price: {product1.cal_final_price_instance()}")

# --------------------------------------------------------------------
# 3. ENCAPSULATION: Data Hiding and Integrity
# --------------------------------------------------------------------
# In C++/Java → use private/protected/public keywords

class Producttt:
    def __init__(self, nm, pr):
        self.name = nm
        self.__price = pr  # "__" makes it name-mangled (pseudo-private)

    def get_price(self):  # Getter
        return self.__price

    def set_price(self, prr):  # Setter
        if prr > 0:
            self.__price = prr
        else:
            print("Error: Price must be positive.")

product1 = Producttt("Monitor", 25000)
print("\n--- 3. Encapsulation Example ---")
print(f"Price via Getter: {product1.get_price()}")

try:
    print(product1.__price)  # This fails due to name mangling
except AttributeError as e:
    print(f"Direct access failed: {e} (Use getter/setter instead)")

# --------------------------------------------------------------------
# 4. INHERITANCE: Code Reusability
# --------------------------------------------------------------------
# In C++: class Electronics : public Productt {}
# In Java: class Electronics extends Productt {}

class Electronics(Productt):
    def __init__(self, nm, pr, warranty):
        super().__init__(nm, pr)
        self.warranty = warranty

    def get_details(self):
        print(f"Electronics: {self.name}, Price: {self.price}, Warranty: {self.warranty} months")

tv = Electronics("Smart TV", 120000, 6)
print("\n--- 4. Inheritance Example ---")
tv.get_details()

# --------------------------------------------------------------------
# 5. POLYMORPHISM: Method Overriding
# --------------------------------------------------------------------
# In C++/Java → same method name in derived class overrides the base method

class PerishableProducts(Productt):
    def __init__(self, name, price, expiry_date):
        super().__init__(name, price)
        self.expiry_date = expiry_date

    def display(self):
        # Suppose Productt had a display() → we'd call super().display()
        print(f"Product: {self.name}, Price: {self.price}, Expiry: {self.expiry_date}")

milk = PerishableProducts("Milk", 50, "2025-12-30")
print("\n--- 5. Polymorphism (Overriding) Example ---")
milk.display()

# --------------------------------------------------------------------
# 6. OPERATOR OVERLOADING
# --------------------------------------------------------------------
# In C++ → achieved via operator overloading functions
# In Java → not supported directly

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        # v1 + v2 → calls v1.__add__(v2)
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        # v1 == v2 → calls v1.__eq__(v2)
        return self.x == other.x and self.y == other.y

    def __str__(self):
        # print(v1) → calls v1.__str__()
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2
print("\n--- 6. Operator Overloading Example ---")
print(f"v1 + v2 = {v3}")
print(f"v1 == v2 is {v1 == v2}")

# --------------------------------------------------------------------
# 7. ABSTRACTION: Abstract Base Classes
# --------------------------------------------------------------------
# In C++: use pure virtual functions
# In Java: use abstract classes/methods

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def fuel_type(self):
        pass  # must be implemented by subclasses

    def start_engine(self):
        print('Engine started.')

class Sedan(Vehicle):
    def fuel_type(self):
        print('Fuel type: Gasoline.')

class ElectricCar(Vehicle):
    def fuel_type(self):
        print('Fuel type: Electric.')

print("\n--- 7. Abstraction Example ---")
sedan = Sedan()
sedan.start_engine()
sedan.fuel_type()

# --------------------------------------------------------------------
# 8. PROPERTY DECORATOR: Clean Encapsulation
# --------------------------------------------------------------------

class EmployeeData:
    def __init__(self, salary):
        self.__salary = salary

    @property
    def salary(self):  # Getter
        return self.__salary

    @salary.setter
    def salary(self, new_salary):  # Setter
        if new_salary > 0:
            self.__salary = new_salary
        else:
            raise ValueError("Salary must be positive.")

emp = EmployeeData(50000)
print("\n--- 8. Property Decorator Example ---")
print(f"Current Salary: {emp.salary}")
emp.salary = 60000
print(f"New Salary: {emp.salary}")

# --------------------------------------------------------------------
# 9. CONSTRUCTOR OVERLOADING (Python-style)
# --------------------------------------------------------------------
# In C++/Java, you can have multiple constructors with different parameters.
# In Python, we simulate it using *args or default arguments.

class Student:
    def __init__(self, name=None, age=None):
        if name and age:
            self.name = name
            self.age = age
        elif name:
            self.name = name
            self.age = "Not specified"
        else:
            self.name = "Unknown"
            self.age = "Unknown"

    def show(self):
        print(f"Student Name: {self.name}, Age: {self.age}")

print("\n--- 9. Constructor Overloading Example ---")
s1 = Student("Rahul", 22)
s2 = Student("Priya")
s3 = Student()
s1.show()
s2.show()
s3.show()

# --------------------------------------------------------------------
# ✅ Summary of OOP Concepts Demonstrated:
# --------------------------------------------------------------------
# 1. Classes and Objects
# 2. Class, Instance, and Static Methods
# 3. Encapsulation
# 4. Inheritance
# 5. Polymorphism (Overriding + Operator Overloading)
# 6. Abstraction (Abstract Classes)
# 7. Property Decorators (Encapsulation Enhancement)
# 8. Constructor Overloading (Pythonic style)
