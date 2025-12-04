from coffee_enums import Intensity, SyrupType
from beverages import PumpkinSpiceLatte, Cappuccino, SyrupCappuccino, Americano, Coffee


class Barista:
    def __init__(self):
        self.orders = []

    def take_order(self, order_type: str, intensity: Intensity, **kwargs):
        coffee = None

        if order_type == "PumpkinSpiceLatte":
            coffee = PumpkinSpiceLatte(intensity, kwargs.get('milk', 0), kwargs.get('spice', 0))
        elif order_type == "Cappuccino":
            coffee = Cappuccino(intensity, kwargs.get('milk', 0))
        elif order_type == "SyrupCappuccino":
            coffee = SyrupCappuccino(intensity, kwargs.get('milk', 0), kwargs.get('syrup', SyrupType.VANILLA))
        elif order_type == "Americano":
            coffee = Americano(intensity, kwargs.get('water', 0))

        if coffee:
            self.orders.append(coffee)
            print(f"Barista: Order received for {order_type}.")

    def serve_orders(self):
        print("\n--- Barista is preparing orders ---")
        for coffee in self.orders:
            print("\n[Details]")
            coffee.print_coffee_details()

            print("[Preparation]")
            if isinstance(coffee, PumpkinSpiceLatte):
                coffee.make_pumpkin_spice_latte()
            elif isinstance(coffee, SyrupCappuccino):
                coffee.make_syrup_cappuccino()
            elif isinstance(coffee, Cappuccino):
                coffee.make_cappuccino()
            elif isinstance(coffee, Americano):
                coffee.make_americano()
            else:
                coffee.make_coffee()

        self.orders = []