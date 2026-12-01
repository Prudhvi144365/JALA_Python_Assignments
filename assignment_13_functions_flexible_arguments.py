# =========================================================
# Assignment-13: Functions & Flexible Arguments in Python
# =========================================================


# =========================================================
# 1. Function with Parameters
# =========================================================

print("1. Function with Parameters")


def add_numbers(a, b):

    return a + b


result = add_numbers(10, 20)

print("Sum:", result)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 2. Default Parameters
# =========================================================

print("2. Default Parameters")


def greet(name, message="Hello"):

    print(f"{message} {name}")


greet("John")

greet("Emma", "Good Morning")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 3. Keyword Arguments Usage
# =========================================================

print("3. Keyword Arguments Usage")


def student_details(name, age, city):

    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")


student_details(name="Alice", age=21, city="New York")

print("\n" + "-" * 30 + "\n")

student_details(city="London", name="David", age=25)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 4. Using *args
# =========================================================

print("4. Using *args")


def calculate_sum(*numbers):

    return sum(numbers)


print("Sum:", calculate_sum(10, 20, 30, 40, 50))

print("\n" + "=" * 50 + "\n")


# =========================================================
# 5. Using **kwargs
# =========================================================

print("5. Using **kwargs")


def display_information(**details):

    for key, value in details.items():

        print(f"{key}: {value}")


display_information(
    name="Sophia",
    age=22,
    course="Python"
)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 6. Flexible Function
# =========================================================

print("6. Flexible Function")


def process_input(value):

    if isinstance(value, int) or isinstance(value, float):

        print("Square:", value ** 2)

    elif isinstance(value, str):

        print("Uppercase:", value.upper())

    else:

        print("Unsupported Data Type")


process_input(5)

process_input("python")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 7. Advanced Function
# =========================================================

print("7. Advanced Function")


def calculate_total_price(
        base_price=0,
        *additional_items,
        discount=0,
        **extra_charges
):

    total = base_price

    # Adding additional items
    total += sum(additional_items)

    # Adding extra charges
    total += sum(extra_charges.values())

    # Applying discount
    total -= discount

    return total


final_price = calculate_total_price(
    1000,
    200,
    300,
    discount=150,
    tax=50,
    delivery=100
)

print("Final Price:", final_price)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 8. Lambda Functions
# =========================================================

print("8. Lambda Functions")

# Lambda function for addition
add = lambda a, b: a + b

# Lambda function for square
square = lambda x: x * x

print("Addition:", add(10, 20))

print("Square:", square(5))

print("\n" + "=" * 50 + "\n")


# =========================================================
# 9. Map Function
# =========================================================

print("9. Map Function")

numbers = [1, 2, 3, 4, 5]

squared_numbers = list(map(lambda x: x * x, numbers))

print("Squared List:", squared_numbers)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 10. Filter Function
# =========================================================

print("10. Filter Function")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Even Numbers:", even_numbers)

print("\n" + "=" * 50 + "\n")