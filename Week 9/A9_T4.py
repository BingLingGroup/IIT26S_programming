########################################################
# Task A9_T3
# Developer Kangyu Jin
# Date 2026-12-11
########################################################


TEMP_MIN = -273.15
TEMP_MAX = 10000


class temperatureException(Exception):
    def __init__(self, number):
        self.msg = "{number:.1f} temperature out of range.".format(number=number)
        return None

    def __str__(self):
        return self.msg


def collectCelsius():
    celsiusStr = input("Insert Celsius: ")
    try:
        celsiusFloat = float(celsiusStr)
        if celsiusFloat > TEMP_MAX or celsiusFloat < TEMP_MIN:
            raise temperatureException(celsiusFloat)
        print("You inserted {celsius:.1f} °C".format(celsius=celsiusFloat))
    except ValueError:
        print("could not convert string to float: '{Feed}'".format(Feed=celsiusStr))
    except temperatureException as errorMessage:
        print(errorMessage)
    return None


def main():
    print("Program starting.")
    collectCelsius()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()