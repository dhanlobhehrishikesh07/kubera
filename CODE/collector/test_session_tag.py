import unittest
from datetime import datetime, timezone

from session_tag import IST, session_tag


def at(text, auction=None, exchange="NSE"):
    return session_tag(exchange, datetime.fromisoformat(text).replace(tzinfo=IST), auction)


class SessionTag(unittest.TestCase):
    def test_pre_open_edges(self):
        self.assertEqual(at("2026-12-30 09:04:59"), "pre-open market and limit orders")
        self.assertEqual(at("2026-12-30 09:05:00"), "pre-open limit orders only")
        self.assertEqual(at("2026-12-30 09:10:00"), "pre-open matching")
        self.assertEqual(at("2026-12-30 09:12:00"), "buffer")
        self.assertEqual(at("2026-12-30 08:59:59"), "unknown")

    def test_normal_trading(self):
        self.assertEqual(at("2026-12-30 09:15:00"), "normal trading")
        self.assertEqual(at("2026-12-30 15:29:59"), "normal trading")

    def test_auction_stock_or_not(self):
        self.assertEqual(at("2026-12-30 15:35", True), "closing auction order entry")
        self.assertEqual(at("2026-12-30 15:35", False), "unknown")
        self.assertEqual(at("2026-12-30 15:35"), "unknown")

    def test_change_of_7_december(self):
        self.assertEqual(at("2026-12-04 15:20", True), "closing auction")
        self.assertEqual(at("2026-12-07 15:20", True), "normal trading")

    def test_gaps_stay_unknown(self):
        self.assertEqual(at("2026-12-30 15:30:30", True), "unknown")
        self.assertEqual(at("2026-12-04 11:00", False), "unknown")
        self.assertEqual(at("2026-12-04 11:00", True), "normal trading")
        self.assertEqual(at("2026-07-01 11:00"), "unknown")

    def test_bse_open_is_not_proved(self):
        self.assertEqual(at("2026-12-30 11:00", exchange="BSE"), "unknown")
        self.assertEqual(at("2026-12-30 15:55", exchange="BSE"), "post close")

    def test_weekend(self):
        self.assertEqual(at("2027-01-02 11:00"), "unknown")

    def test_utc_input(self):
        self.assertEqual(session_tag("NSE", datetime(2026, 12, 30, 5, 30, tzinfo=timezone.utc)), "normal trading")

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            session_tag("NSE", datetime(2026, 12, 30, 11, 0))
        with self.assertRaises(ValueError):
            session_tag("MCX", datetime(2026, 12, 30, 11, 0, tzinfo=IST))


if __name__ == "__main__":
    unittest.main()
