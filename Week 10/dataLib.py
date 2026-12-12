########################################################
# dataLib.py
# Developer Kangyu Jin
# Date 2026-12-12
########################################################


import os
import sys


HERE = os.path.abspath(os.path.dirname(__file__))


def readDataset(filename: str, datasetList: list[int]) -> None:
    newFilename = os.path.join(HERE, filename)
    try:
        with open(newFilename, encoding="utf-8", mode="r") as input_file:
            lines = input_file.readlines()
            for line in lines:
                content = line.strip()
                if content:
                    datasetList.append(int(content))
    except Exception as errorMessage:
        print("{name}: {content}".format(
            name=type(errorMessage).__name__, 
            content=errorMessage))
        sys.exit(-1)
    return None


def formatDataset(datasetList: list[int], isHorizontal: bool) -> str:
    if not isHorizontal:
        return "\n".join(str(x) for x in datasetList)
    else:
        return ", ".join(str(x) for x in datasetList)
