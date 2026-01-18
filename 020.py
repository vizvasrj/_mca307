from myprint import print

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"vehicle details: " \
              f"{self.brand} {self.model}")

    def start_engine(self):
        print("generic vehicle engine is starting...")

class Car(Vehicle):
    def __init__(self, brand, model, num_doors):
        super().__init__(brand, model)
        self.num_doors = num_doors

    def start_engine(self):
        print(f"the {self.brand} {self.model}"
               " car engine roars to life! (vroom vroom)")

    def honk(self):
        print("beep beep!")

if __name__ == "__main__":
    print("--- parent class object (vehicle) ---")
    generic_vehicle = Vehicle("genericbrand", "basemodel")
    generic_vehicle.display_info()
    generic_vehicle.start_engine()

    print("\n--- child class object (car) ---")
    my_car = Car("toyota", "corolla", 4)
    my_car.display_info()
    my_car.start_engine()
    my_car.honk()