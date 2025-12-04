from coffee_enums import Intensity
from beverages import PumpkinSpiceLatte

if __name__ == "__main__":
    psl = PumpkinSpiceLatte(Intensity.NORMAL, 100, 50)
    psl.make_pumpkin_spice_latte()