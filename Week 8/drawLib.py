import math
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


class hexagonInfo(colorInfo):
    def __init__(self,
                 center_x=0,
                 center_y=0,
                 apothem=0,
                 fill="",
                 stroke="") -> None:
        colorInfo.__init__(
            self,
            fill=fill,
            stroke=stroke)
        self.points = []
        radius = apothem / math.cos(math.radians(30))
        for i in range(6):
            angleRadian = math.radians(60 * i)
            point_x = int(round(center_x + radius * math.cos(angleRadian)))
            point_y = int(round(center_y + radius * math.sin(angleRadian)))
            self.points.append((point_x, point_y))

    @classmethod
    def getFromInput(cls):
        x = int(input("Middle point X: "))
        y = int(input("Middle point Y: "))
        apothem = int(input("Apothem length: "))
        newHexagon = cls(center_x=x,
                         center_y=y,
                         apothem=apothem)
        newHexagon.fill = input("Insert fill: ")
        newHexagon.stroke = input("Insert stroke: ")
        return newHexagon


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


def drawHexagon(PDwg: Drawing,
                hexagon: hexagonInfo) -> None:
    """
    See https://svgwrite.readthedocs.io/en/latest/classes/shapes.html#polygon
    """
    PDwg.add(Polygon(
        points=hexagon.points,
        fill=hexagon.fill,
        stroke=hexagon.stroke))
    return None


def saveSvg(PDwg: Drawing,
            filename: str) -> None:
    """
    See Drawing.save method https://svgwrite.readthedocs.io/en/latest/classes/drawing.html?highlight=save#svgwrite.drawing.Drawing.save
    """
    PDwg.saveas(filename)
    return None
