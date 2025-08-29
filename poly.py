class Animal:
    def move(self):
        print("This animal moves in its own way...")

class Dog(Animal):
    def move(self):
        print("Dog is running 🐕💨")

class Bird(Animal):
    def move(self):
        print("Bird is flying high 🕊️")

class Fish(Animal):
    def move(self):
        print("Fish is swimming gracefully 🐠🌊")


# Testing polymorphism ✨
animals = [Dog(), Bird(), Fish()]

for a in animals:
    a.move()
