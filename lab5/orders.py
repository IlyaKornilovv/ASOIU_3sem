from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Protocol


class Priced(Protocol):
    def price(self) -> int: ...


@dataclass(frozen=True)
class PickupOrder:
    subtotal: int

    def price(self) -> int:
        return self.subtotal


@dataclass(frozen=True)
class BikeOrder:
    subtotal: int

    def price(self) -> int:
        return self.subtotal + 250


class OrderFactory(ABC):
    def create(self, subtotal: int) -> Priced:
        if type(subtotal) is not int or subtotal < 0:
            raise ValueError("Стоимость должна быть целым неотрицательным числом")
        return self._make_order(subtotal)

    @abstractmethod
    def _make_order(self, subtotal: int) -> Priced:
        """Создать заказ с выбранным способом получения."""


class PickupOrderFactory(OrderFactory):
    def _make_order(self, subtotal: int) -> Priced:
        return PickupOrder(subtotal)


class BikeOrderFactory(OrderFactory):
    def _make_order(self, subtotal: int) -> Priced:
        return BikeOrder(subtotal)


@dataclass(frozen=True)
class GiftWrap:
    order: Priced

    def price(self) -> int:
        return self.order.price() + 120


class Discount(Protocol):
    def apply(self, amount: int) -> int: ...


class NoDiscount:
    def apply(self, amount: int) -> int:
        return amount


@dataclass(frozen=True)
class PercentageDiscount:
    percent: int

    def __post_init__(self):
        if type(self.percent) is not int or not 0 <= self.percent <= 100:
            raise ValueError("Процент должен быть целым числом от 0 до 100")

    def apply(self, amount: int) -> int:
        return amount * (100 - self.percent) // 100


def total(order: Priced, discount: Discount) -> int:
    return discount.apply(order.price())
