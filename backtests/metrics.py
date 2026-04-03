"""Performance metrics for strategy evaluation."""

import pandas as pd
import numpy as np
from dataclasses import dataclass


@dataclass
class StrategyMetrics:
    total_trades: int
    win_rate: float
    avg_winner: float
    avg_loser: float
    profit_factor: float
    sharpe_ratio: float
    cagr: float
    max_drawdown: float
    calmar_ratio: float
    avg_holding_days: float
    time_in_market: float
    total_return: float

    def __str__(self) -> str:
        return (
            f"Trades: {self.total_trades}\n"
            f"Win Rate: {self.win_rate:.1%}\n"
            f"Avg Winner: {self.avg_winner:.2%} | Avg Loser: {self.avg_loser:.2%}\n"
            f"Profit Factor: {self.profit_factor:.2f}\n"
            f"Sharpe Ratio: {self.sharpe_ratio:.2f}\n"
            f"CAGR: {self.cagr:.2%}\n"
            f"Max Drawdown: {self.max_drawdown:.2%}\n"
            f"Calmar Ratio: {self.calmar_ratio:.2f}\n"
            f"Avg Holding Days: {self.avg_holding_days:.1f}\n"
            f"Time in Market: {self.time_in_market:.1%}\n"
            f"Total Return: {self.total_return:.2%}"
        )


def compute_metrics(
    trades: list[dict],
    equity_curve: pd.Series,
    initial_capital: float = 1_000_000,
) -> StrategyMetrics:
    """Compute comprehensive strategy metrics from trade list and equity curve.

    Args:
        trades: List of dicts with keys: entry_date, exit_date, entry_price, exit_price, pnl_pct
        equity_curve: Daily portfolio value series.
        initial_capital: Starting capital.
    """
    if not trades:
        return StrategyMetrics(
            total_trades=0, win_rate=0, avg_winner=0, avg_loser=0,
            profit_factor=0, sharpe_ratio=0, cagr=0, max_drawdown=0,
            calmar_ratio=0, avg_holding_days=0, time_in_market=0, total_return=0,
        )

    pnls = [t["pnl_pct"] for t in trades]
    winners = [p for p in pnls if p > 0]
    losers = [p for p in pnls if p <= 0]

    win_rate = len(winners) / len(pnls) if pnls else 0
    avg_winner = np.mean(winners) if winners else 0
    avg_loser = np.mean(losers) if losers else 0

    gross_profit = sum(winners) if winners else 0
    gross_loss = abs(sum(losers)) if losers else 1e-10
    profit_factor = gross_profit / gross_loss if gross_loss > 0 else float("inf")

    # Equity curve metrics
    returns = equity_curve.pct_change().dropna()
    sharpe = returns.mean() / returns.std() * np.sqrt(252) if returns.std() > 0 else 0

    years = (equity_curve.index[-1] - equity_curve.index[0]).days / 365.25
    total_return = (equity_curve.iloc[-1] / equity_curve.iloc[0]) - 1
    cagr = (1 + total_return) ** (1 / years) - 1 if years > 0 else 0

    cum_max = equity_curve.cummax()
    drawdown = (equity_curve - cum_max) / cum_max
    max_dd = drawdown.min()

    calmar = cagr / abs(max_dd) if abs(max_dd) > 0 else 0

    # Holding period
    holding_days = []
    for t in trades:
        delta = (pd.Timestamp(t["exit_date"]) - pd.Timestamp(t["entry_date"])).days
        holding_days.append(delta)
    avg_holding = np.mean(holding_days) if holding_days else 0

    # Time in market
    days_in = sum(holding_days)
    total_days = (equity_curve.index[-1] - equity_curve.index[0]).days
    time_in_market = days_in / total_days if total_days > 0 else 0

    return StrategyMetrics(
        total_trades=len(pnls),
        win_rate=win_rate,
        avg_winner=avg_winner,
        avg_loser=avg_loser,
        profit_factor=profit_factor,
        sharpe_ratio=sharpe,
        cagr=cagr,
        max_drawdown=max_dd,
        calmar_ratio=calmar,
        avg_holding_days=avg_holding,
        time_in_market=time_in_market,
        total_return=total_return,
    )


def print_trade_summary(trades: list[dict]) -> None:
    """Print a summary table of all trades."""
    if not trades:
        print("No trades.")
        return
    df = pd.DataFrame(trades)
    print(f"\n{'='*80}")
    print(f"{'TRADE LOG':^80}")
    print(f"{'='*80}")
    for _, row in df.iterrows():
        pnl = row["pnl_pct"]
        symbol = f"  {'+' if pnl > 0 else ''}{pnl:.2%}"
        print(f"{row.get('ticker', 'N/A'):8s} | {str(row['entry_date'])[:10]} -> {str(row['exit_date'])[:10]} | "
              f"Entry: ${row['entry_price']:.2f} Exit: ${row['exit_price']:.2f} | P&L: {symbol}")
    print(f"{'='*80}")
