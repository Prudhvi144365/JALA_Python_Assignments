# =========================================================
# main.py
# =========================================================

# Import using full module path
import mypackage.class_one

# Import using direct class import
from mypackage.class_two import ClassTwo

# Alias Import
import mypackage.class_one as c1


# =========================================================
# Creating Object using full module path
# =========================================================

print("\nUsing Full Module Path Import\n")

object_one = mypackage.class_one.ClassOne("John")

object_one.display_message()

print("Returned Name:", object_one.get_name())

print("\n" + "=" * 50 + "\n")


# =========================================================
# Creating Object using direct class import
# =========================================================

print("Using Direct Class Import\n")

object_two = ClassTwo("Python Programming")

object_two.display_course()

object_two.create_class_one_object()

print("\n" + "=" * 50 + "\n")


# =========================================================
# Using Alias Import
# =========================================================

print("Using Alias Import\n")

alias_object = c1.ClassOne("Emma")

alias_object.display_message()

print("\n" + "=" * 50 + "\n")


# =========================================================
# Final Program Output
# =========================================================

print("Program Executed Successfully")

print("\n" + "=" * 50 + "\n")