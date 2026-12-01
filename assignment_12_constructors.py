# =========================================================
# Assignment-12: Constructors in Python
# =========================================================


# =========================================================
# 1. Default and Parameterized Constructors
# =========================================================

print("1. Default and Parameterized Constructors")


class Student:

    def __init__(self, name="Unknown", age=0):

        self.name = name
        self.age = age

    def display(self):

        print(f"Name: {self.name}, Age: {self.age}")


# Default Constructor
student1 = Student()

# One-Argument Constructor
student2 = Student("John")

# Two-Argument Constructor
student3 = Student("Emma", 22)

student1.display()
student2.display()
student3.display()

print("\n" + "=" * 50 + "\n")


# =========================================================
# 2. Calling Parent Constructor
# =========================================================

print("2. Calling Parent Constructor")


class Parent:

    def __init__(self, parent_name):

        self.parent_name = parent_name

        print("Parent Constructor Called")


class Child(Parent):

    def __init__(self, parent_name, child_name):

        # Calling Parent Constructor
        super().__init__(parent_name)

        self.child_name = child_name

        print("Child Constructor Called")

    def display(self):

        print("Parent Name:", self.parent_name)
        print("Child Name:", self.child_name)


child_object = Child("Michael", "David")

child_object.display()

print("\n" + "=" * 50 + "\n")


# =========================================================
# 3. Simulating Access Levels
# =========================================================

print("3. Simulating Access Levels")


class AccessExample:

    def __init__(self):

        # Public Attribute
        self.public_value = "Public"

        # Protected Attribute
        self._protected_value = "Protected"

        # Private Attribute
        self.__private_value = "Private"

    def display_private(self):

        print("Private Value:", self.__private_value)


access_object = AccessExample()

print("Public:", access_object.public_value)

print("Protected:", access_object._protected_value)

# Accessing private variable using method
access_object.display_private()

print("\nAccessing Private Variable using name mangling:")
print(access_object._AccessExample__private_value)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 4. Constructor Attributes Concept
# =========================================================

print("4. Constructor Attributes Concept")


class Product:

    def __init__(self, product_name, price, quantity):

        self.product_name = product_name
        self.price = price
        self.quantity = quantity


product = Product("Laptop", 50000, 5)

print("Product Name:", product.product_name)
print("Price:", product.price)
print("Quantity:", product.quantity)

print("\nAll Attributes:")
print(product.__dict__)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 5. Using __str__() for Better Output
# =========================================================

print("5. Using __str__() for Better Output")


class Book:

    def __init__(self, title, author):

        self.title = title
        self.author = author

    def __str__(self):

        return f"Book Title: {self.title}, Author: {self.author}"


book = Book("Python Basics", "Robert")

print(book)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 6. Constructor with *args
# =========================================================

print("6. Constructor with *args")


class Numbers:

    def __init__(self, *args):

        self.values = args

    def display(self):

        print("Stored Values:", self.values)


numbers = Numbers(10, 20, 30, 40, 50)

numbers.display()

print("\n" + "=" * 50 + "\n")


# =========================================================
# 7. Real-World Example
# =========================================================

print("7. Real-World Example")


class Employee:

    def __init__(self, name, employee_id, salary):

        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display(self):

        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: {self.salary}")
        print("-" * 30)


employee1 = Employee("Alice", 101, 50000)
employee2 = Employee("Bob", 102, 60000)
employee3 = Employee("Sophia", 103, 70000)

employee1.display()
employee2.display()
employee3.display()

print("\n" + "=" * 50 + "\n")