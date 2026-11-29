import os

import svgwrite

import inputChoice
from drawLib import drawSquare, drawCircle, drawHexagon, saveSvg, squareInfo, circleInfo, hexagonInfo

HERE = os.path.abspath(os.path.dirname(__file__))


def showOptions() -> None:
    print("""Options:
1 - Draw square
2 - Draw circle
3 - Draw hexagon
4 - Save svg
0 - Exit""")
    return None


def main() -> None:
    print("Program starting.")
    dwg = svgwrite.Drawing()
    while True:
        showOptions()
        choice = inputChoice.process_input(min=0, max=4)
        if choice == 1:
            print("Insert square")
            newSquare = squareInfo.getFromInput()
            drawSquare(
                PDwg=dwg,
                left=newSquare.left,
                top=newSquare.top,
                sideLength=newSquare.side,
                color=newSquare.fill,
                strokeColor=newSquare.stroke)
        elif choice == 2:
            print("Insert circle")
            newCircle = circleInfo.getFromInput()
            drawCircle(
                PDwg=dwg,
                centerX=newCircle.x,
                centerY=newCircle.y,
                radius=newCircle.radius,
                color=newCircle.fill,
                stroke=newCircle.stroke)
        elif choice == 3:
            print("Insert hexagon details:")
            newHexagon = hexagonInfo.getFromInput()
            drawHexagon(
                PDwg=dwg,
                hexagon=newHexagon)
        elif choice == 4:
            filename = input("Insert filename: ")
            print("Saving file to \"{filename}\"".format(filename=filename))
            answer = input("Proceed (y/n)?: ")
            if answer == "y":
                filename = os.path.join(HERE, filename)
                saveSvg(PDwg=dwg, 
                        filename=filename)
                print("Vector saved successfully!")
            else:
                print("Saving cancelled.")
        elif choice != 0:
            print("Unknown option.")
        else:
            print("Exiting program.\n")
            break
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
