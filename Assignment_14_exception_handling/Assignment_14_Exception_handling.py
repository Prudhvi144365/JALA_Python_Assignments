# =========================================================
# Assignment-14: Exception Handling in Python
# =========================================================

import logging


# =========================================================
# Logging Configuration
# =========================================================

logging.basicConfig(
    filename="error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================================================
# 1. Generate an Exception
# =========================================================

print("1. Generate an Exception")

print("The following code will generate a runtime error.")

# Uncomment to test runtime error
# result = 10 / 0

print("\n" + "=" * 50 + "\n")


# =========================================================
# 2. Handle the Exception
# =========================================================

print("2. Handle the Exception")

try:

    result = 10 / 0

except ZeroDivisionError:

    print("Error: Division by zero is not allowed.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 3. Multiple Except Blocks
# =========================================================

print("3. Multiple Except Blocks")

try:

    number = int(input("Enter a number: "))

    result = 100 / number

    print("Result:", result)

except ZeroDivisionError:

    print("Error: Cannot divide by zero.")

except ValueError:

    print("Error: Invalid input. Please enter a number.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 4. Raise an Exception Manually
# =========================================================

print("4. Raise an Exception Manually")


def check_age(age):

    if age < 18:

        raise Exception("Age must be 18 or older.")

    print("Access Granted")


try:

    check_age(15)

except Exception as error:

    print("Exception:", error)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 5. Function That Raises Exception
# =========================================================

print("5. Function That Raises Exception")


def always_raise_exception():

    raise Exception("This exception is always raised.")


# Without handling
print("Without Handling:")

# Uncomment to test unhandled exception
# always_raise_exception()

print("\nWith Handling:")

try:

    always_raise_exception()

except Exception as error:

    print("Handled Exception:", error)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 6. Create Your Own Exception
# =========================================================

print("6. Create Your Own Exception")


class InsufficientBalanceError(Exception):
    pass


class BankAccount:

    def __init__(self, balance):

        self.balance = balance

    def withdraw(self, amount):

        if amount > self.balance:

            raise InsufficientBalanceError(
                "Insufficient balance in account."
            )

        self.balance -= amount

        print("Withdrawal Successful")


account = BankAccount(1000)

try:

    account.withdraw(1500)

except InsufficientBalanceError as error:

    print("Custom Exception:", error)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 7. Using finally
# =========================================================

print("7. Using finally")

file = None

try:

    file = open("sample.txt", "r")

    print(file.read())

except Exception as error:

    print("Error:", error)

finally:

    if file:
        file.close()

    print("File closed successfully.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 8. File Not Found
# =========================================================

print("8. File Not Found")

try:

    file = open("missing_file.txt", "r")

except FileNotFoundError:

    print("Error: File does not exist.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 9. Type Error
# =========================================================

print("9. Type Error")

try:

    result = "Python" + 10

except TypeError as error:

    print("Type Error:", error)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 10. Attribute Error
# =========================================================

print("10. Attribute Error")


class Student:

    def __init__(self):

        self.name = "John"


student = Student()

try:

    print(student.age)

except AttributeError as error:

    print("Attribute Error:", error)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 11. Index Error
# =========================================================

print("11. Index Error")

numbers = [10, 20, 30]

try:

    print(numbers[5])

except IndexError as error:

    print("Index Error:", error)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 12. Use else Block
# =========================================================

print("12. Use else Block")

try:

    number = int(input("Enter a number: "))

    result = 100 / number

except ZeroDivisionError:

    print("Division by zero is not allowed.")

except ValueError:

    print("Invalid input.")

else:

    print("Result:", result)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 13. Logging Errors
# =========================================================

print("13. Logging Errors")

try:

    result = 10 / 0

except ZeroDivisionError as error:

    logging.error("Division by zero occurred.")

    print("Error logged successfully.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 14. Input Validation System
# =========================================================

print("14. Input Validation System")

while True:

    try:

        value = int(input("Enter a valid integer: "))

        print("Valid Input:", value)

        break

    except ValueError:

        print("Invalid input. Please enter an integer.")

print("\n" + "=" * 50 + "\n")