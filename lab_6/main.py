from orders import BikeOrderFactory, GiftWrap, NoDiscount
from orders import PercentageDiscount, PickupOrderFactory, total


def main():
    subtotal = 1000
    pickup = PickupOrderFactory().create(subtotal)
    delivery = BikeOrderFactory().create(subtotal)
    wrapped = GiftWrap(delivery)

    print("Шаблоны проектирования в Python. Оформление заказа")
    print(f"Стоимость товаров: {subtotal} руб.")
    print(f"Самовывоз: {total(pickup, NoDiscount())} руб.")
    print(f"Курьер: {total(delivery, NoDiscount())} руб.")
    print(f"Курьер и упаковка: {total(wrapped, NoDiscount())} руб.")
    print(f"Курьер, упаковка и скидка 10%: {total(wrapped, PercentageDiscount(10))} руб.")


if __name__ == "__main__":
    main()
