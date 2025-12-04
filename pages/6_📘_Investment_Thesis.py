import streamlit as st
from utils.data_loader import load_price
from utils.thesis_generator import generate_thesis

st.title("📘 Investment Thesis (Offline Data)")

symbol = st.selectbox("Stock", ["RELIANCE.NS"])
df = load_price(symbol)

if st.button("Generate Thesis"):
    text = generate_thesis(symbol, df)
    st.write(text)
