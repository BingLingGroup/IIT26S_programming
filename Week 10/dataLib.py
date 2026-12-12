import os
HERE = os.path.abspath(os.path.dirname(__file__))


def readDataset(filename: str, datasetList: list[int]) -> None:
    newFilename = os.path.join(HERE, filename)
    with open(newFilename, encoding="utf-8", mode="r") as input_file:
        lines = input_file.readlines()
        for line in lines:
            content = line.strip()
            if content:
                datasetList.append(int(content))
        return None