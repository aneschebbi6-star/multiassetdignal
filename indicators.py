import pandas as pd


def add_indicators(df):
    if df.empty:
        return df

    close = _close_series(df)

    delta = close.diff()
    gains = delta.clip(lower=0)
    losses = -delta.clip(upper=0)

    avg_gain = gains.ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    avg_loss = losses.ewm(alpha=1 / 14, min_periods=14, adjust=False).mean()
    rs = avg_gain / avg_loss

    df["RSI"] = 100 - (100 / (1 + rs))

    ema_fast = close.ewm(span=12, adjust=False).mean()
    ema_slow = close.ewm(span=26, adjust=False).mean()
    df["MACD"] = ema_fast - ema_slow
    df["MACD_signal"] = df["MACD"].ewm(span=9, adjust=False).mean()

    return df


def get_signal(df):
    if df.empty or "RSI" not in df:
        return "Donnees indisponibles"

    rsi_values = df["RSI"].dropna()
    if rsi_values.empty:
        return "Pas assez de donnees"

    rsi = rsi_values.iloc[-1]
    if rsi < 30:
        return "ACHAT (RSI survendu)"
    if rsi > 70:
        return "VENTE (RSI surachete)"
    return "NEUTRE"


def _close_series(df):
    close = df["Close"]
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    return close
