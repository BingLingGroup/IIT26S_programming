########################################################
# Task A9_T7
# Developer Kangyu Jin
# Date 2026-12-12
########################################################


import shutil
import sys
import os


class copyException(Exception):
    def __init__(self, src, dst):
        self.msg = "Couldn't copy \"{src}\" to \"{dst}\".".format(
            src=src, dst=dst)
        return None

    def __str__(self):
        return self.msg


def showHelp() -> None:
    print("Source file \"{source}\"".format(source=sys.argv[1]))
    print("Destination file \"{dst}\"".format(dst=sys.argv[2]))
    print("Copying file \"{source}\" to \"{dst}\".".format(
        source=sys.argv[1], dst=sys.argv[2]))
    return None


def copyFile(PSrcFile: str, PDstFile: str) -> None:
    Proceed = False
    if (os.path.exists(PDstFile)):
        answer = input("Do you want to overwrite it? (y/n): ")
        if answer == "y":
            Proceed = True
        else:
            return None
    if (os.path.exists(PSrcFile)):
        Proceed = True
    if Proceed:
        try:
            shutil.copy2(src=PSrcFile, dst=PDstFile)
        except:
            raise copyException(src=PSrcFile, dst=PDstFile)
    else:
        raise copyException(src=PSrcFile, dst=PDstFile)
    return None


def main() -> None:
    print("Program starting.")
    if len(sys.argv) == 3:
        showHelp()
        try:
            copyFile(PSrcFile=sys.argv[1], PDstFile=sys.argv[2])
        except copyException as errorMessage:
            print(errorMessage)
            sys.exit(-1)
    else:
        print("""Invalid amount of arguments.
[USAGE] python A9_T7.py src_file dst_file""")
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
