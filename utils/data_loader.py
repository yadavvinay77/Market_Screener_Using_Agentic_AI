import os
import pandas as pd
import yfinance as yf

# --------------------------
# Load Offline Fallback Data
# --------------------------

def load_offline(symbol):
    """Load symbol data from data/history/, fallback to embedded sample."""
    symbol_clean = symbol.replace(".NS", "")
    path = f"data/history/{symbol_clean}.csv"

    # 1) Check for local CSV
    if os.path.exists(path):
        try:
            df = pd.read_csv(path, parse_dates=["Date"])
            df.set_index("Date", inplace=True)
            print(f"✔ Using offline CSV for {symbol_clean}")
            return df
        except Exception as e:
            print(f"⚠ CSV read failure ({symbol_clean}): {e}")

    # 2) Embedded fallback sample
    SAMPLE = {
        "RELIANCE": [
            ["2024-01-01", 2510, 2540, 2500, 2525, 4500000],
            ["2024-01-02", 2525, 2550, 2515, 2545, 4300000],
            ["2024-01-03", 2545, 2560, 2530, 2550, 4200000],
            ["2024-01-04", 2550, 2580, 2540, 2575, 4400000],
            ["2024-01-05", 2575, 2590, 2565, 2580, 4100000],
            ["2024-01-08", 2580, 2610, 2570, 2600, 4700000],
            ["2024-01-09", 2600, 2620, 2590, 2615, 4500000],
            ["2024-01-10", 2615, 2640, 2600, 2630, 4900000],
            ["2024-01-11", 2630, 2650, 2620, 2640, 4600000],
            ["2024-01-12", 2640, 2665, 2630, 2660, 5100000],
        ]
    }

    if symbol_clean in SAMPLE:
        df = pd.DataFrame(
            SAMPLE[symbol_clean],
            columns=["Date", "Open", "High", "Low", "Close", "Volume"]
        )
        df["Date"] = pd.to_datetime(df["Date"])
        df.set_index("Date", inplace=True)
        print(f"✔ Using embedded fallback for {symbol_clean}")
        return df

    print(f"❌ No local or fallback data for {symbol_clean}")
    return pd.DataFrame()


# --------------------------
# Load from yfinance (LIVE)
# --------------------------

def load_yfinance(symbol, period="6mo", interval="1d"):
    try:
        df = yf.download(symbol, period=period, interval=interval, progress=False)

        if df is None or df.empty:
            raise ValueError("Empty data from yfinance")

        print(f"🌍 Using LIVE yfinance data for {symbol}")
        return df

    except Exception as e:
        print(f"❌ YFinance failed for {symbol}: {e}")
        return pd.DataFrame()


# --------------------------
# HYBRID LOADER (MAIN CALL)
# --------------------------

def load_price(symbol, period="6mo", interval="1d"):
    """
    HYBRID LOADER:
    1) Try yfinance (live)
    2) If fail → use offline CSV
    3) If CSV missing → embedded fallback
    """

    # Try live data first
    df = load_yfinance(symbol, period, interval)
    if not df.empty:
        return df

    # Otherwise go offline mode
    return load_offline(symbol)
