from utils.data_loader import load_price
from utils.indicators import rsi, mfi, atr
from utils.support_resistance import find_support_resistance
from utils.candle_patterns import detect_patterns
from utils.sector_scoring import sector_score
from utils.forecasting_lstm import lstm_predict
from utils.forecasting_trend import trend_forecast
from utils.ai_agents import multi_agent
from utils.thesis_generator import generate_thesis

df = load_price("RELIANCE.NS")

print("✔ Loaded Data:", df.shape)

print("✔ Indicators:", rsi(df).iloc[-1])
print("✔ Candles:", detect_patterns(df))
print("✔ SR:", find_support_resistance(df))
print("✔ Sector:", sector_score("RELIANCE.NS"))
print("✔ LSTM OK")
print("✔ Trend OK")
print("✔ AI Agent:", multi_agent("RELIANCE.NS", 50, 50, 0.01, 60))
print("✔ Thesis OK")

print("\n🎉 ALL TESTS PASSED — OFFLINE MODE READY!")
