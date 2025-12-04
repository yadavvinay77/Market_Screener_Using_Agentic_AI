import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def trend_forecast(df, days=30):
    close = df["Close"].values
    x = np.arange(len(close))
    coeffs = np.polyfit(x, close, deg=2)
    poly = np.poly1d(coeffs)

    future_x = np.arange(len(close), len(close) + days)
    preds = poly(future_x)

    fig = plt.figure(figsize=(10, 4))
    plt.plot(df.index, close, label="Actual")
    future_idx = pd.date_range(df.index[-1], periods=days+1, freq="D")[1:]
    plt.plot(future_idx, preds, label="Trend Forecast")
    plt.legend()

    return fig
