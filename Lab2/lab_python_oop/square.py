from lab_python_oop.rectangle import Rectangle


class Square(Rectangle):
    figure_name = "Квадрат"

    def __init__(self, side, color="красный"):
        self.side = self._positive(side, "сторона")
        super().__init__(side, side, color)

    def __repr__(self):
        return (f"{self.get_name()}: сторона = {self.side}, цвет = {self.color.color}, "
                f"площадь = {self.get_area()}")
