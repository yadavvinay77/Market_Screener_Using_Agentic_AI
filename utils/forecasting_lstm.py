import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn

# ==========================
# LSTM Model
# ==========================

class LSTMModel(nn.Module):
    def __init__(self, input_size=1, hidden_size=32, num_layers=2):
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out


# ==========================
# Main Forecast Function
# ==========================

def lstm_predict(df, seq_len=20, future=10):
    """
    Safe LSTM predictor:
    - Works even with very small datasets
    - Produces graceful fallback instead of errors
    """

    closes = df["Close"].values.astype(float)

    # ❗ SAFETY CHECK: dataset too small
    if len(closes) < seq_len + 5:
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(df.index, closes, label="Close Price")
        ax.set_title("LSTM Forecast (Not enough data — showing actual only)")
        ax.legend()
        return fig

    # Normalize
    mean, std = closes.mean(), closes.std()
    norm = (closes - mean) / std

    # Create sequences
    X, y = [], []
    for i in range(len(norm) - seq_len):
        X.append(norm[i:i+seq_len])
        y.append(norm[i+seq_len])

    if len(X) == 0:
        # Final fallback
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(df.index, closes)
        ax.set_title("LSTM Forecast (fallback — no sequence possible)")
        return fig

    # Convert to tensors
    X = torch.tensor(X, dtype=torch.float32).unsqueeze(-1)
    y = torch.tensor(y, dtype=torch.float32)

    model = LSTMModel()
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

    # Small training loop
    for _ in range(50):
        optimizer.zero_grad()
        pred = model(X).squeeze()
        loss = criterion(pred, y)
        loss.backward()
        optimizer.step()

    # Forecast future
    last_seq = norm[-seq_len:]
    future_preds = []

    for _ in range(future):
        seq_tensor = torch.tensor(last_seq, dtype=torch.float32).unsqueeze(0).unsqueeze(-1)
        next_val = model(seq_tensor).item()
        future_preds.append(next_val)
        last_seq = np.append(last_seq[1:], next_val)

    # Denormalize forecast
    future_preds = (np.array(future_preds) * std) + mean

    # Plot
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(df.index, closes, label="Actual Price")
    future_dates = pd.date_range(df.index[-1], periods=future+1, freq="D")[1:]
    ax.plot(future_dates, future_preds, label="Forecast", linestyle="--")
    ax.legend()
    ax.set_title("LSTM Price Forecast")
    return fig
