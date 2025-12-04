import streamlit as st
from utils.data_loader import load_price
from utils.candle_patterns import detect_patterns
from utils.update_symbols import fetch_nifty500

st.title("🕯 Candlestick Patterns")

symbols = fetch_nifty500()
symbol = st.selectbox("Choose Stock", symbols["symbol"].tolist())

df = load_price(symbol)

patterns = detect_patterns(df)
st.write(patterns)
st.line_chart(df["Close"])
