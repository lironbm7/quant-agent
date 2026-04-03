# Methodology & Pitfalls

## Critical Rules
1. Mean-reversion is HARMED by tight stops — use 5-8% below WMA or time-based (Build Alpha 2022)
2. Trend-following BENEFITS from trailing stops — 2.5-3 ATR (Wilcox 2005)
3. 20 DMA is optimal pullback level — 50 DMA: 32% win rate vs 44% (our backtest)
4. Sector momentum > individual stock signals (Moskowitz & Grinblatt 1999)
5. Check ALL weekly MAs per stock — META uses 100 WMA (84% bounce), MSFT uses 200 WMA
6. Walk-forward validation mandatory. In-sample means nothing alone.
7. Minimum price filter $5+ for historical backtests (split-adjusted noise below)

## Backtest Reference Numbers
- Strategy 2 baseline: PF 3.43, Sharpe 0.56, CAGR 13.49%
- Strategy 2 OOS: PF 8.24, Sharpe 0.73, CAGR 27.41%
- Strategy 2 ex-LITE: PF 3.59, Sharpe 0.75, CAGR 9.64%
- Strategy 1 best: PF 1.63, Sharpe 0.60, CAGR 1.03%

## Data Notes
- yfinance: split-adjusted. NVDA shows $0.27-0.55 for 2012 era.
- SNDK: only from ~Feb 2025 (re-IPO). CRWD: IPO 2019, limited history.
- VIX: use ^VIX ticker. Parquet requires pyarrow.
- yfinance MultiIndex columns on single-ticker download — flatten with get_level_values(0).
