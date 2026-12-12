########################################################
# Task A10_T4
# Developer Kangyu Jin
# Date 2026-12-06
########################################################


import sys


from dataLib import readDataset, formatDataset


def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    if PAsc:
        while PLeft and PRight:
            if PLeft[0] <= PRight[0]:
                PMerge.append(PLeft[0])
                del PLeft[0]
            else:
                PMerge.append(PRight[0])
                del PRight[0]
        if PLeft:
            PMerge.extend(PLeft)
        if PRight:
            PMerge.extend(PRight)
    else:
        while PLeft and PRight:
            if PLeft[0] >= PRight[0]:
                PMerge.append(PLeft[0])
                del PLeft[0]
            else:
                PMerge.append(PRight[0])
                del PRight[0]
        if PLeft:
            PMerge.extend(PLeft)
        if PRight:
            PMerge.extend(PRight)
    return None


def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    """
    Sort PValues.
    PAsc: in ascending order by default. False will sort in descending order.
    """
    if len(PValues) > 1:
        mid = len(PValues) >> 1
        left = PValues[0:mid]
        right = PValues[mid:]
        mergeSort(PValues=left, PAsc=PAsc)
        mergeSort(PValues=right, PAsc=PAsc)
        PValues.clear()
        merge(PLeft=left, PRight=right, PMerge=PValues, PAsc=PAsc)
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
    mergeSort(PValues=AscList)
    print("Ascending '{filename}' -> {result}".format(
        filename=filename,
        result=formatDataset(datasetList=AscList, isHorizontal=True)))
    mergeSort(PValues=DscList, PAsc=False)
    print("Descending '{filename}' -> {result}".format(
        filename=filename,
        result=formatDataset(datasetList=DscList, isHorizontal=True)))
    return None


if __name__ == "__main__":
    main()
