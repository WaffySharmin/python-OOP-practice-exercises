#Exercise 5: Mobile Class
#1. Create a Mobile class with brand and price.
#2. Create three mobile objects with different brands and prices.
#3. Use a constructor and destructor to display messages.
class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
        print(f"Mobile {self.brand} {self.price} Object created.")

    def __del__(self):
        print(f"Mobile {self.brand} {self.price} Object destroyed.")

mobile1 = Mobile("Motorola Edge 50 Pro", 42000)
mobile2 = Mobile("Samsung Galaxy A36 5G", 40000)