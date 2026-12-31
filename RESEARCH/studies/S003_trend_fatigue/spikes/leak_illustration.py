#!/usr/bin/env python3
"""Illustration only (not experiment E007): can a slope that sees the future "predict" random prices?

Made-up random-walk prices have nothing to predict, so an honest method scores about 50 percent.
Needs numpy and scipy. Settings (window 11, order 3) are chosen here; the old settings are unknown.
Run: python3 leak_illustration.py
"""
import numpy as np
from scipy.signal import savgol_coeffs

WINDOW, ORDER, N, SEEDS = 11, 3, 20000, (1, 2, 3, 4, 5)


def slope(price, pos):
    """First derivative at position `pos` inside each window (middle = sees future, last = past only)."""
    c = savgol_coeffs(WINDOW, ORDER, deriv=1, pos=pos, use="dot")
    s = np.lib.stride_tricks.sliding_window_view(price, WINDOW) @ c
    out = np.full(len(price), np.nan)
    out[pos:pos + len(s)] = s
    return out


def accuracy(price, s):
    step = np.diff(price)          # step[t] = price[t+1] - price[t], unknown at time t
    s = s[:-1]
    ok = ~np.isnan(s)
    return 100 * np.mean((s[ok] > 0) == (step[ok] > 0))


def main():
    print(f"window={WINDOW} order={ORDER} candles={N}")
    print("seed  sees_future  past_only")
    for seed in SEEDS:
        price = 1000 + np.cumsum(np.random.default_rng(seed).normal(0, 1, N))
        print(f"{seed:>4}  {accuracy(price, slope(price, WINDOW // 2)):>11.1f}  {accuracy(price, slope(price, WINDOW - 1)):>9.1f}")


if __name__ == "__main__":
    main()
