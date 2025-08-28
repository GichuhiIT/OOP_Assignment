# Activity 2: Polymorphism Challenge 🎭
# Different vehicles with the same action move()

class Vehicle:
    def move(self):
        pass  # base method to override

class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

class Boat(Vehicle):
    def move(self):
        print("Sailing ")

# Example usage
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat()]

    for v in vehicles:
        v.move()
