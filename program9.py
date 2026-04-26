class student:
    def __init__(self,name,age ):
        self.name=name
        self.age=age
    
    def set_age(self,age):
        self.age=age
        print("Age updated successfully!")

    def get_age(self):
        return self.age
    
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)  

s1=student("Prajakta",20)
s1.display()

s1.set_age(21)
s1.display()
