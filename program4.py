# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Child class (inherits from Person)
class Student(Person):
    def __init__(self, name, age, roll, marks):
        super().__init__(name, age)   # calling parent constructor
        self.roll = roll
        self.marks = marks

    def display_student(self):
        self.display_person()   # using parent method
        print("Roll No:", self.roll)
        print("Marks:", self.marks)

# Main program
s1 = Student("Prajakta", 20, 101, 85)

print("Student Details:\n")
s1.display_student()