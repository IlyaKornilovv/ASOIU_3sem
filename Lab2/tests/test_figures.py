import math
import unittest
from unittest.mock import patch
from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


class TestFigures(unittest.TestCase):
    def test_rectangle_area(self):
        self.assertEqual(Rectangle(15, 15, "синий").get_area(), 225)

    def test_circle_area(self):
        self.assertAlmostEqual(Circle(15, "зелёный").get_area(), math.pi * 225)

    def test_square_area(self):
        self.assertEqual(Square(15, "красный").get_area(), 225)

    def test_names_and_inheritance(self):
        self.assertEqual((Rectangle.get_name(), Circle.get_name(), Square.get_name()),
                         ("Прямоугольник", "Круг", "Квадрат"))
        self.assertIsInstance(Square(3), Rectangle)
        self.assertIsInstance(Square(3), GeometricFigure)

    def test_invalid_dimension(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 5)

    def test_main_prints_figures(self):
        from main import main
        with patch("builtins.print") as output:
            main()
        self.assertGreaterEqual(output.call_count, 5)


if __name__ == "__main__":
    unittest.main()
