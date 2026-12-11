########################################################
# Task A10_T3
# Developer Kangyu Jin
# Date 2026-12-06
########################################################


import os
import sys


HERE = os.path.abspath(os.path.dirname(__file__))


def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
    """
    Sort PValues by implementing bubble sort algorithm.
    Handle PValues list like it is a pointer to memory
    Sort the list inplace e.g., PValues[CurrentIndex] = PValues[NextIndex]
    Don't overwrite PValues identifier.
    Tester expects that the PValues list is modified.
    It doesn't catch a return value.
    """
    if PAsc:
        limit = len(PValues) - 1
        while limit > 0:
            i = 0
            while i < limit:
                if PValues[i] > PValues[i + 1]:
                    temp = PValues[i + 1]
                    PValues[i + 1] = PValues[i]
                    PValues[i] = temp
                i = i + 1
            limit = limit - 1
    else:
        limit = len(PValues) - 1
        while limit > 0:
            i = 0
            while i < limit:
                if PValues[i] < PValues[i + 1]:
                    temp = PValues[i + 1]
                    PValues[i + 1] = PValues[i]
                    PValues[i] = temp
                i = i + 1
            limit = limit - 1
    return None


def readDataset(filename: str, datasetList: list[int]) -> None:
    newFilename = os.path.join(HERE, filename)
    with open(newFilename, encoding="utf-8", mode="r") as input_file:
        lines = input_file.readlines()
        for line in lines:
            content = line.strip()
            if content:
                datasetList.append(int(content))
        return None


def main():
    print("Program starting.")
    datasetList = []
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        print("The filename '{filename}' was passed via CLI.".format(
            filename=filename))
    else:
        filename = input("Insert filename: ")
    readDataset(filename=filename,
                datasetList=datasetList)
    print("Raw '{filename}' -> {result}".format(
        filename=filename,
        result=", ".join(str(x) for x in datasetList)))
    AscList = datasetList[:]
    DscList = datasetList[:]
    bubbleSort(PValues=AscList)
    print("Ascending '{filename}' -> {result}".format(
        filename=filename,
        result=", ".join(str(x) for x in AscList)))
    bubbleSort(PValues=DscList, PAsc=False)
    print("Descending '{filename}' -> {result}".format(
        filename=filename,
        result=", ".join(str(x) for x in DscList)))
    return None


if __name__ == "__main__":
    main()
