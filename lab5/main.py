from field import field


def main() -> None:
    goods = [
        {"title": "Ковёр", "price": 2000, "color": "green"},
        {"title": "Диван", "price": None},
        {"price": 0},
    ]

    print("Лабораторная работа № 5. Модульное тестирование")
    print("Названия:", list(field(goods, "title")))
    print("Цены:", list(field(goods, "price")))
    print("Названия и цены:", list(field(goods, "title", "price")))


if __name__ == "__main__":
    main()
