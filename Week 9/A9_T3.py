########################################################
# Task A9_T3
# Developer Kangyu Jin
# Date 2026-12-11
########################################################


import os


HERE = os.path.abspath(os.path.dirname(__file__))


def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    try:
        with open(os.path.join(HERE, filename), encoding="utf-8", mode="r") as inputFile:
            lines = inputFile.readlines()
            print("## {filename} ##".format(filename=filename))
            for line in lines:
                content = line.strip()
                if content:
                    print(content)
            print("## {filename} ##".format(filename=filename))
            print("Program ending.")
    except FileNotFoundError:
        print("Couldn't read file \"{filename}\".".format(filename=filename))
    
    return None


if __name__ == "__main__":
    main()