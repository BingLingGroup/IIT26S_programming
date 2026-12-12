########################################################
# Task A10_T1
# Developer Kangyu Jin
# Date 2026-12-12
########################################################


from dataLib import readDataset, formatDataset


def main():
    print("Program starting.")
    datasetList = []
    filename = input("Insert filename: ")
    readDataset(filename=filename,
                datasetList=datasetList)
    print("# --- Vertically --- #")
    print(formatDataset(datasetList=datasetList, isHorizontal=False))
    print("# --- Vertically --- #")
    print("# --- Horizontally --- #")
    print(formatDataset(datasetList=datasetList, isHorizontal=True))
    print("# --- Horizontally --- #")
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
