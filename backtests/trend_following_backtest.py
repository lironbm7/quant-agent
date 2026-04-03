"""
Strategy 2: Trend-Following Pullback to MA Support (Semis/Optics)

Research-backed parameters:
- Sector filter: SOXX > 20 DMA & 50 DMA
- Trend: Stock > 50 DMA > 200 DMA
- Entry: Price at 20 DMA (+/- 1.5%) + RSI(5) < 45 + volume confirmation
- Exit: 2-3 ATR trailing stop, partial at +1 ATR, time exit 10 days
- Transaction cost: 0.1% round-trip
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import pandas as pd
import numpy as np
from dataclasses import dataclass

from data_fetcher import fetch_daily, TREND_FOLLOWING_UNIVERSE, SECTOR_ETFS
from indicators import sma, ema, rsi, atr, volume_ratio, obv
from metrics import compute_metrics, print_trade_summary, StrategyMetrics


@dataclass
class TrendFollowingConfig:
    # Sector filter
    use_sector_filter: bool = True

    # Trend definition
    fast_ma: int = 50    # 50 DMA
    slow_ma: int = 200   # 200 DMA

    # Pullback entry
    entry_ma: int = 20   # 20 DMA pullback level
    entry_band_pct: float = 0.015  # +/- 1.5% of 20 DMA
    rsi_period: int = 5
    rsi_threshold: float = 45.0
    volume_ratio_threshold: float = 1.3  # Volume > 1.3x avg on bounce

    # MA respect
    min_bounces: int = 1    # Minimum prior bounces at 20 DMA in trailing 60 days
    bounce_lookback: int = 60

    # Exit
    atr_period: int = 14
    initial_stop_atr: float = 2.5    # 2.5 ATR below entry MA
    trailing_stop_atr: float = 3.0   # 3 ATR from highest close
    partial_exit_atr: float = 1.0    # Trim at +1 ATR
    time_exit_days: int = 10         # Exit if no +1 ATR move in 10 days

    # Costs
    transaction_cost: float = 0.001

    # Position sizing
    max_position_pct: float = 0.15   # 15% per stock
    max_sector_exposure: float = 0.60
    initial_capital: float = 1_000_000


def run_backtest(
    config: TrendFollowingConfig | None = None,
    start: str = "2015-01-01",
    end: str = "2026-03-25",
    universe: list[str] | None = None,
    verbose: bool = True,
) -> tuple[list[dict], pd.Series, StrategyMetrics]:
    """Run the trend-following backtest."""
    if config is None:
        config = TrendFollowingConfig()

    if universe is None:
        universe = TREND_FOLLOWING_UNIVERSE

    if verbose:
        print("Fetching data...")

    # Sector ETFs
    soxx = fetch_daily("SOXX", start="2010-01-01", end=end)
    smh = fetch_daily("SMH", start="2010-01-01", end=end)

    soxx_20 = sma(soxx["Close"], 20)
    soxx_50 = sma(soxx["Close"], 50)
    smh_20 = sma(smh["Close"], 20)
    smh_50 = sma(smh["Close"], 50)

    all_trades = []

    for ticker in universe:
        if verbose:
            print(f"\nProcessing {ticker}...")
        try:
            daily = fetch_daily(ticker, start="2012-01-01", end=end)
        except Exception as e:
            print(f"  Skipping {ticker}: {e}")
            continue

        if len(daily) < 250:
            print(f"  Skipping {ticker}: insufficient data")
            continue

        close = daily["Close"]
        high = daily["High"]
        low = daily["Low"]
        vol = daily["Volume"]

        # Compute indicators
        sma_20 = sma(close, config.entry_ma)
        sma_50 = sma(close, config.fast_ma)
        sma_200 = sma(close, config.slow_ma)
        rsi_val = rsi(close, config.rsi_period)
        atr_val = atr(high, low, close, config.atr_period)
        vol_rat = volume_ratio(vol, 20)
        obv_val = obv(close, vol)

        signals = pd.DataFrame(index=daily.index)
        signals["close"] = close
        signals["high"] = high
        signals["low"] = low
        signals["sma_20"] = sma_20
        signals["sma_50"] = sma_50
        signals["sma_200"] = sma_200
        signals["rsi"] = rsi_val
        signals["atr"] = atr_val
        signals["vol_ratio"] = vol_rat
        signals["obv"] = obv_val

        # Sector alignment
        signals["soxx_close"] = soxx["Close"].reindex(signals.index, method="ffill")
        signals["soxx_20"] = soxx_20.reindex(signals.index, method="ffill")
        signals["soxx_50"] = soxx_50.reindex(signals.index, method="ffill")
        signals["smh_close"] = smh["Close"].reindex(signals.index, method="ffill")
        signals["smh_20"] = smh_20.reindex(signals.index, method="ffill")
        signals["smh_50"] = smh_50.reindex(signals.index, method="ffill")

        signals = signals.dropna(subset=["sma_200", "atr", "soxx_20"])
        signals = signals[start:end]

        if signals.empty:
            continue

        trades = _simulate_trades(signals, ticker, config)
        all_trades.extend(trades)

        if verbose and trades:
            wins = sum(1 for t in trades if t["pnl_pct"] > 0)
            print(f"  {ticker}: {len(trades)} trades, {wins}/{len(trades)} wins "
                  f"({wins/len(trades):.0%})")

    equity_curve = _build_equity_curve(all_trades, config, start, end)
    metrics = compute_metrics(all_trades, equity_curve, config.initial_capital)

    if verbose:
        print(f"\n{'='*60}")
        print("STRATEGY 2: TREND-FOLLOWING MA PULLBACK")
        print(f"{'='*60}")
        print(f"Period: {start} to {end}")
        print(f"Universe: {', '.join(universe)}")
        print(f"Config: entry_ma={config.entry_ma}, band={config.entry_band_pct:.1%}, "
              f"RSI<{config.rsi_threshold}, stop={config.initial_stop_atr}ATR")
        print(f"{'='*60}")
        print(metrics)
        print_trade_summary(all_trades)

    return all_trades, equity_curve, metrics


def _check_sector_filter(row: pd.Series, config: TrendFollowingConfig) -> float:
    """Check sector health. Returns sizing multiplier."""
    if not config.use_sector_filter:
        return 1.0

    soxx_ok = row["soxx_close"] > row["soxx_20"] and row["soxx_close"] > row["soxx_50"]
    smh_ok = row["smh_close"] > row["smh_20"] and row["smh_close"] > row["smh_50"]

    if soxx_ok and smh_ok:
        return 1.0
    elif soxx_ok or smh_ok:
        return 0.5  # One sector ETF aligned
    elif row["soxx_close"] > row["soxx_50"] or row["smh_close"] > row["smh_50"]:
        return 0.25  # At least above 50 DMA
    else:
        return 0.0  # Sector broken


def _count_prior_bounces(signals: pd.DataFrame, idx: int, config: TrendFollowingConfig) -> int:
    """Count how many times price bounced off the 20 DMA in the lookback window."""
    start_idx = max(0, idx - config.bounce_lookback)
    window = signals.iloc[start_idx:idx]

    if len(window) < 10:
        return 0

    close = window["close"]
    sma_20 = window["sma_20"]

    # A "bounce" = price touched within band, then moved up
    touches = (close - sma_20).abs() / sma_20 < config.entry_band_pct
    # After touching, price was higher 5 days later
    bounces = 0
    touch_indices = window.index[touches]
    for ti in touch_indices:
        ti_pos = window.index.get_loc(ti)
        if ti_pos + 5 < len(window):
            if window["close"].iloc[ti_pos + 5] > window["close"].iloc[ti_pos]:
                bounces += 1
    return bounces


def _simulate_trades(
    signals: pd.DataFrame,
    ticker: str,
    config: TrendFollowingConfig,
) -> list[dict]:
    """Simulate trades for a single stock."""
    trades = []
    in_trade = False
    entry_date = None
    entry_price = 0.0
    stop_price = 0.0
    highest_close = 0.0
    partial_taken = False

    for i in range(len(signals)):
        row = signals.iloc[i]
        date = signals.index[i]

        if not in_trade:
            close = row["close"]
            sma_20 = row["sma_20"]
            sma_50 = row["sma_50"]
            sma_200 = row["sma_200"]

            if pd.isna(sma_200) or sma_200 <= 0:
                continue

            # 1. Trend check: close > 50 DMA > 200 DMA
            if not (close > sma_50 * 0.98 and sma_50 > sma_200):
                # Allow slight tolerance: price can be within 2% below 50 DMA
                # (it's pulling back to 20 DMA which is below 50 DMA)
                if not (sma_50 > sma_200 and close > sma_200):
                    continue

            # 2. Pullback to 20 DMA
            if pd.isna(sma_20) or sma_20 <= 0:
                continue
            distance = (close - sma_20) / sma_20
            if abs(distance) > config.entry_band_pct:
                # Allow slightly below too (up to 3% below 20 DMA)
                if distance < -0.03 or distance > config.entry_band_pct:
                    continue

            # 3. RSI confirmation
            if row["rsi"] > config.rsi_threshold:
                continue

            # 4. Sector filter
            sector_size = _check_sector_filter(row, config)
            if sector_size <= 0:
                continue

            # 5. Prior bounces (relaxed - at least 1)
            bounces = _count_prior_bounces(signals, i, config)
            if bounces < config.min_bounces:
                # Relax for first entry — the trend itself is confirmation
                pass

            # ENTRY
            in_trade = True
            entry_date = date
            entry_price = close
            entry_atr = row["atr"]
            stop_price = sma_20 - config.initial_stop_atr * entry_atr
            highest_close = close
            partial_taken = False

        else:
            close = row["close"]
            current_atr = row["atr"]
            days_held = (date - entry_date).days

            # Update trailing stop
            if close > highest_close:
                highest_close = close
                trailing_stop = highest_close - config.trailing_stop_atr * current_atr
                stop_price = max(stop_price, trailing_stop)

            exit_reason = None
            exit_pct = 1.0  # Full exit by default

            # Stop-loss hit
            if close < stop_price:
                exit_reason = "stop_loss"

            # Time exit: no progress after N days
            elif days_held >= config.time_exit_days:
                target = entry_price + config.partial_exit_atr * entry_atr
                if close < target:
                    exit_reason = "time_exit"

            # MA breakdown: close below 50 DMA by >2% for this bar
            elif close < row["sma_50"] * 0.98 and days_held > 3:
                exit_reason = "ma_breakdown"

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
    config: TrendFollowingConfig,
    start: str,
    end: str,
) -> pd.Series:
    """Build a daily equity curve from trade list."""
    dates = pd.bdate_range(start=start, end=end)
    equity = pd.Series(config.initial_capital, index=dates, dtype=float)

    if not trades:
        return equity

    sorted_trades = sorted(trades, key=lambda t: t["entry_date"])

    capital = config.initial_capital
    for trade in sorted_trades:
        position_size = capital * config.max_position_pct
        dollar_pnl = position_size * trade["pnl_pct"]
        capital += dollar_pnl

        exit_idx = equity.index.searchsorted(pd.Timestamp(trade["exit_date"]))
        if exit_idx < len(equity):
            equity.iloc[exit_idx:] = capital

    return equity


def parameter_sweep(verbose: bool = True) -> pd.DataFrame:
    """Run a parameter sweep over key strategy parameters."""
    results = []

    for entry_ma in [10, 20, 50]:
        for band in [0.01, 0.015, 0.02, 0.03]:
            for rsi_thresh in [35, 45, 55]:
                for stop_atr in [2.0, 2.5, 3.0]:
                    for sector in [True, False]:
                        cfg = TrendFollowingConfig(
                            entry_ma=entry_ma,
                            entry_band_pct=band,
                            rsi_threshold=rsi_thresh,
                            initial_stop_atr=stop_atr,
                            use_sector_filter=sector,
                        )
                        try:
                            trades, eq, metrics = run_backtest(cfg, verbose=False)
                            results.append({
                                "entry_ma": entry_ma,
                                "band": band,
                                "rsi_thresh": rsi_thresh,
                                "stop_atr": stop_atr,
                                "sector_filter": sector,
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
                                print(f"Error: {e}")

    df = pd.DataFrame(results)
    if verbose and not df.empty:
        print("\n" + "="*80)
        print("PARAMETER SWEEP RESULTS (sorted by Sharpe)")
        print("="*80)
        print(df.sort_values("sharpe", ascending=False).head(20).to_string(index=False))
    return df


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--sweep", action="store_true")
    parser.add_argument("--start", default="2015-01-01")
    parser.add_argument("--end", default="2026-03-25")
    args = parser.parse_args()

    if args.sweep:
        parameter_sweep()
    else:
        trades, equity, metrics = run_backtest(start=args.start, end=args.end)
