class Student:
    college = "GCEK"   # class variable

    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.__marks = marks   # private variable

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("College:", Student.college)
        print("Marks:", self.__marks)

    def update_marks(self, new_marks):
        self.__marks = new_marks
        print("Marks updated successfully!")

# Main program
s1 = Student("Prajakta", 101, 85)
s2 = Student("Vaishnavi", 102, 90)

s1.display()
s2.display()

s1.update_marks(95)
s1.display()