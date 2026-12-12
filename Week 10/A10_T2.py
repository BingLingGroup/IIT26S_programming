########################################################
# Task A10_T2
# Developer Kangyu Jin
# Date 2026-12-12
########################################################


from dataLib import readDataset


def readValues(PFilename: str, PValues: list[int]) -> None:
    readDataset(filename=PFilename,
                datasetList=PValues)
    return None


def sumOfValues(PValues: list[int]) -> int:
    return sum(PValues)


def productOfValues(PValues: list[int]) -> int:
    product = PValues[0]
    for value in PValues[1:]:
        product = product * value
    return product


def main() -> None:
    # 1. Initialize
    Values: list[int] = []
    # 2. Operate
    print("Program starting.")
    # 2.1 ask filename
    filename = input("Insert filename: ")
    # 2.2 read values
    readValues(PFilename=filename, PValues=Values)
    # 2.3 calculate sum of values
    sum = sumOfValues(PValues=Values)
    # 2.4 calculate product of values
    product = productOfValues(PValues=Values)
    # 2.5 display results
    print("# --- Sum of numbers --- #")
    print(sum)
    print("# --- Sum of numbers --- #")
    print("# --- Product of numbers --- #")
    print(product)
    print("# --- Product of numbers --- #")
    # 3. Cleanup
    Values.clear()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
