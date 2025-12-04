from coffee_enums import Intensity, SyrupType  # Updated import

class Coffee:
    def __init__(self, coffee_intensity: Intensity, name="Coffee"):
        self.coffee_intensity = coffee_intensity
        self.name = name

class Cappuccino(Coffee):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, name="Cappuccino"):
        super().__init__(coffee_intensity, name)
        self.ml_of_milk = ml_of_milk

class PumpkinSpiceLatte(Cappuccino):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, mg_of_pumpkin_spice: int):
        super().__init__(coffee_intensity, ml_of_milk, "PumpkinSpiceLatte")
        self.mg_of_pumpkin_spice = mg_of_pumpkin_spice

class SyrupCappuccino(Cappuccino):
    def __init__(self, coffee_intensity: Intensity, ml_of_milk: int, syrup: SyrupType):
        super().__init__(coffee_intensity, ml_of_milk, "SyrupCappuccino")
        self.syrup = syrup

class Americano(Coffee):
    def __init__(self, coffee_intensity: Intensity, ml_of_water: int):
        super().__init__(coffee_intensity, "Americano")
        self.ml_of_water = ml_of_water