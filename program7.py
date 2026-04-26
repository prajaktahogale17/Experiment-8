# Parent class
class Animal:
    def sound(self):
        print("Animals make sound")

# Child class (overrides parent method)
class Dog(Animal):
    def sound(self):
        print("Dog barks")

# Another child class
class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Main program
a = Animal()
d = Dog()
c = Cat()

print("Calling Animal method:")
a.sound()

print("\nCalling Dog method (overridden):")
d.sound()

print("\nCalling Cat method (overridden):")
c.sound()