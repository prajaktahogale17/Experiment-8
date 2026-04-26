class animal:
    def sound(self):
        print("Animals make sound")

class dog(animal):
    def sound(self):
        print("Dog barks")

class cat(animal):
    def sound(self):
        print("Cat meows")

a=animal()
d= dog()
c=cat()

a.sound()
d.sound()
c.sound()