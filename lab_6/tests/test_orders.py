import unittest
from unittest.mock import Mock

from orders import (
    BikeOrderFactory,
    GiftWrap,
    NoDiscount,
    PercentageDiscount,
    PickupOrderFactory,
    total,
)


class OrderTests(unittest.TestCase):
    def test_delivery_factories_create_orders_with_different_fees(self):
        self.assertEqual(PickupOrderFactory().create(1000).price(), 1000)
        self.assertEqual(BikeOrderFactory().create(1000).price(), 1250)

    def test_gift_wrap_adds_its_fee(self):
        order = PickupOrderFactory().create(1000)
        self.assertEqual(GiftWrap(order).price(), 1120)

    def test_discount_applies_to_wrapped_order(self):
        order = GiftWrap(BikeOrderFactory().create(1000))
        self.assertEqual(total(order, PercentageDiscount(10)), 1233)

    def test_no_discount_keeps_price(self):
        order = PickupOrderFactory().create(1000)
        self.assertEqual(total(order, NoDiscount()), 1000)

    def test_invalid_discount_is_rejected(self):
        with self.assertRaises(ValueError):
            PercentageDiscount(101)

    def test_total_uses_injected_discount(self):
        discount = Mock(spec=NoDiscount)
        discount.apply.return_value = 900
        order = GiftWrap(PickupOrderFactory().create(1000))

        self.assertEqual(total(order, discount), 900)
        discount.apply.assert_called_once_with(1120)
