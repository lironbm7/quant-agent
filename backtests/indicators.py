"""Technical indicators for quant-agent strategies."""

import pandas as pd
import numpy as np


def sma(series: pd.Series, period: int) -> pd.Series:
    return series.rolling(window=period, min_periods=period).mean()


def ema(series: pd.Series, period: int) -> pd.Series:
    return series.ewm(span=period, adjust=False).mean()


def wma(series: pd.Series, period: int) -> pd.Series:
    """Weighted moving average (linearly weighted)."""
    weights = np.arange(1, period + 1, dtype=float)
    return series.rolling(window=period, min_periods=period).apply(
        lambda x: np.dot(x, weights) / weights.sum(), raw=True
    )


def weekly_ma(daily_close: pd.Series, period: int, ma_type: str = "sma") -> pd.Series:
    """Compute a weekly MA and map it back to daily frequency.

    Args:
        daily_close: Daily close prices with DatetimeIndex.
        period: Number of weeks for the MA.
        ma_type: 'sma' or 'wma'.
    """
    weekly = daily_close.resample("W-FRI").last().dropna()
    if ma_type == "sma":
        weekly_ma_vals = sma(weekly, period)
    else:
        weekly_ma_vals = wma(weekly, period)
    # Forward-fill weekly MA to daily
    return weekly_ma_vals.reindex(daily_close.index, method="ffill")


def rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)
    avg_gain = gain.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def williams_r(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    hh = high.rolling(window=period).max()
    ll = low.rolling(window=period).min()
    return -100 * (hh - close) / (hh - ll)


def atr(high: pd.Series, low: pd.Series, close: pd.Series, period: int = 14) -> pd.Series:
    tr1 = high - low
    tr2 = (high - close.shift(1)).abs()
    tr3 = (low - close.shift(1)).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    return tr.rolling(window=period, min_periods=period).mean()


def obv(close: pd.Series, volume: pd.Series) -> pd.Series:
    direction = np.sign(close.diff())
    return (volume * direction).cumsum()


def volume_ratio(volume: pd.Series, period: int = 20) -> pd.Series:
    """Current volume / average volume over period."""
    avg = volume.rolling(window=period, min_periods=period).mean()
    return volume / avg


def is_hammer(open_: pd.Series, high: pd.Series, low: pd.Series, close: pd.Series) -> pd.Series:
    """Detect hammer candlestick pattern."""
    body = (close - open_).abs()
    upper_shadow = high - pd.concat([open_, close], axis=1).max(axis=1)
    lower_shadow = pd.concat([open_, close], axis=1).min(axis=1) - low
    candle_range = high - low

    return (
        (lower_shadow > 2 * body) &
        (upper_shadow < 0.3 * candle_range) &
        (candle_range > 0)
    )


def is_bullish_engulfing(open_: pd.Series, close: pd.Series) -> pd.Series:
    """Detect bullish engulfing pattern."""
    prev_bearish = close.shift(1) < open_.shift(1)
    curr_bullish = close > open_
    engulfs = (close > open_.shift(1)) & (open_ < close.shift(1))
    return prev_bearish & curr_bullish & engulfs
