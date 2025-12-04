import ollama
import json

def explain_with_llama(prompt):
    try:
        res = ollama.chat(model="llama3.1", messages=[{"role": "user", "content": prompt}])
        return res["message"]["content"]
    except:
        return "AI reasoning unavailable."


def multi_agent(symbol, rsi, mfi, atr, sector):

    trend = "Uptrend" if rsi > 55 and mfi > 55 else "Downtrend" if rsi < 45 else "Sideways"
    risk = "Low" if atr < 0.01 else "Medium" if atr < 0.02 else "High"
    entry = "Attractive Entry" if rsi < 30 and mfi < 40 else "Neutral"

    prompt = f"""
Analyze NSE stock:

Symbol: {symbol}
RSI: {rsi}
MFI: {mfi}
ATR: {atr}
Sector Score: {sector}

Trend: {trend}
Risk: {risk}
Entry: {entry}

Give JSON:
{{
 "signal": "BUY/HOLD/SELL",
 "confidence": 0-100,
 "reason": ""
}}
"""

    try:
        out = ollama.chat(model="llama3.1", messages=[{"role": "user", "content": prompt}])
        return json.loads(out["message"]["content"])
    except:
        return {"signal": "HOLD", "confidence": 50, "reason": "AI fallback mode."}
