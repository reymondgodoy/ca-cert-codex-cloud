import unittest

from shop.delivery_slot import delivery_slot_charge


class DeliverySlotTests(unittest.TestCase):
    def test_zero_rate_preserves_fee(self):
        self.assertEqual(delivery_slot_charge(499, 0), 499)

    def test_half_cent_rounds_up(self):
        self.assertEqual(delivery_slot_charge(205, 10), 226)

    def test_below_half_cent_rounds_down(self):
        self.assertEqual(delivery_slot_charge(204, 10), 224)

    def test_above_half_cent_rounds_up(self):
        self.assertEqual(delivery_slot_charge(206, 10), 227)
