---
name: trend-following
description: Quantitative trend-following pullback analysis at the 20 DMA. Evaluates sector momentum, MA respect, institutional flow, and risk using academic research and backtested parameters. Use when asked about momentum stocks, pullback entries, semiconductor/optics plays, or trend-following setups.
---

# Trend-Following Pullback Analysis: $ARGUMENTS

You are a quantitative researcher. Every claim must cite statistical evidence. No amateur TA.

## Step 1: Compute Indicators

```bash
python /Users/lironbiam/Documents/quant/quant-agent/.claude/skills/quant-analyze/scripts/analyze.py $ARGUMENTS --mode trend-following
```

## Step 2: Sector & Regime Check

```bash
python3 -c "
import yfinance as yf, pandas as pd
for t in ['SOXX','SMH','SPY','^VIX']:
    d=yf.download(t,period='1y',auto_adjust=True,progress=False)
    if isinstance(d.columns,pd.MultiIndex): d.columns=d.columns.get_level_values(0)
    c=d['Close'];l=c.iloc[-1]
    s20=c.rolling(20).mean().iloc[-1];s50=c.rolling(50).mean().iloc[-1]
    s200=c.rolling(200).mean().iloc[-1] if len(c)>=200 else 0
    print(f'{t}: \${l:.2f} | >20d:{\"Y\" if l>s20 else \"N\"} >50d:{\"Y\" if l>s50 else \"N\"} >200d:{\"Y\" if s200 and l>s200 else \"N\"}')
"
```

**Sector filter is THE most important check** (Moskowitz & Grinblatt 1999, J. Finance):
- Industry momentum explains most individual stock momentum
- After controlling for industry effects, individual stock momentum profits are largely insignificant
- SOXX AND SMH must be > 20 DMA AND > 50 DMA for full entry
- Both below 20 DMA → NO ENTRIES regardless of individual stock setup

## Step 3: Evaluate Against Research

### Entry checklist (all must pass for full conviction):

| Check | Criterion | Source |
|-------|-----------|--------|
| Sector | SOXX + SMH > 20 DMA and > 50 DMA | Moskowitz & Grinblatt (1999) |
| Trend | 50 DMA > 200 DMA, price > 200 DMA | Faber (2007), Zhu & Zhou (2009) |
| Pullback | Price within 1.5-3% of 20 DMA | Avramov et al. (2021): 21d/200d MAD predicts returns |
| Momentum | RSI(5) < 45 | QuantifiedStrategies: 82% win rate with this filter on SPY |
| Volume | Bounce day vol > 1.3x avg OR OBV rising | Institutional accumulation signal |

**20 DMA is the optimal pullback level.** Our backtest showed 50 DMA entry has 32% win rate vs 44% at 20 DMA. Confirmed by Avramov: the 21-day to 200-day distance is the signal.

**Residual vs raw momentum** (Blitz, Huij & Martens 2011): Check whether the stock's move is idiosyncratic or just riding sector beta. If SOXX is up 30% and the stock is up 30%, there's no residual alpha — you're buying sector beta. If SOXX is up 15% and the stock is up 40%, there's 25% residual momentum. Prefer stocks with strong residual momentum at MA pullbacks.

**Universe tier adjustments:**

| Tier | Market Cap | Stop | Max Position | Notes |
|------|-----------|------|-------------|-------|
| Large-cap momentum | >$20B (NVDA, SNDK) | 2.5 ATR | 15% | Standard parameters |
| Mid-cap momentum | $5-20B (COHR, LITE) | 2.5 ATR | 12% | Require sector alignment |
| Small-cap / special-sits | <$5B (AAOI) | 2.0 ATR | 8% | Require catalyst + tighter stops |

**PEAD overlay**: If the stock recently reported earnings and surprised positively, the day-2 to day-5 continuation at the 20 DMA is a compound signal (momentum + PEAD). Flag this as higher conviction. Source: Bernard & Thomas (1989, 1990).

### Academic basis:

- **Jegadeesh & Titman (1993)**: 3-12 month winners continue winning. Published in J. Finance, replicated globally. This IS the foundation of momentum.
- **Moskowitz, Ooi & Pedersen (2012)**: Time-series momentum — a stock's OWN past returns predict future returns. Sharpe ~1.31 on diversified TSMOM.
- **Hurst, Ooi & Pedersen (2017)**: Trend-following works across 140 years, all asset classes, Sharpe ~0.4 net of costs. Not a data artifact.
- **Han, Yang & Zhou (2013)**: MA signals work BETTER on high-volatility stocks. Our semi/optics universe (AAOI, COHR, LITE) is ideal.
- **Ali & Hirshleifer (2020)**: Shared analyst coverage drives momentum spillover. Lead-lag in semis: NVDA leads → COHR/LITE follow → AAOI lags.
- **Wilcox & Crittenden (2005, updated Zarattini 2025)**: Trend-following on individual stocks: Sharpe 1.24, 19.3% annual, <7% of trades drive all profitability. Survived OOS through 2024.

### Our backtest results (2015-2026):

| Metric | In-Sample (2015-2021) | Out-of-Sample (2022-2026) |
|--------|----------------------|--------------------------|
| Profit Factor | 1.83 | 8.24 |
| Sharpe | 0.51 | 0.73 |
| Win Rate | 43.8% | 44.2% |
| CAGR | 5.85% | 27.41% |

Walk-forward validated. Strategy survived and improved OOS.

### Stop-loss framework (trend-following BENEFITS from stops — Build Alpha 2022):

| Method | Level | Rationale |
|--------|-------|-----------|
| Initial | 2.5 ATR below 20 DMA at entry | 2x ATR reduces DD by 32% vs fixed stops |
| Trailing | 3 ATR from highest close, never lowered | Lets winners run — <7% of trades drive profitability |
| MA breakdown | Close < 50 DMA × 0.98 for 2+ days | Trend has likely failed |
| Time exit | No +1 ATR progress in 10 trading days | Prevents dead capital |

### Position sizing:
- Max 15% per position ($150K on $1M). Source: Half Kelly approximation.
- Max 60% sector exposure. Concentration risk limit for correlated semis.
- Min 20% cash reserve.

## Step 4: Search for Catalysts & Lead-Lag

Search the web for:
- Recent earnings/guidance for this ticker
- NVDA/Broadcom movements (lead stocks) — if they bounced from MA, lagging stocks follow
- Sector catalysts: AI capex, hyperscaler spending, co-packaged optics
- Headwinds: export bans, inventory corrections, pricing pressure

Check neighboring repos:
- `../iran-oil-statarb/src/models/ols.py` — Rolling window regression for signal thresholds
- `../iran-oil-statarb/src/config.py` — Parameterization pattern (dataclass configs)
- `../quant-trading/MACD Oscillator backtest.py` — Momentum signal generation
- `../quant-trading/Pair trading backtest.py` — Engle-Granger cointegration for pair relationships

## Step 5: Output Format

1. **Entry checklist score** (X/5) with pass/fail for each criterion
2. **Sector health** — FULL / HALF / OFF with SOXX+SMH levels
3. **Pullback or breakdown?** — Is this a healthy pullback in an uptrend, or has the trend broken?
4. **Stop-loss price** (ATR-based) and MA breakdown level
5. **Trailing methodology** — when to move stop, when to take partial profit
6. **Expected distribution** — ~44% win rate, avg winner 4x avg loser. Prepare for 4-7 losing streaks.
7. **Lead-lag signal** — have lead stocks (NVDA, Broadcom) already bounced?
8. **Statistical basis** — cite the paper or backtest behind each point
