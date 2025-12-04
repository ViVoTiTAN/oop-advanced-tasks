from coffee_enums import Intensity
from beverages import Cappuccino

if __name__ == "__main__":
    cap = Cappuccino(Intensity.NORMAL, 100)
    cap.print_coffee_details()