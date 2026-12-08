from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    figure_name = "Геометрическая фигура"

    @abstractmethod
    def get_area(self):
        """Return the figure area."""

    @classmethod
    def get_name(cls):
        return cls.figure_name
