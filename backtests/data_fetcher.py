"""Data fetcher for quant-agent backtesting."""

import pandas as pd
import numpy as np
import yfinance as yf
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def fetch_daily(ticker: str, start: str = "2010-01-01", end: str | None = None) -> pd.DataFrame:
    """Fetch daily OHLCV data from Yahoo Finance, cache locally."""
    end = end or datetime.now().strftime("%Y-%m-%d")
    cache_path = DATA_DIR / f"{ticker}_daily.parquet"

    if cache_path.exists():
        df = pd.read_parquet(cache_path)
        last_date = df.index[-1].strftime("%Y-%m-%d")
        if last_date >= end:
            return df[start:end]

    print(f"Fetching {ticker} daily data...")
    df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if df.empty:
        raise ValueError(f"No data returned for {ticker}")

    # Flatten MultiIndex columns if present
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.to_parquet(cache_path)
    return df


def fetch_weekly(ticker: str, start: str = "2010-01-01", end: str | None = None) -> pd.DataFrame:
    """Resample daily data to weekly OHLCV."""
    daily = fetch_daily(ticker, start, end)
    weekly = daily.resample("W-FRI").agg({
        "Open": "first",
        "High": "max",
        "Low": "min",
        "Close": "last",
        "Volume": "sum",
    }).dropna()
    return weekly


def fetch_universe(tickers: list[str], start: str = "2010-01-01") -> dict[str, pd.DataFrame]:
    """Fetch daily data for a list of tickers."""
    data = {}
    for ticker in tickers:
        try:
            data[ticker] = fetch_daily(ticker, start)
        except Exception as e:
            print(f"Warning: Failed to fetch {ticker}: {e}")
    return data


# Strategy universes
MEAN_REVERSION_UNIVERSE = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA", "PANW", "CRWD"]
TREND_FOLLOWING_UNIVERSE = ["AAOI", "SNDK", "COHR", "LITE", "NVDA"]
SECTOR_ETFS = ["SOXX", "SMH", "SPY", "QQQ"]
REGIME_TICKERS = ["^VIX"]
