from abc import ABC, abstractmethod

class vehicle (ABC):
    @abstractmethod
    def start_engine(self):
        pass
    def stop_engine(self):
        print("Engine stopped")
    def fuel_type(self):
        print("Fuel type is petrol")


class car(vehicle):
    def start_engine(self):
        print("Car engine started")
    def fuel_type(self):
        print("Car fuel type is diesel")

class bike(vehicle):
    def start_engine(self):
        print("Bike engine started")
    def fuel_type(self):
        print("Bike fuel type is petrol")

class tesla(vehicle):
    def start_engine(self):
        print("Tesla engine started")
    def fuel_type(self):
        print("Tesla fuel type is electric")

# Creating objects
car1 = car()
bike1 = bike()
tesla1 = tesla()

print("Car:")
car1.start_engine()
car1.stop_engine()
car1.fuel_type()
print("\nBike:")
bike1.start_engine()
bike1.stop_engine()
bike1.fuel_type()
print("\nTesla:")
tesla1.start_engine()
tesla1.stop_engine()
tesla1.fuel_type()

