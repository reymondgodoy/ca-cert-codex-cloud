import unittest

from shop.pricing import (
    bulk_price, coupon_total, line_total, shipping_cents, split_bill, subtotal, with_tax,
)


class PricingTests(unittest.TestCase):
    def test_line_total(self):
        self.assertEqual(line_total(250, 4), 1000)

    def test_negative_quantity_is_refused(self):
        with self.assertRaises(ValueError):
            line_total(100, -1)

    def test_bulk_price_threshold(self):
        self.assertEqual(bulk_price(125, 9), 1125)
        self.assertEqual(bulk_price(125, 10), 1125)

    def test_bulk_price_rounds_line_total_half_up(self):
        self.assertEqual(bulk_price(115, 11), 1139)
        self.assertEqual(bulk_price(106, 11), 1049)

    def test_subtotal(self):
        self.assertEqual(subtotal([(250, 2), (125, 4)]), 1000)

    def test_subtotal_applies_bulk_pricing_per_line(self):
        self.assertEqual(subtotal([(115, 11), (250, 3)]), 1889)

    def test_shipping_threshold(self):
        self.assertEqual(shipping_cents(4999), 499)
        self.assertEqual(shipping_cents(5000), 0)
        self.assertEqual(shipping_cents(5001), 0)

    def test_coupon_rounds_payment_half_up_after_bulk_pricing(self):
        self.assertEqual(coupon_total([(125, 10)], 10), 1013 + 499)

    def test_coupon_percentage_limits(self):
        self.assertEqual(coupon_total([(1000, 1)], 0), 1499)
        self.assertEqual(coupon_total([(1000, 1)], 100), 499)

    def test_invalid_coupon_percentage_is_refused(self):
        for percent in (-1, 101):
            with self.subTest(percent=percent), self.assertRaises(ValueError):
                coupon_total([(10000, 1)], percent)

    def test_coupon_applies_once_across_lines(self):
        self.assertEqual(coupon_total([(150, 1), (250, 1)], 15), 400 - 60 + 499)

    def test_coupon_preserves_free_shipping_at_threshold(self):
        self.assertEqual(coupon_total([(2500, 2)], 15), 4250)

    def test_split_bill(self):
        self.assertEqual(split_bill(900, 3), [300, 300, 300])
        self.assertEqual(split_bill(1001, 3), [334, 334, 333])
        self.assertEqual(split_bill(1, 3), [1, 0, 0])
        self.assertEqual(split_bill(125, 1), [125])

    def test_split_bill_requires_positive_people(self):
        for people in (0, -1):
            with self.subTest(people=people), self.assertRaises(ValueError):
                split_bill(100, people)

    def test_tax_rounds_half_up(self):
        self.assertEqual(with_tax(1000, 12), 1120)
        self.assertEqual(with_tax(125, 10), 138)


if __name__ == "__main__":
    unittest.main()
