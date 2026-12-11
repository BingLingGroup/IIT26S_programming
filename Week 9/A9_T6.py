########################################################
# Task A9_T6
# Developer Kangyu Jin
# Date 2026-12-06
########################################################


import inputChoice


def saveLines(lines):
    filename = input("Insert filename: ")
    with open(filename, "w", encoding="UTF-8") as output_file:
        output_file.writelines(lines)
    return None


def showOptions():
    print("""Options:
1 - Insert line
2 - Save lines
0 - Exit""")
    return None


def main():
    try:
        lines = []
        print("Program starting.")
        while True:
            showOptions()
            choice = inputChoice.process_input(min=0, max=2)
            if choice == 1:
                lines.append(input("Insert text: "))
            elif choice == 2:
                saveLines(lines)
            elif choice == 0:
                print("Exiting program.")
                break
            else:
                print("Unknown option!")
            print()
    except KeyboardInterrupt:
        if lines:
            print("Keyboard interrupt and unsaved progress!")
            answer = input("Save before quit(y/n)?: ")
            if answer == "y":
                saveLines(lines)
        else:
            print("Closing suddenly.")
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
