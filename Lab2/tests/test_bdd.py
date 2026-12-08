import math
from pytest_bdd import scenarios, given, when, then, parsers
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square

scenarios("../features/figures.feature")

@given(parsers.parse("прямоугольник шириной {width:d} и высотой {height:d}"), target_fixture="figure")
def rectangle(width, height):
    return Rectangle(width, height)

@given(parsers.parse("круг радиуса {radius:d}"), target_fixture="figure")
def circle(radius):
    return Circle(radius)

@given(parsers.parse("квадрат со стороной {side:d}"), target_fixture="figure")
def square(side):
    return Square(side)

@when("вычислена площадь", target_fixture="area")
def calculate_area(figure):
    return figure.get_area()

@then(parsers.parse("результат равен {expected:d}"))
def result_equals(area, expected):
    assert area == expected

@then("результат равен площади круга радиуса 15")
def circle_area(area):
    assert math.isclose(area, math.pi * 15 ** 2)
