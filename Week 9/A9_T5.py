########################################################
# Task A9_T5
# Developer Kangyu Jin
# Date 2026-12-06
########################################################


def checkValue(value):
    if value < 0 or value > 255:
        raise ValueError
    return None


def main():
    print("Program starting.")
    red_str = input("Insert red: ")
    green_str = input("Insert green: ")
    blue_str = input("Insert blue: ")
    try:
        red_int = int(red_str)
        green_int = int(green_str)
        blue_int = int(blue_str)
        checkValue(red_int)
        checkValue(green_int)
        checkValue(blue_int)
        print("#{red:02x}{green:02x}{blue:02x}".format(
            red=red_int, 
            green=green_int,
            blue=blue_int))
        print("{red:08b}".format(red=red_int))
        print("{green:08b}".format(green=green_int))
        print("{blue:08b}".format(blue=blue_int))
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
