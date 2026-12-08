import math
from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_oop.figure_color import FigureColor
from lab_python_oop.rectangle import Rectangle


class Circle(GeometricFigure):
    figure_name = "Круг"

    def __init__(self, radius, color="зелёный"):
        self.radius = Rectangle._positive(radius, "радиус")
        self.color = FigureColor(color)

    def get_area(self):
        return math.pi * self.radius ** 2

    def __repr__(self):
        return (f"{self.get_name()}: радиус = {self.radius}, цвет = {self.color.color}, "
                f"площадь = {self.get_area():.2f}")
