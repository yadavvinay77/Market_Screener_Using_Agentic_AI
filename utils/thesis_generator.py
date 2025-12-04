import ollama

def generate_thesis(symbol, df):
    last_price = df["Close"].iloc[-1]

    prompt = f"""
Write a professional investment thesis for NSE stock:

Symbol: {symbol}
Last Price: {last_price}

Include:
- Business summary
- Technical trend
- Support/Resistance situation
- Risk factors
- Entry & Exit zones
- Expected return
- Final verdict

Write clean, structured paragraphs.
"""

    try:
        result = ollama.chat(model="llama3.1", messages=[{"role":"user","content":prompt}])
        return result["message"]["content"]
    except:
        return "AI engine not available."
