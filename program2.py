class Student:
    # constructor
    def __init__(self, name, roll, marks):
        print("Constructor is called automatically!")
        self.name = name
        self.roll = roll
        self.marks = marks

    # method to display details
    def display(self):
        print("\nStudent Details:")
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("Marks:", self.marks)

# creating objects
s1 = Student("Prajakta", 101, 85)
s2 = Student("Vaishnavi", 102, 90)

# calling method
s1.display()
s2.display()