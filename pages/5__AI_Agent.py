import streamlit as st
from utils.data_loader import load_price
from utils.indicators import rsi, mfi, atr
from utils.sector_scoring import sector_score
from utils.ai_agents import multi_agent

st.title("🤖 AI Agent (Offline Data)")

symbol = st.selectbox("Stock", ["RELIANCE.NS"])

df = load_price(symbol)

df["RSI"] = rsi(df)
df["MFI"] = mfi(df)
df["ATR"] = atr(df)

if st.button("Run AI Analysis"):
    result = multi_agent(
        symbol,
        df["RSI"].iloc[-1],
        df["MFI"].iloc[-1],
        df["ATR"].iloc[-1],
        sector_score(symbol)
    )
    st.json(result)
