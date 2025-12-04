import pandas as pd
import numpy as np

def rsi(df, period=14):
    delta = df["Close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / (avg_loss + 1e-9)
    return 100 - (100 / (1 + rs))


def mfi(df, period=14):
    typical = (df["High"] + df["Low"] + df["Close"]) / 3
    money_flow = typical * df["Volume"]

    positive_flow = []
    negative_flow = []

    for i in range(1, len(df)):
        if typical.iloc[i] > typical.iloc[i - 1]:
            positive_flow.append(money_flow.iloc[i])
            negative_flow.append(0)
        else:
            negative_flow.append(money_flow.iloc[i])
            positive_flow.append(0)

    pos_mf = pd.Series(positive_flow).rolling(period).sum()
    neg_mf = pd.Series(negative_flow).rolling(period).sum()

    mfr = pos_mf / (neg_mf + 1e-9)
    return 100 - (100 / (1 + mfr))


def atr(df, period=14):
    high_low = df["High"] - df["Low"]
    high_close = (df["High"] - df["Close"].shift()).abs()
    low_close = (df["Low"] - df["Close"].shift()).abs()

    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    return tr.rolling(period).mean()
