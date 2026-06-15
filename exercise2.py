#Exercise 2 : Car Class
#1. create a car class with brand and model.
#2. Create two car objects
#3. Print a message when each object is created and destroyed

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        print(f"Car {self.brand} {self.model} Object created.")

    def __del__(self):
        print(f"Car {self.brand} {self.model} Object Destroyed")

car1 = Car("Genesis", "G70")
car2 = Car("Audi", "Fastback")