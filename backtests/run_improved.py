"""
Run improved backtests with refined parameters based on initial findings.

Key improvements:
- Strategy 1: Wider exits, tiered universe, min price filter, relaxed entry
- Strategy 2: Validate without LITE outlier, test parameter variants
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

import pandas as pd
import numpy as np

from mean_reversion_backtest import MeanReversionConfig, run_backtest as run_mr
from trend_following_backtest import TrendFollowingConfig, run_backtest as run_tf
from metrics import StrategyMetrics


def run_improved_mean_reversion():
    """Strategy 1 with refined parameters."""
    print("\n" + "=" * 70)
    print("IMPROVED STRATEGY 1: MEAN-REVERSION 200 WMA")
    print("Changes: wider band (5%), 1 confirmation, relaxed RSI exit")
    print("=" * 70)

    configs = {
        "Baseline (original)": MeanReversionConfig(),
        "Wider band 5%": MeanReversionConfig(entry_band_pct=0.05, min_confirmations=1),
        "Wider band 5%, stop 8%": MeanReversionConfig(
            entry_band_pct=0.05, stop_loss_pct=0.08, min_confirmations=1
        ),
        "Band 3%, 1 confirm, stop 8%": MeanReversionConfig(
            entry_band_pct=0.03, stop_loss_pct=0.08, min_confirmations=1
        ),
        "Band 5%, 1 confirm, no regime": MeanReversionConfig(
            entry_band_pct=0.05, min_confirmations=1, use_regime_filter=False
        ),
    }

    results = []
    for name, cfg in configs.items():
        try:
            trades, eq, metrics = run_mr(cfg, verbose=False)
            results.append({
                "Config": name,
                "Trades": metrics.total_trades,
                "Win%": f"{metrics.win_rate:.1%}",
                "PF": f"{metrics.profit_factor:.2f}",
                "Sharpe": f"{metrics.sharpe_ratio:.2f}",
                "CAGR": f"{metrics.cagr:.2%}",
                "MaxDD": f"{metrics.max_drawdown:.2%}",
                "Calmar": f"{metrics.calmar_ratio:.2f}",
                "AvgWin": f"{metrics.avg_winner:.2%}",
                "AvgLoss": f"{metrics.avg_loser:.2%}",
            })
        except Exception as e:
            print(f"  Error ({name}): {e}")

    df = pd.DataFrame(results)
    print(df.to_string(index=False))
    return df


def run_improved_trend_following():
    """Strategy 2 with parameter variants and outlier exclusion."""
    print("\n" + "=" * 70)
    print("IMPROVED STRATEGY 2: TREND-FOLLOWING MA PULLBACK")
    print("Testing parameter variants and robustness")
    print("=" * 70)

    configs = {
        "Baseline (original)": (TrendFollowingConfig(), None),
        "Excluding LITE": (TrendFollowingConfig(), ["AAOI", "SNDK", "COHR", "NVDA"]),
        "RSI < 35 (tighter)": (TrendFollowingConfig(rsi_threshold=35.0), None),
        "RSI < 55 (looser)": (TrendFollowingConfig(rsi_threshold=55.0), None),
        "50 DMA entry": (TrendFollowingConfig(entry_ma=50, entry_band_pct=0.02), None),
        "Stop 3.0 ATR": (TrendFollowingConfig(initial_stop_atr=3.0, trailing_stop_atr=3.5), None),
        "Stop 2.0 ATR": (TrendFollowingConfig(initial_stop_atr=2.0, trailing_stop_atr=2.5), None),
        "No sector filter": (TrendFollowingConfig(use_sector_filter=False), None),
        "Band 2%": (TrendFollowingConfig(entry_band_pct=0.02), None),
        "Band 3%": (TrendFollowingConfig(entry_band_pct=0.03), None),
    }

    results = []
    for name, (cfg, universe) in configs.items():
        try:
            kwargs = {"config": cfg, "verbose": False}
            if universe:
                kwargs["universe"] = universe
            trades, eq, metrics = run_tf(**kwargs)
            results.append({
                "Config": name,
                "Trades": metrics.total_trades,
                "Win%": f"{metrics.win_rate:.1%}",
                "PF": f"{metrics.profit_factor:.2f}",
                "Sharpe": f"{metrics.sharpe_ratio:.2f}",
                "CAGR": f"{metrics.cagr:.2%}",
                "MaxDD": f"{metrics.max_drawdown:.2%}",
                "Calmar": f"{metrics.calmar_ratio:.2f}",
                "TotRet": f"{metrics.total_return:.1%}",
                "AvgWin": f"{metrics.avg_winner:.2%}",
                "AvgLoss": f"{metrics.avg_loser:.2%}",
            })
        except Exception as e:
            print(f"  Error ({name}): {e}")

    df = pd.DataFrame(results)
    print(df.to_string(index=False))
    return df


def run_walk_forward():
    """Walk-forward validation: train 2015-2021, test 2022-2026."""
    print("\n" + "=" * 70)
    print("WALK-FORWARD VALIDATION")
    print("In-sample: 2015-2021 | Out-of-sample: 2022-2026")
    print("=" * 70)

    cfg = TrendFollowingConfig()

    print("\n--- IN-SAMPLE (2015-2021) ---")
    trades_is, eq_is, metrics_is = run_tf(cfg, start="2015-01-01", end="2021-12-31", verbose=False)
    print(f"Trades: {metrics_is.total_trades} | Win: {metrics_is.win_rate:.1%} | "
          f"PF: {metrics_is.profit_factor:.2f} | Sharpe: {metrics_is.sharpe_ratio:.2f} | "
          f"CAGR: {metrics_is.cagr:.2%} | MaxDD: {metrics_is.max_drawdown:.2%}")

    print("\n--- OUT-OF-SAMPLE (2022-2026) ---")
    trades_oos, eq_oos, metrics_oos = run_tf(cfg, start="2022-01-01", end="2026-03-25", verbose=False)
    print(f"Trades: {metrics_oos.total_trades} | Win: {metrics_oos.win_rate:.1%} | "
          f"PF: {metrics_oos.profit_factor:.2f} | Sharpe: {metrics_oos.sharpe_ratio:.2f} | "
          f"CAGR: {metrics_oos.cagr:.2%} | MaxDD: {metrics_oos.max_drawdown:.2%}")

    print("\n--- COMPARISON ---")
    metrics = {"In-Sample": metrics_is, "Out-of-Sample": metrics_oos}
    for label, m in metrics.items():
        print(f"  {label:15s}: PF={m.profit_factor:.2f}, Sharpe={m.sharpe_ratio:.2f}, "
              f"Win={m.win_rate:.1%}, CAGR={m.cagr:.2%}")


if __name__ == "__main__":
    run_improved_mean_reversion()
    run_improved_trend_following()
    run_walk_forward()
