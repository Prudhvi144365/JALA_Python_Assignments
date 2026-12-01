# =========================================================
# class_two.py
# =========================================================

# Relative Import
from .class_one import ClassOne


class ClassTwo:

    def __init__(self, course):

        self.course = course

        print("ClassTwo Constructor Called")

    def display_course(self):

        print(f"Course Name: {self.course}")

    def create_class_one_object(self):

        student = ClassOne("Alex")

        student.display_message()