from coffee_enums import Intensity, SyrupType

class Coffee:
    def __init__(self, coffee_intensity: Intensity, name="Coffee"):
        self.coffee_intensity = coffee_intensity
        self.name = name

    def print_coffee_details(self):
        print(f"Coffee Name: {self.name}")
        print(f"Coffee intensity: {self.coffee_intensity.name}")

    def make_coffee(self):
        print(f"Making {self.name}")
        print(f"Intensity set to {self.coffee_intensity.name}")
        return self

class Cappuccino(Coffee):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, name="Cappuccino"):
        super().__init__(coffee_intensity, name)
        self.ml_of_milk = ml_of_milk

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Cappuccino milk: {self.ml_of_milk} ml")

    def make_cappuccino(self):
        super().make_coffee()
        print(f"Adding {self.ml_of_milk} mls of milk")
        return self

class PumpkinSpiceLatte(Cappuccino):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, mg_of_pumpkin_spice: int):
        super().__init__(coffee_intensity, ml_of_milk, "PumpkinSpiceLatte")
        self.mg_of_pumpkin_spice = mg_of_pumpkin_spice

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Pumpkin Spice: {self.mg_of_pumpkin_spice} mg")

    def make_pumpkin_spice_latte(self):
        super().make_cappuccino()
        print(f"Adding {self.mg_of_pumpkin_spice} mg of pumpkin spice")
        return self

class SyrupCappuccino(Cappuccino):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, syrup: SyrupType):
        super().__init__(coffee_intensity, ml_of_milk, "SyrupCappuccino")
        self.syrup = syrup

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Syrup Type: {self.syrup.name}")

    def make_syrup_cappuccino(self):
        super().make_cappuccino()
        print(f"Adding {self.syrup.name} syrup")
        return self

class Americano(Coffee):
    def __init__(self, coffee_intensity: Intensity, ml_of_water: int):
        super().__init__(coffee_intensity, "Americano")
        self.ml_of_water = ml_of_water

    def print_coffee_details(self):
        super().print_coffee_details()
        print(f"Americano water: {self.ml_of_water} ml")

    def make_americano(self):
        super().make_coffee()
        print(f"Adding {self.ml_of_water} mls of water")
        return self