# =========================================================
# Assignment-15: Dictionaries in Python
# =========================================================


# =========================================================
# 1. Create a Dictionary
# =========================================================

print("1. Create a Dictionary")

students = {
    101: "Alice",
    102: "Bob",
    103: "Charlie",
    104: "David",
    105: "Emma"
}

print("Original Dictionary:")
print(students)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.1 Add New Entries
# =========================================================

print("1.1 Add New Entries")

students[106] = "Sophia"
students[107] = "Michael"

print(students)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.2 Update Existing Values
# =========================================================

print("1.2 Update Existing Values")

students[103] = "Chris"

print(students)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.3 Access Values
# =========================================================

print("1.3 Access Values")

# Access specific student
print("Student with ID 102:", students[102])

print("\nAll Student Names:")

for name in students.values():
    print(name)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.4 Iterate Through Dictionary
# =========================================================

print("1.4 Iterate Through Dictionary")

for student_id, name in students.items():

    print(f"ID: {student_id} -> Name: {name}")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.5 Print Only Keys
# =========================================================

print("1.5 Print Only Keys")

print("Student IDs:")

for student_id in students.keys():

    print(student_id)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.6 Print Only Values
# =========================================================

print("1.6 Print Only Values")

print("Student Names:")

for name in students.values():

    print(name)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.7 Create a Nested Dictionary
# =========================================================

print("1.7 Create a Nested Dictionary")

student_details = {
    101: {"name": "Alice", "age": 21},
    102: {"name": "Bob", "age": 22},
    103: {"name": "Charlie", "age": 20}
}

print(student_details)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.8 Access Nested Values
# =========================================================

print("1.8 Access Nested Values")

print("Student Name:", student_details[101]["name"])

print("Student Age:", student_details[101]["age"])

print("\n" + "=" * 50 + "\n")


# =========================================================
# 1.9 Delete Elements
# =========================================================

print("1.9 Delete Elements")

sample_students = {
    101: "Alice",
    102: "Bob",
    103: "Charlie",
    104: "David"
}

print("Original Dictionary:")
print(sample_students)

# Delete using del
del sample_students[102]

print("\nAfter del:")
print(sample_students)

# Remove last inserted item
removed_item = sample_students.popitem()

print("\nRemoved using popitem():", removed_item)

print(sample_students)

# Remove using pop()
removed_value = sample_students.pop(101)

print("\nRemoved using pop():", removed_value)

print(sample_students)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 2. Check Key Existence
# =========================================================

print("2. Check Key Existence")

student_id = 103

if student_id in students:

    print(f"Student ID {student_id} exists.")

else:

    print(f"Student ID {student_id} does not exist.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 3. Count Entries
# =========================================================

print("3. Count Entries")

print("Total Number of Students:", len(students))

print("\n" + "=" * 50 + "\n")


# =========================================================
# 4. Merge Two Dictionaries
# =========================================================

print("4. Merge Two Dictionaries")

dictionary_one = {
    101: "Alice",
    102: "Bob"
}

dictionary_two = {
    103: "Charlie",
    104: "David"
}

merged_dictionary = dictionary_one | dictionary_two

print("Merged Dictionary:")
print(merged_dictionary)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 5. Dictionary Comprehension
# =========================================================

print("5. Dictionary Comprehension")

squares = {number: number ** 2 for number in range(1, 6)}

print(squares)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 6. Reverse Dictionary
# =========================================================

print("6. Reverse Dictionary")

original_dictionary = {
    101: "Alice",
    102: "Bob",
    103: "Charlie"
}

reversed_dictionary = {
    value: key for key, value in original_dictionary.items()
}

print("Reversed Dictionary:")
print(reversed_dictionary)

print("\n" + "=" * 50 + "\n")