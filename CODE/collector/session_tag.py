"""Say which scheduled NSE or BSE cash-market session a moment falls in.

Rules come from RESEARCH/data_collection/evidence/timing_table.csv. Anything not proved there
is "unknown". The answer assumes a normal trading day: holidays and special sessions are not known yet.
"""
import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
TABLE = Path(__file__).resolve().parents[2] / "RESEARCH/data_collection/evidence/timing_table.csv"
UNKNOWN = "unknown"

with TABLE.open(encoding="utf-8", newline="") as f:
    ROWS = list(csv.DictReader(f))


def _tag(exchange, when, auction_stock):
    day, clock = when.date().isoformat(), when.strftime("%H:%M:%S")
    rows = [r for r in ROWS
            if r["exchange"] in (exchange, "all")
            and (r["from"] == "unknown" or r["from"] <= day) and (not r["to"] or day <= r["to"])
            and r["applies_to"] == "cash auction stocks" * auction_stock + "cash" * (not auction_stock)]
    common = [r for r in ROWS
              if r["exchange"] in (exchange, "all") and r["applies_to"] == "cash"
              and (r["from"] == "unknown" or r["from"] <= day) and (not r["to"] or day <= r["to"])]
    rows = rows + [r for r in common if r not in rows]

    # Sessions with a proved start and end. Start included, end excluded.
    for r in rows:
        if r["start"] and r["end"] and r["start"] + ":00" <= clock < r["end"] + ":00":
            return r["session"].split(" (")[0]

    # Normal trading needs a proved start and a proved end for this kind of stock.
    opens = [r["start"] for r in rows if r["session"] == "continuous trading starts"]
    kind = "cash auction stocks" if auction_stock else "cash"
    close = [r for r in rows if r["session"] == "continuous trading ends"]
    # A row for this kind of stock wins; otherwise the row for all cash stocks applies.
    ends = [r["end"] for r in close if r["applies_to"] == kind] or [r["end"] for r in close if r["applies_to"] == "cash"]
    if opens and ends and opens[0] + ":00" <= clock < ends[0] + ":00":
        return "normal trading"
    return UNKNOWN


def session_tag(exchange, when, auction_stock=None):
    """exchange: "NSE" or "BSE". when: datetime with a time zone.
    auction_stock: True, False, or None if not known.
    """
    if exchange not in ("NSE", "BSE"):
        raise ValueError(f"unsupported exchange: {exchange!r}")
    if when.tzinfo is None:
        raise ValueError("time needs a time zone")
    when = when.astimezone(IST)
    if when.weekday() >= 5:
        return UNKNOWN
    if auction_stock is None:
        a, b = _tag(exchange, when, True), _tag(exchange, when, False)
        return a if a == b else UNKNOWN
    return _tag(exchange, when, auction_stock)
