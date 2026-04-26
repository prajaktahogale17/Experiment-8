# Grandparent class
class Person:
    def __init__(self, name):
        self.name = name

    def show_person(self):
        print("Name:", self.name)

# Parent class (inherits from Person)
class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

    def show_student(self):
        self.show_person()
        print("Roll No:", self.roll)

# Child class (inherits from Student)
class Result(Student):
    def __init__(self, name, roll, marks):
        super().__init__(name, roll)
        self.marks = marks

    def show_result(self):
        self.show_student()
        print("Marks:", self.marks)

# Main program
r1 = Result("Prajakta", 101, 88)

print("Student Result:\n")
r1.show_result()