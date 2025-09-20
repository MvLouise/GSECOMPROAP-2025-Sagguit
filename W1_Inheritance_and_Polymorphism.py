# base class
class Vehicle:
    # class attributes
    def _init_(self, brand, year):
        self.brand = brand
        self.year = year
    # demonstrating polymorphism
    def speed(self):
        pass
    # method
    def start_engine(self):
        print (f"The {self.brand} ({self.year}) engine is starting!")

# subclasses
class Car(Vehicle):
    # unique method 1
    def honk(self):
        print("Car honks: Vroom Vroom!")
    # polymorphism method
    def speed(self):
        return "The top speed is around 150 km/h."

class Truck(Vehicle):
    # unique method 2
    def loadCargo(self, capacity):
        print("Truck loads Cargo: needs to be within {capacity}kg.")
    # polymorphism method
    def speed(self):
        return "The top speed is around 95 km/h."
    
class Motorcycle(Vehicle):
    # unique method 3
    def popWheelie(self):
        print("A motorcycle pops a wheelie: an Akira worthy stunt!")
    # polymorphism method
    def speed(self):
        return "The top speed is around 285 km/h"

# Demonstration of polymorphism
def demonstrate_polymorphism():
    # Create different types of vehicles
    vehicles = [
        Car("BYD Atto 3", 2022),
        Truck("DongFeng EV 45", 2023, 2200),
        Motorcycle("Ducati Scrambler Nightshift", 2021),
        Car("VinFast VF 6", 2025),
        Truck("Hyundai Mighty EV", 2025, 4050),
        Car("Hyundai Ioniq 5", 2021)
    ]
    
    vehicles = [Car(), Truck(), Motorcycle()]

    print("=== Starting All Vehicles ===")
    for vehicle in vehicles:
        print(vehicle.start_engine())
    
    print("\n=== Vehicle-Specific Actions ===")
    for vehicle in vehicles:
        print(f"\n{vehicle}")
        
        # Common method (polymorphic)
        print(f"  - {vehicle.start_engine()}")
        
        # Unique methods (type-specific)
        if isinstance(vehicle, Car):
            print(f"  - {vehicle.honk()}")
        elif isinstance(vehicle, Truck):
            print(f"  - {vehicle.load_cargo(3)}")
        elif isinstance(vehicle, Motorcycle):
            print(f"  - {vehicle.pop_wheelie()}")