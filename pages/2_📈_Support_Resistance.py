import streamlit as st
from utils.data_loader import load_price
from utils.support_resistance import find_support_resistance
from utils.update_symbols import fetch_nifty500

st.title("📈 Support & Resistance")

symbols = fetch_nifty500()
symbol = st.selectbox("Select Stock", symbols["symbol"].tolist())

df = load_price(symbol)
if df.empty:
    st.error("No offline data found.")
    st.stop()

sr = find_support_resistance(df)

st.write("Support Levels:", sr["Support Levels"])
st.write("Resistance Levels:", sr["Resistance Levels"])

st.line_chart(df["Close"])
