from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_oop.figure_color import FigureColor


class Rectangle(GeometricFigure):
    figure_name = "Прямоугольник"

    def __init__(self, width, height, color="синий"):
        self.width = self._positive(width, "ширина")
        self.height = self._positive(height, "высота")
        self.color = FigureColor(color)

    @staticmethod
    def _positive(value, label):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{label.capitalize()} должна быть положительным числом")
        return value

    def get_area(self):
        return self.width * self.height

    def __repr__(self):
        return (f"{self.get_name()}: ширина = {self.width}, высота = {self.height}, "
                f"цвет = {self.color.color}, площадь = {self.get_area()}")
