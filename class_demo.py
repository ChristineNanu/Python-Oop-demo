
# Activity 1: Classes & Inheritance

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, Battery: {self.battery}mAh")

# Inheritance example
class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, battery, camera_mp):
        super().__init__(brand, model, storage, battery)
        self.camera_mp = camera_mp

    def take_photo(self):
        print(f"{self.brand} {self.model} takes a photo at {self.camera_mp}MP resolution.")

# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass  # Base method to be overridden

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on water ⛵")

# Demonstration

if __name__ == "__main__":
    # Activity 1 Demo
    print("=== Smartphone Demo ===")
    phone1 = Smartphone("Samsung", "Galaxy S23", 256, 4000)
    phone1.info()
    phone1.call("+254700123456")

    phone2 = SmartphoneWithCamera("Apple", "iPhone 15", 512, 4350, 48)
    phone2.info()
    phone2.call("+254712345678")
    phone2.take_photo()

    print("\n=== Vehicle Polymorphism Demo ===")
    vehicles = [Car(), Plane(), Boat()]

    for v in vehicles:
        v.move()
