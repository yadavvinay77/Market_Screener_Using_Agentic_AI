import streamlit as st
from utils.data_loader import load_price
from utils.forecasting_lstm import lstm_predict
from utils.forecasting_trend import trend_forecast

from run_background import run_in_background
import time

st.title("📉 Forecasting (Offline)")

symbol = st.selectbox("Symbol", ["RELIANCE.NS"])

df = load_price(symbol)
fig = None

def run_lstm():
    global fig
    fig = lstm_predict(df)

placeholder = st.empty()

if st.button("Run Forecast"):
    placeholder.info("⏳ Running LSTM in background…")
    run_in_background(run_lstm)

    while fig is None:
        time.sleep(0.2)

    placeholder.success("Forecast Ready!")
    st.pyplot(fig)
