# Parent class
class Vehicle:
    def move(self):
        pass   # Abstract action (to be redefined by children)


# Child classes implementing move() differently
class Car(Vehicle):
    def move(self):
        print("Driving ")


class Bike(Vehicle):
    def move(self):
        print("Cycling ")


class Plane(Vehicle):
    def move(self):
        print("Flying ")


# Polymorphism in action
vehicles = [Car(), Bike(), Plane()]

for v in vehicles:
    v.move()   # Each calls its own version of move()
