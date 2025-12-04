from barista import Barista
from coffee_enums import Intensity, SyrupType  # Updated import

if __name__ == "__main__":
    my_barista = Barista()

    # Example Orders
    my_barista.take_order("PumpkinSpiceLatte", Intensity.NORMAL, milk=100, spice=50)
    my_barista.take_order("Americano", Intensity.STRONG, water=150)

    my_barista.serve_orders()