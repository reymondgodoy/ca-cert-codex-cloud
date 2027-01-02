import unittest

from shop.invoice import invoice


class InvoiceTests(unittest.TestCase):
    def test_group_before_discount_in_first_seen_order(self):
        lines = [["z1", 125, 6], ["A", 200, 2], ["z1", 125, 4], ["Z1", 50, 1]]
        original = [line.copy() for line in lines]
        self.assertEqual(invoice(iter(lines)), {
            "items": [("z1", 10, 1125), ("A", 2, 400), ("Z1", 1, 50)],
            "subtotal_cents": 1575,
            "shipping_cents": 499,
            "total_cents": 2074,
        })
        self.assertEqual(lines, original)

    def test_round_each_discounted_item_half_up(self):
        result = invoice([("A", 115, 11), ("B", 106, 11)])
        self.assertEqual(result["items"], [("A", 11, 1139), ("B", 11, 1049)])
        self.assertEqual(result["subtotal_cents"], 2188)

    def test_shipping_uses_discounted_subtotal(self):
        for extra, shipping in ((499, 499), (500, 0)):
            with self.subTest(extra=extra):
                result = invoice([("A", 500, 10), ("B", extra, 1)])
                self.assertEqual(result["shipping_cents"], shipping)
                self.assertEqual(result["total_cents"], 4500 + extra + shipping)

    def test_zero_price_still_requires_shipping(self):
        self.assertEqual(invoice([("1", 0, 1)])["total_cents"], 499)

    def test_empty_iterator(self):
        self.assertEqual(invoice(iter(())), {
            "items": [],
            "subtotal_cents": 0,
            "shipping_cents": 0,
            "total_cents": 0,
        })

    def test_invalid_lines(self):
        for line in (
            None, (), ("A", 1), ("A", 1, 1, 1),
            ("", 1, 1), ("é", 1, 1), ("A-", 1, 1), (1, 1, 1),
            ("A", -1, 1), ("A", False, 1), ("A", 1.0, 1),
            ("A", 1, 0), ("A", 1, -1), ("A", 1, True), ("A", 1, 1.0),
        ):
            with self.subTest(line=line), self.assertRaises(ValueError):
                invoice([line])

    def test_inconsistent_unit_prices(self):
        with self.assertRaises(ValueError):
            invoice([("A", 0, 1), ("B", 1, 1), ("A", 1, 1)])


if __name__ == "__main__":
    unittest.main()
