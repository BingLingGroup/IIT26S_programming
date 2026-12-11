########################################################
# Task A9_T1
# Developer Kangyu Jin
# Date 2026-12-11
########################################################


def main():
    print("Program starting.\n")
    sum = 0.0
    while True:
        inputStr = input("Insert a floating-point value (0 to stop): ")
        inputFloat = None
        try:
            inputFloat = float(inputStr)
            sum = sum + inputFloat
        except ValueError:
            print("Error! '{inputStr}' couldn't be converted to float.".format(inputStr=inputStr))
        if inputStr == "0":
            break
    print("\nFinal sum is {sum:.2f}".format(sum=sum))
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()