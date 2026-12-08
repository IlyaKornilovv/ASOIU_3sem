from pytest_bdd import given, parsers, scenarios, then, when

from orders import BikeOrderFactory, GiftWrap, NoDiscount
from orders import PercentageDiscount, PickupOrderFactory, total

scenarios("features/orders.feature")


@given(parsers.parse("заказ на {price:d} рублей с {delivery}"),
       target_fixture="order")
def create_order(price, delivery):
    factories = {"самовывозом": PickupOrderFactory, "курьером": BikeOrderFactory}
    return factories[delivery]().create(price)


@when("добавляется подарочная упаковка", target_fixture="order")
def add_wrap(order):
    return GiftWrap(order)


@when("рассчитывается итог без скидки", target_fixture="amount")
def calculate_without_discount(order):
    return total(order, NoDiscount())


@when(parsers.parse("рассчитывается итог со скидкой {percent:d} процентов"),
      target_fixture="amount")
def calculate_with_discount(order, percent):
    return total(order, PercentageDiscount(percent))


@then(parsers.parse("итог составляет {expected:d} {currency}"))
def check_total(amount, expected, currency):
    assert amount == expected
