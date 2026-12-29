"""Made-up prices only. These prove the rule, not anything about a broker or the market."""
import unittest

from price_rule import check

SPLIT = [("2000-03-01", "0.2")]  # 1:5 split
OFFICIAL = [("2000-02-28", "1000.00"), ("2000-02-29", "1010.00"), ("2000-03-01", "202.00")]


def rows(broker):
    return [(d, b, o) for (d, o), b in zip(OFFICIAL, broker)]


class PriceRule(unittest.TestCase):
    def test_unadjusted_passes(self):
        r = check(rows(["1000.00", "1010.00", "202.00"]), SPLIT)
        self.assertEqual((r["passed"], r["series"]), (True, "unadjusted"))

    def test_adjusted_passes(self):
        r = check(rows(["200.00", "202.00", "202.00"]), SPLIT)
        self.assertEqual((r["passed"], r["series"]), (True, "adjusted"))

    def test_bonus_and_split_together(self):
        r = check([("2000-01-01", "100.00", "1000.00")], [("2000-02-01", "0.5"), ("2000-03-01", "0.2")])
        self.assertTrue(r["passed"])

    def test_mixed_series_fails(self):
        self.assertFalse(check(rows(["200.00", "1010.00", "202.00"]), SPLIT)["passed"])

    def test_adjusted_without_known_action_fails(self):
        self.assertFalse(check(rows(["200.00", "202.00", "202.00"]))["passed"])

    def test_tolerance_edge(self):
        self.assertTrue(check([("d", "100.05", "100.00")])["passed"])
        self.assertFalse(check([("d", "100.06", "100.00")])["passed"])

    def test_99_percent_needs_reasons(self):
        data = [(f"d{i:03}", "10.00", "10.00") for i in range(99)] + [("x", "11.00", "10.00")]
        self.assertFalse(check(data)["passed"])
        self.assertTrue(check(data, explained=["x"])["passed"])

    def test_below_99_percent_fails_even_if_explained(self):
        data = [("a", "10.00", "10.00"), ("x", "11.00", "10.00")]
        self.assertFalse(check(data, explained=["x"])["passed"])

    def test_empty_is_an_error(self):
        with self.assertRaises(ValueError):
            check([])


if __name__ == "__main__":
    unittest.main()
