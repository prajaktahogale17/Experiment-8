class Student:
    college = "GCEK"   # class variable (common for all objects)

    def __init__(self, name, roll):
        self.name = name      # instance variable
        self.roll = roll      # instance variable

    def display(self):
        print("\nStudent Details:")
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("College:", Student.college)

# creating objects
s1 = Student("Prajakta", 101)
s2 = Student("Vaishnavi", 102)

# accessing variables
s1.display()
s2.display()

# changing class variable
Student.college = "Government Engineering College"

print("\nAfter changing class variable:\n")
s1.display()
s2.display()