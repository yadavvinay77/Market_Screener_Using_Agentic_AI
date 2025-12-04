import pandas as pd

def detect_patterns(df):
    patterns = []

    for i in range(1, len(df)):
        o, h, l, c = df.iloc[i][["Open", "High", "Low", "Close"]]
        prev_o, prev_c = df.iloc[i - 1][["Open", "Close"]]

        # Doji
        if abs(c - o) <= (h - l) * 0.1:
            patterns.append(("Doji", df.index[i]))

        # Bullish Engulfing
        if c > o and prev_c < prev_o and c > prev_o and o < prev_c:
            patterns.append(("Bullish Engulfing", df.index[i]))

        # Bearish Engulfing
        if c < o and prev_c > prev_o and o > prev_c and c < prev_o:
            patterns.append(("Bearish Engulfing", df.index[i]))

    return patterns
