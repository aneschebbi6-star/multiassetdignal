from apscheduler.schedulers.blocking import BlockingScheduler

from database import init_db, save_signal
from fetcher import fetch_data
from indicators import add_indicators, get_signal


def job():
    data, errors = fetch_data()

    for asset, df in data.items():
        if df is None or df.empty:
            if asset in errors:
                print(f"{asset}: {errors[asset]}")
            print(f"{asset}: no data, skipped")
            continue

        df = add_indicators(df)
        rsi_values = df["RSI"].dropna()
        macd_values = df["MACD"].dropna()

        if rsi_values.empty or macd_values.empty:
            print(f"{asset}: not enough data, skipped")
            continue

        save_signal(asset, rsi_values.iloc[-1], macd_values.iloc[-1], get_signal(df))


init_db()
scheduler = BlockingScheduler()
scheduler.add_job(job, "interval", minutes=15)
job()
scheduler.start()
