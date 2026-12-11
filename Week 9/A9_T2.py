########################################################
# Task A9_T2
# Developer Kangyu Jin
# Date 2026-12-11
########################################################


import sys

def main():
    print("Program starting")
    while True:
        inputStr = input("Insert exit code(0-255): ")
        try:
            inputInt = int(inputStr)
            if inputInt < 0 or inputInt > 255:
                raise ValueError
            elif inputInt == 0:
                print("Clean exit")
            else:
                print("Error code")
            sys.exit(inputInt)
        except ValueError:
            print("Illegal input. Try again.")


if __name__ == "__main__":
    main()