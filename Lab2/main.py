try:
    from colorama import Fore, init
except ImportError:
    class _Fore:
        CYAN = ""
    Fore = _Fore()
    def init(**kwargs):
        pass

from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


def main():
    init(autoreset=True)
    variant = 15
    figures = [Rectangle(variant, variant, "синий"),
               Circle(variant, "зелёный"), Square(variant, "красный")]
    print(Fore.CYAN + "Лабораторная работа №5")
    print("Вариант:", variant)
    print()
    for figure in figures:
        print(figure)


if __name__ == "__main__":
    main()
