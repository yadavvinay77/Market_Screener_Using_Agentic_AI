import streamlit as st
from pathlib import Path

# ---------------------------------------------------------
# Streamlit Global Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="NSE AI Screener",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# PROJECT HEADER
# ---------------------------------------------------------
st.markdown(
    """
    <h1 style="text-align:center; color:#2b83ba;">
        📊 NSE AI Trading & Investment Research Suite
    </h1>
    <h3 style="text-align:center; color:#4c4c4c;">
        Powered by PyTorch LSTM • Multi-Agent AI • Support/Resistance • Candlestick Analysis • Ollama Llama3.1
    </h3>
    <br>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# MAIN HOME PAGE (When no page selected)
# ---------------------------------------------------------
st.write("### 👈 Select a module from the sidebar to begin your analysis.")

st.markdown(
    """
    ---
    ### 🧰 **Tools Available:**
    **1. Screener** – RSI, MFI, ATR, Sector Score, Buy Signals  
    **2. Support & Resistance** – Pivot-based levels with clustering  
    **3. Candlestick Signals** – Engulfing, Doji, Pin Bar patterns  
    **4. Forecasting** – PyTorch LSTM + Trend Model (Background Mode)  
    **5. Multi-Agent AI** – Trend, Risk, Entry, Exit + Llama3.1  
    **6. Investment Thesis** – Full professional AI-generated research  
    ---
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# SIDEBAR NAVIGATION (links to pages folder)
# ---------------------------------------------------------
st.sidebar.title("📂 Navigation")
st.sidebar.markdown("Select a tool to open the analysis module.")

# Show available pages
pages_path = Path(__file__).parent / "pages"
page_files = sorted(pages_path.glob("*.py"))

st.sidebar.markdown("### 📑 Available Modules:")
for page in page_files:
    label = page.name.split("_", 1)[1].replace(".py", "")
    st.sidebar.write(f"- {label}")

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.markdown(
    """
    <br><br>
    <hr>
    <p style="text-align:center; color:#888;">
        Built with ❤️ for advanced Indian market research • Powered by Streamlit + PyTorch + Ollama
    </p>
    """,
    unsafe_allow_html=True,
)
