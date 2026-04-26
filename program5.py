# Parent class 1
class Father:
    def __init__(self, fname):
        self.fname = fname

    def show_father(self):
        print("Father Name:", self.fname)

# Parent class 2
class Mother:
    def __init__(self, mname):
        self.mname = mname

    def show_mother(self):
        print("Mother Name:", self.mname)

# Child class (inherits from both Father and Mother)
class Child(Father, Mother):
    def __init__(self, fname, mname, cname):
        Father.__init__(self, fname)
        Mother.__init__(self, mname)
        self.cname = cname

    def display(self):
        print("Child Name:", self.cname)
        self.show_father()
        self.show_mother()

# Main program
c1 = Child("Prakash", "Pallawi", "Prajakta")

print("Family Details:\n")
c1.display()