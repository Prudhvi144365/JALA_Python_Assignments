# =========================================================
# Assignment-11: File Handling in Python
# =========================================================

import os
from datetime import datetime


# =========================================================
# 1. Read a Text File
# =========================================================

print("1. Read a Text File")

with open("sample.txt", "r") as file:

    content = file.read()

    print(content)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 2. Write to a Text File
# =========================================================

print("2. Write to a Text File")

user_text = input("Enter text to write into the file: ")

# Writing to file
with open("output.txt", "w") as file:

    file.write(user_text + "\n")

print("Data written successfully.")

# Appending to file
with open("output.txt", "a") as file:

    file.write("This line is added using append mode.\n")

print("Data appended successfully.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 3. Read File Using File Object (Stream)
# =========================================================

print("3. Read File Using File Object (Stream)")

# Using read()
with open("sample.txt", "r") as file:

    print("Using read():")
    print(file.read())

print("\n" + "-" * 50 + "\n")

# Using readline()
with open("sample.txt", "r") as file:

    print("Using readline():")

    print(file.readline())
    print(file.readline())

print("\n" + "-" * 50 + "\n")

# Using readlines()
with open("sample.txt", "r") as file:

    print("Using readlines():")

    lines = file.readlines()

    print(lines)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 4. Random Access File Reading
# =========================================================

print("4. Random Access File Reading")

with open("sample.txt", "r") as file:

    # Move cursor to position 11
    file.seek(11)

    content = file.read()

    print(content)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 5. Read from a Specific Index
# =========================================================

print("5. Read from a Specific Index")

with open("sample.txt", "r") as file:

    # Move cursor to index 8
    file.seek(8)

    # Read 20 characters
    content = file.read(20)

    print(content)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 6. Check File Permissions
# =========================================================

print("6. Check File Permissions")

file_path = "sample.txt"

print("Read Permission:",
      os.access(file_path, os.R_OK))

print("Write Permission:",
      os.access(file_path, os.W_OK))

print("\n" + "=" * 50 + "\n")


# =========================================================
# 7. Count Words, Lines, and Characters
# =========================================================

print("7. Count Words, Lines, and Characters")

with open("sample.txt", "r") as file:

    content = file.read()

    characters = len(content)

    words = len(content.split())

    lines = len(content.splitlines())

print("Number of Characters:", characters)
print("Number of Words:", words)
print("Number of Lines:", lines)

print("\n" + "=" * 50 + "\n")


# =========================================================
# 8. Copy File Content
# =========================================================

print("8. Copy File Content")

with open("sample.txt", "r") as source_file:

    content = source_file.read()

with open("copied_file.txt", "w") as destination_file:

    destination_file.write(content)

print("File copied successfully.")

print("\n" + "=" * 50 + "\n")


# =========================================================
# 9. Append Data with Timestamp
# =========================================================

print("9. Append Data with Timestamp")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

log_message = f"Log Entry Added at: {timestamp}\n"

with open("log.txt", "a") as log_file:

    log_file.write(log_message)

print("Timestamp appended successfully.")

print("\n" + "=" * 50 + "\n")