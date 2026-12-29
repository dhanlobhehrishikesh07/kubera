"""E001 price rule: compare broker closes with official closes, allowing for splits and bonuses."""
from decimal import Decimal as D

TOLERANCE = D("0.05")
MIN_MATCH_PCT = D("99")


def check(rows, actions=(), explained=()):
    """rows: (date, broker_close, official_close), dates as YYYY-MM-DD, prices as strings.
    actions: (ex_date, factor) from official records; 1:5 split -> "0.2", 1:1 bonus -> "0.5".
    explained: dates whose difference has a reason written down from an official source.
    The whole series must follow one convention: all unadjusted or all adjusted.
    """
    if not rows:
        raise ValueError("no prices to compare")
    results = {}
    for mode in ("unadjusted", "adjusted"):
        bad = []
        for date, broker, official in rows:
            expected = D(official)
            if mode == "adjusted":
                for ex_date, factor in actions:
                    if date < ex_date:  # only prices before the ex-date are rescaled
                        expected *= D(factor)
            if abs(D(broker) - expected) > TOLERANCE:
                bad.append(date)
        results[mode] = bad
    mode = min(results, key=lambda m: len(results[m]))  # a tie means unadjusted
    bad = results[mode]
    match_pct = D(100) * (len(rows) - len(bad)) / len(rows)
    unexplained = [d for d in bad if d not in explained]
    return {"series": mode, "match_pct": float(match_pct), "mismatches": bad, "unexplained": unexplained,
            "passed": match_pct >= MIN_MATCH_PCT and not unexplained}
