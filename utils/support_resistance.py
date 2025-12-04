import numpy as np
import pandas as pd

def find_pivots(df, left=3, right=3):
    highs = df["High"].values
    lows = df["Low"].values

    pivots_high = []
    pivots_low = []

    for i in range(left, len(df) - right):
        high_range = highs[i-left:i+right+1]
        low_range = lows[i-left:i+right+1]

        if highs[i] == high_range.max():
            pivots_high.append((i, highs[i]))

        if lows[i] == low_range.min():
            pivots_low.append((i, lows[i]))

    return pivots_high, pivots_low


def cluster_levels(pivots, threshold=0.01):
    if not pivots:
        return []

    pivots = sorted([p[1] for p in pivots])
    clusters = [pivots[0]]

    for level in pivots:
        if abs(level - clusters[-1]) / clusters[-1] > threshold:
            clusters.append(level)

    return clusters


def find_support_resistance(df):
    piv_highs, piv_lows = find_pivots(df)

    res = cluster_levels(piv_highs)
    sup = cluster_levels(piv_lows)

    return {
        "Resistance Levels": res,
        "Support Levels": sup
    }
