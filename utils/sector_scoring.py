import pandas as pd
from utils.data_loader import load_price

def sector_score(symbol):
    """
    Fake sector score but consistent offline.
    Uses RELIANCE as market reference baseline.
    """

    try:
        ref = load_price("RELIANCE.NS")["Close"]
        stock = load_price(symbol)["Close"]

        if len(stock) < 5:
            return 50

        stock_ret = stock.pct_change().dropna()
        ref_ret = ref.pct_change().dropna()

        min_len = min(len(stock_ret), len(ref_ret))
        stock_ret = stock_ret[-min_len:]
        ref_ret = ref_ret[-min_len:]

        corr = stock_ret.corr(ref_ret)
        corr_score = max(0, min(40, (corr or 0) * 40))

        vol = stock_ret.std()
        vol_score = max(0, min(30, 30 - vol * 100))

        final = round(corr_score + vol_score + 20)
        return max(1, min(final, 100))

    except:
        return 50
