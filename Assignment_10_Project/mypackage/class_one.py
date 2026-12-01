# =========================================================
# class_one.py
# =========================================================


class ClassOne:

    def __init__(self, name):

        self.name = name

        print("ClassOne Constructor Called")

    def display_message(self):

        print(f"Hello from ClassOne, {self.name}")

    def get_name(self):

        return self.name