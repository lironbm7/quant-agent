# quant-agent — Quantitative Swing Risk Analysis

Quantitative swing trading. Two strategies, both backtested and walk-forward validated.

## Structure
- `backtests/` — Backtest engines, indicators, metrics, parameter sweeps
- `research/` — Full literature reviews with citations (archival, 2000+ lines)
- `data/` — Cached parquet files from yfinance (gitignored)
- `.claude/skills/` — Skills for `/mean-reversion`, `/trend-following`, `/quant-analyze`
- `.claude/learnings/` — Cross-session notes on methodology and pitfalls

## Rules
- No lookahead bias. Walk-forward validation mandatory.
- Transaction costs: 0.1% round-trip on every backtest.
- Statistical significance: p < 0.05 for any claimed edge.
- Report: Sharpe, max DD, win rate, profit factor, Calmar for every variant.
- Mean-reversion: check ALL weekly MAs (40/100/150/200 WMA) per stock — use whichever the stock historically respects, not just 200 WMA.
- Trend-following: sector filter (SOXX/SMH) is NOT optional.

## Quant Research Basis

Every recommendation must cite statistical evidence. Core papers:

**Mean-Reversion:**
- Avramov, Kaplanski & Subrahmanyam (2021), Review of Financial Economics — MAD effect: 9% alpha, t-stats 4.29-6.04. Stronger on the long side.
- Poterba & Summers (1988), JFE — Negative autocorrelation at 2+ year horizons. 200 WMA sits in optimal reversion timeframe.
- Schmidhuber & Safari (2025), arXiv:2501.16772 — Reversion regime confirmed at 2-16 year horizons across 150+ years.
- Connors RSI(2) + 200 DMA filter: 81% win rate on SPY, 258 trades, 14% max DD (QuantifiedStrategies).
- Build Alpha (2022): Mean-reversion is HARMED by tight stops. Use wide stops or time-based exits.
- VIX > 20 improves mean-reversion odds: 66% reversion rate vs 57% in low-VIX (ScienceDirect).

**Trend-Following:**
- Moskowitz & Grinblatt (1999), J. Finance — Industry momentum explains most individual stock momentum. Sector filter is the primary signal.
- Jegadeesh & Titman (1993), J. Finance — 3-12 month winners continue. Foundation of momentum factor.
- Hurst, Ooi & Pedersen (2017), J. Portfolio Mgmt — 140 years of trend-following evidence, Sharpe ~0.4 net of costs.
- Han, Yang & Zhou (2013), JFQA — MA signals work BETTER on high-volatility stocks. Our semi/optics universe is ideal.
- Avramov et al. (2021) — 21-day/200-day MA distance predicts returns. This IS the pullback-to-20-DMA signal.
- Wilcox & Crittenden (2005, updated 2025) — Trend-following on stocks: Sharpe 1.24, 19.3% annual, survives OOS.
- Ali & Hirshleifer (2020), JFE — Shared analyst coverage drives momentum spillover. AAOI/COHR/LITE share analysts.

**Quality & Adjacent Anomalies:**
- Novy-Marx (2013), JFE — Gross profitability predicts returns even among large, liquid stocks. Add quality screen to mean-reversion: only buy names with gross profit/assets > sector median.
- Bernard & Thomas (1989, 1990) — PEAD: Post-earnings drift in direction of surprise. Day-2 to day-5 continuation entry is a compound signal when combined with MA support.
- Blitz, Huij & Martens (2011) — Residual momentum (after stripping market/sector beta) improves risk-adjusted momentum vs raw total-return momentum.
- Daniel & Moskowitz (2016), NBER WP 20439 — Momentum crashes cluster in high-vol post-decline states. When VIX elevated + SPY below 200 DMA, cut gross exposure.
- Gatev, Goetzmann & Rouwenhorst (2006) / Do & Faff (2010) — Pairs profitability has declined over time. Not a core strategy.

**Risk Management:**
- Kelly criterion: use quarter Kelly (15-20% per position). Full Kelly is too aggressive for swing.
- Risk of ruin: 2% risk per trade at 1% risk → ~0.0005% ruin probability.
- Mean-reversion stops: 5-8% below relevant WMA. Trend-following stops: 2-3 ATR trailing.
- Regime sets GROSS EXPOSURE, not name selection. VIX 25+ and SPY at 200 DMA = 30-50% gross.
- 3x ETFs (TQQQ/UPRO): only when SPY > 200 DMA AND VIX < 20. Path-dependence decay in high vol.
- Universe tiers: mega-cap quality (>$100B, wide stops, quality filter), liquid growth ($20-100B, sector-aligned), special-sits (<$20B, reduced size, catalyst required).

## Neighboring Repos (quant/ directory)

Reference these for patterns, data, and tools:

- **iran-oil-statarb** (`../iran-oil-statarb/`) — Rolling OLS regression, Brownian bridge interpolation, signal threshold filtering (0.5% → Sharpe 1.27). Key insight: R² of 1.1% can still yield Sharpe 1.27 with consistent small edge. Use `src/models/ols.py` for regression patterns, `src/config.py` for parameterization.
- **qlib** (`../qlib/`) — Microsoft's ML platform. Use `qlib/backtest/` for execution architecture, `qlib/backtest/signal.py` for signal abstraction, `scripts/data_collector/yahoo/` for bulk data collection patterns.
- **quant-trading** (`../quant-trading/`) — Backtested strategies: Bollinger Bands, RSI patterns, MACD, pair trading (Engle-Granger cointegration). Use for indicator implementations and backtest structure.
- **awesome-quant** (`../awesome-quant/`) — Library index. Key tools: vectorbt (fast backtesting), pyfolio (risk analytics), PyPortfolioOpt (portfolio optimization), ta (technical indicators).

## Backtest Results (2026-03-26)

**Strategy 2 (Trend-Following) — PRIMARY:**
- Full period (2015-2026): PF 3.43, Sharpe 0.56, CAGR 13.49%, MaxDD -11.41%
- Out-of-sample (2022-2026): PF 8.24, Sharpe 0.73, CAGR 27.41%, MaxDD -6.65%
- Excluding LITE outlier: PF 3.59, Sharpe 0.75, CAGR 9.64%

**Strategy 1 (Mean-Reversion) — SUPPLEMENTARY:**
- Best config: PF 1.63, Sharpe 0.60, CAGR 1.03%, MaxDD -3.50%
- Low CAGR is structural — WMA touches are rare (5% time in market)
