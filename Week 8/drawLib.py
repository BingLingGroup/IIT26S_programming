from svgwrite import Drawing, cm
from svgwrite.shapes import Rect, Circle, Polygon


class colorInfo:
    def __init__(self,
                 fill="",
                 stroke="") -> None:
        self.fill = fill
        self.stroke = stroke


class squareInfo(colorInfo):
    def __init__(self,
                 left=0,
                 top=0,
                 side=0,
                 fill="",
                 stroke="") -> None:
        colorInfo.__init__(
            self,
            fill=fill,
            stroke=stroke)
        self.left = left
        self.top = top
        self.side = side

    @classmethod
    def getFromInput(cls):
        newSquare = cls()
        newSquare.left = int(input("- Left edge position: "))
        newSquare.top = int(input("- Top edge position: "))
        newSquare.side = int(input("- Side length: "))
        newSquare.fill = input("- Fill color: ")
        newSquare.stroke = input("- Stroke color: ")
        return newSquare


class circleInfo(colorInfo):
    def __init__(self,
                 x=0,
                 y=0,
                 radius=0,
                 fill="",
                 stroke="") -> None:
        colorInfo.__init__(
            self,
            fill=fill,
            stroke=stroke)
        self.x = x
        self.y = y
        self.radius = radius

    @classmethod
    def getFromInput(cls):
        newCircle = cls()
        newCircle.x = int(input("- Center X coord: "))
        newCircle.y = int(input("- Center Y coord: "))
        newCircle.radius = int(input("- Radius: "))
        newCircle.fill = input("- Fill color: ")
        newCircle.stroke = input("- Stroke color: ")
        return newCircle


def drawSquare(PDwg: Drawing,
               left: int,
               top: int,
               sideLength: int,
               color: str,
               strokeColor: str) -> None:
    """
    See https://svgwrite.readthedocs.io/en/latest/classes/shapes.html#rect
    """
    PDwg.add(Rect(
        insert=(left, top),
        size=(sideLength, sideLength),
        fill=color,
        stroke=strokeColor))
    return None


def drawCircle(PDwg: Drawing,
               centerX: int,
               centerY: int,
               radius: int,
               color: str,
               stroke: str) -> None:
    """
    See https://svgwrite.readthedocs.io/en/latest/classes/shapes.html#circle
    """
    PDwg.add(Circle(
        center=(centerX, centerY),
        r=radius,
        fill=color,
        stroke=stroke))
    return None


def saveSvg(PDwg: Drawing,
            filename: str) -> None:
    """
    See Drawing.save method https://svgwrite.readthedocs.io/en/latest/classes/drawing.html?highlight=save#svgwrite.drawing.Drawing.save
    """
    PDwg.saveas(filename)
    return None
