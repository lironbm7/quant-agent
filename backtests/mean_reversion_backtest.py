"""
Strategy 1: Mean-Reversion at 200 WMA for Large-Cap US Equities

Research-backed parameters:
- Entry: Weekly close within 3% of 200 WMA + confirmation signals
- Confirmation: RSI(2) < 15, Weekly RSI < 35, Volume > 1.5x avg, Reversal candle, Williams %R < -90
- Regime filter: SPX > 200 DMA, VIX thresholds
- Exit: Trim at 20 EMA, stop 5% below 200 WMA, time stop 4 weeks
- Transaction cost: 0.1% round-trip
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import pandas as pd
import numpy as np
from dataclasses import dataclass

from data_fetcher import fetch_daily, fetch_weekly, MEAN_REVERSION_UNIVERSE
from indicators import sma, ema, rsi, williams_r, atr, volume_ratio, weekly_ma, is_hammer, is_bullish_engulfing
from metrics import compute_metrics, print_trade_summary, StrategyMetrics


@dataclass
class MeanReversionConfig:
    # Entry
    wma_period: int = 200          # 200-week MA
    entry_band_pct: float = 0.03   # Within 3% of 200 WMA
    min_confirmations: int = 2     # Require at least 2 of 5 signals

    # Confirmation thresholds
    rsi2_threshold: float = 15.0
    weekly_rsi_threshold: float = 35.0
    volume_ratio_threshold: float = 1.5
    williams_r_threshold: float = -90.0

    # Exit
    stop_loss_pct: float = 0.05    # 5% below 200 WMA
    time_stop_days: int = 20       # ~4 weeks
    trim_at_ema20: bool = True     # Trim 1/3 at 20 EMA

    # Regime
    use_regime_filter: bool = True
    vix_pause_threshold: float = 35.0
    vix_reduce_threshold: float = 25.0

    # Costs
    transaction_cost: float = 0.001  # 0.1% round-trip

    # Position sizing
    max_position_pct: float = 0.10   # 10% of portfolio per stock
    initial_capital: float = 1_000_000


def run_backtest(
    config: MeanReversionConfig | None = None,
    start: str = "2012-01-01",
    end: str = "2026-03-25",
    verbose: bool = True,
) -> tuple[list[dict], pd.Series, StrategyMetrics]:
    """Run the mean-reversion backtest across the universe."""
    if config is None:
        config = MeanReversionConfig()

    # Fetch data
    if verbose:
        print("Fetching data...")

    spy_daily = fetch_daily("SPY", start="2010-01-01", end=end)
    vix_daily = fetch_daily("^VIX", start="2010-01-01", end=end)

    all_trades = []
    equity = config.initial_capital
    equity_history = {}

    for ticker in MEAN_REVERSION_UNIVERSE:
        if verbose:
            print(f"\nProcessing {ticker}...")
        try:
            daily = fetch_daily(ticker, start="2006-01-01", end=end)
        except Exception as e:
            print(f"  Skipping {ticker}: {e}")
            continue

        if len(daily) < 1400:  # Need ~5.5 years for 200 WMA
            print(f"  Skipping {ticker}: insufficient data ({len(daily)} days)")
            continue

        # Compute indicators on daily data
        close = daily["Close"]
        high = daily["High"]
        low = daily["Low"]
        vol = daily["Volume"]
        open_ = daily["Open"]

        # 200 WMA mapped to daily
        wma_200 = weekly_ma(close, config.wma_period, ma_type="sma")
        ema_20 = ema(close, 20)
        sma_200d = sma(close, 200)

        # Confirmation indicators
        rsi_2 = rsi(close, 2)
        rsi_14 = rsi(close, 14)

        # Weekly RSI
        weekly_close = close.resample("W-FRI").last().dropna()
        weekly_rsi_14 = rsi(weekly_close, 14).reindex(close.index, method="ffill")

        wr = williams_r(high, low, close, 14)
        vol_ratio = volume_ratio(vol, 50)
        hammer = is_hammer(open_, high, low, close)
        engulfing = is_bullish_engulfing(open_, close)

        # SPY regime
        spy_200d = sma(spy_daily["Close"], 200)

        # Align everything
        signals = pd.DataFrame(index=daily.index)
        signals["close"] = close
        signals["wma_200"] = wma_200
        signals["ema_20"] = ema_20
        signals["sma_200d"] = sma_200d
        signals["rsi_2"] = rsi_2
        signals["weekly_rsi"] = weekly_rsi_14
        signals["williams_r"] = wr
        signals["vol_ratio"] = vol_ratio
        signals["hammer"] = hammer
        signals["engulfing"] = engulfing

        # Align SPY and VIX
        signals["spy_close"] = spy_daily["Close"].reindex(signals.index, method="ffill")
        signals["spy_200d"] = spy_200d.reindex(signals.index, method="ffill")
        signals["vix"] = vix_daily["Close"].reindex(signals.index, method="ffill")

        signals = signals.dropna(subset=["wma_200", "spy_200d", "vix"])

        # Filter to backtest period
        signals = signals[start:end]

        if signals.empty:
            continue

        # Generate signals and simulate
        trades = _simulate_trades(signals, ticker, config)
        all_trades.extend(trades)

        if verbose and trades:
            wins = sum(1 for t in trades if t["pnl_pct"] > 0)
            print(f"  {ticker}: {len(trades)} trades, {wins}/{len(trades)} wins "
                  f"({wins/len(trades):.0%})")

    # Build equity curve from trades
    equity_curve = _build_equity_curve(all_trades, config, start, end)

    metrics = compute_metrics(all_trades, equity_curve, config.initial_capital)

    if verbose:
        print(f"\n{'='*60}")
        print("STRATEGY 1: MEAN-REVERSION 200 WMA BOUNCE")
        print(f"{'='*60}")
        print(f"Period: {start} to {end}")
        print(f"Universe: {', '.join(MEAN_REVERSION_UNIVERSE)}")
        print(f"Config: band={config.entry_band_pct:.0%}, "
              f"stop={config.stop_loss_pct:.0%}, "
              f"confirms={config.min_confirmations}")
        print(f"{'='*60}")
        print(metrics)
        print_trade_summary(all_trades)

    return all_trades, equity_curve, metrics


def _count_confirmations(row: pd.Series, config: MeanReversionConfig) -> int:
    """Count how many confirmation signals are active."""
    count = 0
    if row["rsi_2"] < config.rsi2_threshold:
        count += 1
    if row["weekly_rsi"] < config.weekly_rsi_threshold:
        count += 1
    if row["vol_ratio"] > config.volume_ratio_threshold:
        count += 1
    if row["williams_r"] < config.williams_r_threshold:
        count += 1
    if row["hammer"] or row["engulfing"]:
        count += 1
    return count


def _get_regime_sizing(row: pd.Series, config: MeanReversionConfig) -> float:
    """Return position size multiplier based on market regime."""
    if not config.use_regime_filter:
        return 1.0

    vix = row["vix"]
    spy_above_200 = row["spy_close"] > row["spy_200d"]

    if vix > config.vix_pause_threshold:
        return 0.0  # Paused
    elif spy_above_200 and vix < config.vix_reduce_threshold:
        return 1.0  # Full size
    elif spy_above_200:
        return 0.5  # Reduced
    elif vix < config.vix_reduce_threshold:
        return 0.25  # Selective
    else:
        return 0.0  # Paused


def _simulate_trades(
    signals: pd.DataFrame,
    ticker: str,
    config: MeanReversionConfig,
) -> list[dict]:
    """Simulate trades for a single stock."""
    trades = []
    in_trade = False
    entry_date = None
    entry_price = 0.0
    stop_price = 0.0
    trimmed = False

    for i in range(len(signals)):
        row = signals.iloc[i]
        date = signals.index[i]

        if not in_trade:
            # Check entry conditions
            wma = row["wma_200"]
            close = row["close"]

            if pd.isna(wma) or wma <= 0:
                continue

            distance_pct = (close - wma) / wma

            # Price within entry band of 200 WMA (at or below)
            if distance_pct > config.entry_band_pct:
                continue
            if distance_pct < -0.15:  # Safety: don't buy > 15% below (likely broken)
                continue

            # Check confirmations
            confirms = _count_confirmations(row, config)
            if confirms < config.min_confirmations:
                continue

            # Check regime
            sizing = _get_regime_sizing(row, config)
            if sizing <= 0:
                continue

            # ENTRY
            in_trade = True
            entry_date = date
            entry_price = close
            stop_price = wma * (1 - config.stop_loss_pct)
            trimmed = False

        else:
            # In a trade — check exits
            close = row["close"]
            days_held = (date - entry_date).days

            exit_reason = None

            # Stop-loss
            if close < stop_price:
                exit_reason = "stop_loss"

            # Time stop
            elif days_held >= config.time_stop_days:
                # Only time-stop if we haven't recovered above 200 WMA
                if close < row["wma_200"]:
                    exit_reason = "time_stop"

            # Profit exit: RSI(2) > 70 (mean-reversion complete)
            elif row["rsi_2"] > 70:
                exit_reason = "rsi_exit"

            # Also exit if close is well above 20 EMA (overextended bounce)
            elif close > row["ema_20"] * 1.05 and days_held > 5:
                exit_reason = "ema_target"

            if exit_reason:
                exit_price = close
                gross_pnl = (exit_price - entry_price) / entry_price
                net_pnl = gross_pnl - config.transaction_cost

                trades.append({
                    "ticker": ticker,
                    "entry_date": entry_date,
                    "exit_date": date,
                    "entry_price": entry_price,
                    "exit_price": exit_price,
                    "pnl_pct": net_pnl,
                    "exit_reason": exit_reason,
                    "days_held": days_held,
                })
                in_trade = False

    return trades


def _build_equity_curve(
    trades: list[dict],
    config: MeanReversionConfig,
    start: str,
    end: str,
) -> pd.Series:
    """Build a daily equity curve from trade list."""
    dates = pd.bdate_range(start=start, end=end)
    equity = pd.Series(config.initial_capital, index=dates, dtype=float)

    if not trades:
        return equity

    # Sort trades by entry date
    sorted_trades = sorted(trades, key=lambda t: t["entry_date"])

    capital = config.initial_capital
    for trade in sorted_trades:
        position_size = capital * config.max_position_pct
        dollar_pnl = position_size * trade["pnl_pct"]
        capital += dollar_pnl

        # Update equity from exit date forward
        exit_idx = equity.index.searchsorted(pd.Timestamp(trade["exit_date"]))
        if exit_idx < len(equity):
            equity.iloc[exit_idx:] = capital

    return equity


def parameter_sweep(verbose: bool = True) -> pd.DataFrame:
    """Run a parameter sweep over key strategy parameters."""
    results = []

    for band in [0.02, 0.03, 0.05]:
        for stop in [0.03, 0.05, 0.08]:
            for confirms in [1, 2, 3]:
                for regime in [True, False]:
                    cfg = MeanReversionConfig(
                        entry_band_pct=band,
                        stop_loss_pct=stop,
                        min_confirmations=confirms,
                        use_regime_filter=regime,
                    )
                    try:
                        trades, eq, metrics = run_backtest(cfg, verbose=False)
                        results.append({
                            "band": band,
                            "stop": stop,
                            "confirms": confirms,
                            "regime_filter": regime,
                            "trades": metrics.total_trades,
                            "win_rate": metrics.win_rate,
                            "sharpe": metrics.sharpe_ratio,
                            "cagr": metrics.cagr,
                            "max_dd": metrics.max_drawdown,
                            "profit_factor": metrics.profit_factor,
                            "calmar": metrics.calmar_ratio,
                        })
                    except Exception as e:
                        if verbose:
                            print(f"Error: band={band}, stop={stop}, confirms={confirms}: {e}")

    df = pd.DataFrame(results)
    if verbose and not df.empty:
        print("\n" + "="*80)
        print("PARAMETER SWEEP RESULTS (sorted by Sharpe)")
        print("="*80)
        print(df.sort_values("sharpe", ascending=False).to_string(index=False))
    return df


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--sweep", action="store_true", help="Run parameter sweep")
    parser.add_argument("--start", default="2012-01-01")
    parser.add_argument("--end", default="2026-03-25")
    args = parser.parse_args()

    if args.sweep:
        parameter_sweep()
    else:
        trades, equity, metrics = run_backtest(start=args.start, end=args.end)
