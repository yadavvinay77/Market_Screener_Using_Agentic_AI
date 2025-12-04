import streamlit as st
import pandas as pd

from utils.data_loader import load_price
from utils.indicators import rsi, mfi, atr
from utils.sector_scoring import sector_score
from utils.update_symbols import fetch_nifty500

st.title("📊 Offline Screener")

symbols = fetch_nifty500()
symbol = st.selectbox("Select Stock", symbols["symbol"].tolist())

df = load_price(symbol)

if df.empty:
    st.error(f"No offline data found for {symbol}. Add CSV to data/history/")
    st.stop()

df["RSI"] = rsi(df)
df["MFI"] = mfi(df)
df["ATR"] = atr(df)

st.line_chart(df["Close"])

st.metric("RSI", f"{df['RSI'].iloc[-1]:.2f}")
st.metric("MFI", f"{df['MFI'].iloc[-1]:.2f}")
st.metric("ATR", f"{df['ATR'].iloc[-1]:.4f}")

sector = sector_score(symbol)
st.metric("Sector Score", sector)

if df["RSI"].iloc[-1] < 30 and df["MFI"].iloc[-1] < 40:
    st.success("🔥 Buy Zone Detected")
else:
    st.info("No buy zone currently")
