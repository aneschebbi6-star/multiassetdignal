import os

import yfinance as yf
from dotenv import load_dotenv


load_dotenv()

DEFAULT_ASSETS = ["BTC-USD", "ETH-USD", "AAPL", "TSLA", "SOL-USD"]
DOWNLOAD_ATTEMPTS = [
    {"period": "5d", "interval": "10m"},
    {"period": "5d", "interval": "15m"},
    {"period": "1mo", "interval": "1h"},
    {"period": "6mo", "interval": "1d"},
]


def get_assets():
    raw_assets = os.getenv("ASSETS", ",".join(DEFAULT_ASSETS))
    return [asset.strip() for asset in raw_assets.split(",") if asset.strip()]


def fetch_asset(symbol):
    errors = []

    for attempt in DOWNLOAD_ATTEMPTS:
        try:
            df = yf.download(
                symbol,
                period=attempt["period"],
                interval=attempt["interval"],
                auto_adjust=False,
                progress=False,
                threads=False,
            )
        except Exception as exc:
            errors.append(f"{attempt['period']} / {attempt['interval']}: {exc}")
            continue

        if not df.empty:
            print(f"{symbol}: {len(df)} rows ({attempt['period']} / {attempt['interval']})")
            return df, None

        errors.append(f"{attempt['period']} / {attempt['interval']}: empty response")

    return None, "; ".join(errors)


def fetch_data():
    all_data = {}
    errors = {}

    for symbol in get_assets():
        df, error = fetch_asset(symbol)
        all_data[symbol] = df
        if error:
            errors[symbol] = error
            print(f"{symbol}: {error}")

    return all_data, errors
