from coffee_enums import Intensity, SyrupType  # Updated import

class Coffee:
    def __init__(self, coffee_intensity: Intensity, name="Coffee"):
        self.coffee_intensity = coffee_intensity
        self.name = name

    def print_coffee_details(self):
        print(f"Coffee Name: {self.name}")
        print(f"Coffee intensity: {self.coffee_intensity.name}")

class Cappuccino(Coffee):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, name="Cappuccino"):
        super().__init__(coffee_intensity, name)
        self.ml_of_milk = ml_of_milk

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Cappuccino milk: {self.ml_of_milk} ml")

class PumpkinSpiceLatte(Cappuccino):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, mg_of_pumpkin_spice: int):
        super().__init__(coffee_intensity, ml_of_milk, "PumpkinSpiceLatte")
        self.mg_of_pumpkin_spice = mg_of_pumpkin_spice

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Pumpkin Spice: {self.mg_of_pumpkin_spice} mg")

class SyrupCappuccino(Cappuccino):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, syrup: SyrupType):
        super().__init__(coffee_intensity, ml_of_milk, "SyrupCappuccino")
        self.syrup = syrup

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Syrup Type: {self.syrup.name}")

class Americano(Coffee):
    def __init__(self, coffee_intensity: Intensity, ml_of_water: int):
        super().__init__(coffee_intensity, "Americano")
        self.ml_of_water = ml_of_water

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Americano water: {self.ml_of_water} ml")