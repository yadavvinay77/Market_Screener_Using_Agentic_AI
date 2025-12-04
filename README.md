📈 AI Stock Screener & Forecasting Dashboard
🔥 Offline-Ready · Hybrid Data Loader · LSTM Forecasting · Agentic AI · Streamlit UI

This project is a full-scale AI-driven stock analytics platform built with:

Python 3.10–3.13

Streamlit Multi-Page App

Hybrid Data Loader (YFinance + Offline Fallback)

LSTM Forecasting

Trend Model Forecasting

Support & Resistance Auto-Detection

Candlestick Pattern Recognition

Sector Scoring Engine

Agentic AI Advisor (Ollama Llama 3.1)

Investment Thesis Generator

🚀 Features
1️⃣ Hybrid Market Data System (Live + Offline)

Auto-fetches from yfinance

If blocked → uses offline CSV

Works without internet

Fully functional on UK networks where NSE/Yahoo is restricted

2️⃣ AI-Powered Forecasting

LSTM neural network (PyTorch)

Handles short & long historical windows

Automatic fallback forecasting when data < seq length

3️⃣ Technical Analysis Engine

RSI, MFI, EMA20/EMA50, ATR

Support / Resistance

Candlestick patterns

4️⃣ Agentic AI Suggestions

Powered by Ollama (Llama3.1):

BUY / SELL / HOLD signals

Confidence scoring

Risk summary

Strategy-aware insights

5️⃣ Portfolio-Ready Screener

Multi-strategy scoring (Value, Growth, Momentum, Quality)

Export results to CSV/Excel

Offline screening supported

💻 Installation
git clone https://github.com/vinay-ai-developer/screener_ai.git
cd screener_ai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt


Run app:

streamlit run app.py

📂 Add Your Own Offline Market Data

Place CSVs here:

data/history/SYMBOL.csv


Format:

Date,Open,High,Low,Close,Volume

🤖 AI Agent (Ollama)

Install Llama 3.1:

ollama pull llama3.1
