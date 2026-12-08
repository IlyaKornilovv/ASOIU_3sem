import math
import sys


def read_number(name, argument=None):
    if argument is not None:
        try:
            value = float(argument)
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print(f"Некорректный аргумент {name}: {argument!r}. Введите число.")

    while True:
        try:
            value = float(input(f"{name} = "))
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print("Ошибка: требуется конечное действительное число.")


def roots_for_y(y):
    if y < 0:
        return []
    if y == 0:
        return [0.0]
    root = math.sqrt(y)
    return [-root, root]


def solve(a, b, c):
    if a == 0:
        if b == 0:
            return None, [], c == 0
        return None, roots_for_y(-c / b), False

    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        y_values = []
    elif discriminant == 0:
        y_values = [-b / (2 * a)]
    else:
        sqrt_d = math.sqrt(discriminant)
        y_values = [
            (-b - sqrt_d) / (2 * a),
            (-b + sqrt_d) / (2 * a),
        ]

    roots = sorted({x for y in y_values for x in roots_for_y(y)})
    return discriminant, roots, False


def main():
    if len(sys.argv) > 4:
        print("Использование: python lab1_procedural.py [A [B [C]]]")
        return 2

    arguments = sys.argv[1:]
    coefficients = [
        read_number(name, arguments[index] if index < len(arguments) else None)
        for index, name in enumerate(("A", "B", "C"))
    ]
    discriminant, roots, infinitely_many = solve(*coefficients)

    if discriminant is None:
        print("При A = 0 квадратного уравнения относительно x² нет; D не определён.")
    else:
        print(f"D = {discriminant:"
              f"g}")

    if infinitely_many:
        print("Любое действительное число является корнем.")
    elif roots:
        print("Действительные корни:", ", ".join(f"{root:g}" for root in roots))
    else:
        print("Действительных корней нет.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())