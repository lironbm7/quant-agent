# Trend-Following Pullback to Moving Average Support: Comprehensive Research

**Date:** 2026-03-26
**Scope:** Strategy 2 — Institutional Momentum in Semis/Optics
**Universe:** AAOI, COHR, LITE, SNDK, NVDA + dynamic additions in semiconductor/optics
**Portfolio:** $1M swing trading, 2-60 day holding period

---

## Table of Contents

1. [Academic Foundations: Momentum as a Factor](#1-academic-foundations-momentum-as-a-factor)
2. [Moving Averages as Statistical Signals](#2-moving-averages-as-statistical-signals)
3. [Pullback-to-MA Strategies: Quantitative Evidence](#3-pullback-to-ma-strategies-quantitative-evidence)
4. [Which MA is Most Statistically Significant as Support?](#4-which-ma-is-most-statistically-significant-as-support)
5. [Quantifying "MA Respect"](#5-quantifying-ma-respect)
6. [Volume and Bounce Probability](#6-volume-and-bounce-probability)
7. [Institutional Accumulation Detection](#7-institutional-accumulation-detection)
8. [Sector Momentum Spillover Effects](#8-sector-momentum-spillover-effects)
9. [Optimal Stop-Loss and Exit Methodology](#9-optimal-stop-loss-and-exit-methodology)
10. [Position Sizing: Kelly Criterion](#10-position-sizing-kelly-criterion)
11. [Characteristics of Opto/Memory Stocks](#11-characteristics-of-optomemory-stocks)
12. [Synthesized Strategy Parameters](#12-synthesized-strategy-parameters)
13. [Risks and Limitations](#13-risks-and-limitations)
14. [References](#14-references)

---

## 1. Academic Foundations: Momentum as a Factor

### 1.1 Jegadeesh & Titman (1993) — The Seminal Momentum Paper

**Source:** "Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency," *The Journal of Finance*, 48(1), 65-91.
**URL:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1993.tb04702.x

**Key Findings:**
- Strategies that buy past winners and sell past losers generate significant positive returns over 3- to 12-month holding periods
- Tested all combinations of 3-, 6-, 9-, and 12-month formation and holding periods; all produced significant positive returns
- The 6-month formation / 6-month holding combination became the canonical momentum strategy
- Part of the abnormal returns generated in the first year dissipates in the following two years (partial reversal at 12-18 months)
- **Sample:** NYSE/AMEX stocks, 1965-1989

**Relevance to our strategy:** Establishes the foundational evidence that recent winners continue to outperform. Our pullback strategy exploits this by buying momentum stocks (recent winners) at temporary support levels, expecting continuation.

**Methodology quality:** Very high. Published in top-tier journal, replicated globally thousands of times. One of the most cited papers in empirical finance.

### 1.2 Moskowitz, Ooi & Pedersen (2012) — Time Series Momentum

**Source:** "Time Series Momentum," *Journal of Financial Economics*, 104(2), 228-250.
**URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2089463

**Key Findings:**
- Documents "time series momentum" — a security's OWN past returns predict its future returns (not just cross-sectional ranking)
- Significant positive predictability for 1-12 month horizons, partially reversing over longer horizons
- Tested on 58 liquid instruments across equity indices, currencies, commodities, and sovereign bonds over 25+ years
- A diversified TSMOM portfolio delivers substantial abnormal returns with little exposure to standard factors
- **Performance:** Annualized return ~20.7%, Sharpe ratio ~1.31, max drawdown ~33.87% (1965-2009, per Quantpedia)
- Performs best during extreme markets (both up and down)

**Relevance:** Our strategy is fundamentally a time-series momentum approach — we buy a stock that has been trending up (its own past returns are positive) when it pulls back to support. The academic evidence says this stock's own past positive returns predict future positive returns for up to 12 months.

**Methodology quality:** Very high. Published in JFE, authored by leading factor researchers. Data extended by AQR.

### 1.3 Asness, Moskowitz & Pedersen (2013) — Value and Momentum Everywhere

**Source:** "Value and Momentum Everywhere," *The Journal of Finance*, 68, 929-985.
**URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2174501

**Key Findings:**
- Consistent momentum premia across eight diverse markets and asset classes
- Value and momentum are negatively correlated with each other, both within and across asset classes (natural hedge)
- Strong common factor structure among returns — a global momentum factor exists
- Global funding liquidity risk is a partial source of momentum patterns

**Relevance:** Momentum is not a data-mined anomaly confined to US equities — it is a pervasive, global phenomenon across asset classes, increasing our confidence that the underlying signal is real.

### 1.4 Hurst, Ooi & Pedersen (2017) — A Century of Evidence on Trend Following

**Source:** "A Century of Evidence on Trend-Following Investing," *The Journal of Portfolio Management*, 44(1), 15-29.
**URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2993026

**Key Findings:**
- Extended trend-following evidence back to 1880 using a novel historical dataset
- Applied TSMOM to 67 global markets: commodities, equity indices, bonds, currencies
- **Average Sharpe ratio of approximately 0.4 net of transaction costs** across the full century
- Delivered positive average returns in each decade since 1880
- Low correlations to traditional asset classes
- Performed well in 8 out of 10 of the largest crisis periods over the century
- Lookback horizons of 1, 3, and 12 months all produced positive results

**Relevance:** Trend-following has worked for over 140 years. This is not a recent anomaly or data-mined artifact. The persistence across completely different market regimes (pre-computer, post-computer, pre-quant, post-quant) is remarkable evidence of a real, likely behavioral, market inefficiency.

### 1.5 Moskowitz & Grinblatt (1999) — Industry Momentum

**Source:** "Do Industries Explain Momentum?" *The Journal of Finance*, 54(4), 1249-1290.
**URL:** https://onlinelibrary.wiley.com/doi/abs/10.1111/0022-1082.00146

**Key Findings:**
- Strong and prevalent momentum effect in industry components of stock returns
- **Industry momentum accounts for much of the individual stock momentum anomaly**
- After controlling for industry momentum, individual stock momentum profits are significantly weaker and largely statistically insignificant
- Industry portfolios exhibit significant momentum even after controlling for size, book-to-market, individual stock momentum, cross-sectional dispersion, and microstructure effects
- **Sample:** NYSE, AMEX, NASDAQ; July 1963 - July 1995

**Critical relevance:** This is perhaps the single most important paper for our strategy. It says that when semiconductors/optics as a SECTOR have momentum, individual stocks within that sector will tend to follow. Conversely, if sector momentum dies, individual stock momentum signals become much weaker. **This means our sector filter (SOXX/SMH trending up) is not optional — it is the primary signal.**

---

## 2. Moving Averages as Statistical Signals

### 2.1 Brock, Lakonishok & LeBaron (1992) — The Foundation

**Source:** "Simple Technical Trading Rules and the Stochastic Properties of Stock Returns," *The Journal of Finance*, 47(5), 1731-1764.
**URL:** https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1992.tb04681.x

**Key Findings:**
- Tested moving average and trading range break rules on the DJIA from 1897-1986
- **All 26 technical trading rules tested beat the benchmark — every single one**
- Results are not consistent with four null models: random walk, AR(1), GARCH-M, Exponential GARCH
- Bootstrap techniques confirm the statistical significance

**Methodology quality:** Very high. Seminal paper, published in the Journal of Finance, rigorous methodology with bootstrap validation. However, sample ends in 1986 — pre-decimalization, pre-electronic trading, pre-HFT.

**Limitation:** Subsequent research has shown some erosion of MA signal profitability post-2000 as markets became faster and more efficient (see QuantifiedStrategies note below).

### 2.2 Lo, Mamaysky & Wang (2000) — Foundations of Technical Analysis

**Source:** "Foundations of Technical Analysis: Computational Algorithms, Statistical Inference, and Empirical Implementation," *The Journal of Finance*, 55(4), 1705-1765.
**URL:** https://onlinelibrary.wiley.com/doi/abs/10.1111/0022-1082.00265

**Key Findings:**
- Used nonparametric kernel regression to systematically identify technical patterns in US stocks (1962-1996)
- **Certain nonlinear price patterns carry statistically significant predictive power when identified over short histories**
- Technical analysis can be improved by using automated algorithms rather than subjective pattern recognition

**Relevance:** Validates that price patterns around moving averages contain real information, not just noise. The key is systematic identification, not discretionary interpretation.

### 2.3 Zhu & Zhou (2009) — Moving Average Timing from an Asset Allocation Perspective

**Source:** "Technical analysis: An asset allocation perspective on the use of moving averages," *Journal of Financial Economics*, 92(3), 519-544.
**URL:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X09000361

**Key Findings:**
- Moving average trading rules add value to fixed-proportion allocation rules when returns are predictable
- MA rules are robust to model specification — they outperform model-based optimal strategies when the true data-generating process is uncertain
- Under uncertainty about predictability (likely in practice), MA + fixed allocation outperforms the theoretical optimal learning rule

**Relevance:** Provides theoretical and empirical justification for using MAs as part of a systematic strategy. Even if the MA is not "perfectly optimal," it is robust under model uncertainty — a critical property for real trading.

### 2.4 Avramov, Kaplanski & Subrahmanyam (2021) — Moving Average Distance

**Source:** "Moving Average Distance as a Predictor of Equity Returns," *Review of Financial Economics*, 39(2), 127-145.
**URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3111334

**Key Findings:**
- The distance between 21-day and 200-day moving averages (MAD) predicts future equity returns cross-sectionally
- **Annualized value-weighted alphas from hedge portfolios: ~9%**
- Predictability goes beyond momentum, 52-week highs, profitability, and other prominent anomalies
- MAD-based payoffs survive reasonable institutional transaction costs
- **Stronger on the long side relative to the short counterpart**
- Behavioral explanation: investors anchor to long-run moving averages
- **Sample:** July 1977 - December 2018

**Critical relevance:** This directly validates our core signal. When a stock's price is above its 200 DMA (uptrend) but has pulled back toward its 21 DMA (the "distance" compresses), the subsequent returns are predictable. This is the academic version of "buying a pullback to the 20 DMA during an uptrend."

### 2.5 Han, Yang & Zhou (2013) — Cross-Sectional Profitability of Technical Analysis

**Source:** "A New Anomaly: The Cross-Sectional Profitability of Technical Analysis," *Journal of Financial and Quantitative Analysis*.
**URL:** https://www.researchgate.net/publication/255724859_Trend_Factor_A_New_Determinant_of_Cross-Section_Stock_Returns

**Key Findings:**
- Moving average ratios can generate substantial alphas in the cross-section of stock returns
- A "trend factor" based on MA ratios is a new determinant of cross-section returns, distinct from momentum
- **The strategy works best on high-volatility portfolios** — applying MA technical analysis to high-volatility stocks generates performance superior to low-volatility stocks
- Delivers high abnormal returns relative to CAPM and Fama-French three-factor models

**Critical relevance:** Our universe (AAOI, COHR, LITE, SNDK) consists of high-volatility semiconductor/optics stocks. According to this research, MA-based signals are MORE effective on exactly this type of stock, not less.

---

## 3. Pullback-to-MA Strategies: Quantitative Evidence

### 3.1 SPY Pullback Strategy (QuantifiedStrategies.com)

**Source:** https://www.quantifiedstrategies.com/pullback-trading-strategy/

**Strategy Rules:**
1. Close > 200 DMA (uptrend filter)
2. Close < 20 DMA (pullback to short-term support)
3. 5-day RSI < 45 (oversold confirmation)
4. Enter at close
5. Exit when 5-day RSI > 65

**Backtest Results (SPY, 1993-2021):**
| Metric | Value |
|--------|-------|
| CAGR | 8.3% |
| Max Drawdown | 30% |
| Win Rate | **82%** |
| Risk-Adjusted Return | 27% |
| Time in Market | **30%** |
| Average Winner | 1.9% |
| Average Loser | -2.3% |

**Key insight:** The strategy underperforms buy-and-hold on raw CAGR (8.3% vs 10.5%) BUT achieves 82% win rate and is only in the market 30% of the time. The risk-adjusted return of 27% (CAGR / time in market) is far superior.

**Confirmation value:** Waiting for RSI confirmation on a pullback to the 20 DMA increased P/L by ~300% vs blindly buying when price touches the 20 DMA (per separate QuantifiedStrategies analysis on 8-period EMA).

### 3.2 EMA Pullback Strategies (QuantifiedStrategies.com)

**Source:** https://www.quantifiedstrategies.com/exponential-moving-average-trading-strategy/

**Results on SPY:**
| Strategy | Best EMA | Annual Return | Max Drawdown |
|----------|----------|---------------|-------------|
| Mean-reversion (buy dips below EMA) | 5-day | 7.41% | -30.54% |
| Trend-following (buy above EMA) | 200-day | 7.84% | -25.94% |
| Fixed hold after dip | 50-day entry, 200-day hold | 10.17% per trade | N/A |

**Key finding:** Short EMAs (5-10) work best for mean-reversion; long EMAs (200) work best for trend-following. The hybrid — entering on a dip to 50 DMA and holding for a longer period — outperformed both.

### 3.3 Trend Following on Individual Stocks — Wilcox & Crittenden (2005, updated 2025)

**Source:** "Does Trend Following Work on Stocks?" (2005), updated by Zarattini, Pagani, Wilcox (2025)
**URLs:**
- Original: https://static.twentyoverten.com/593e8a9e7299b471eaecf644/HyWAN8TXM/Does-Trend-Following-Work-on-Stocks.pdf
- Updated: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5084316

**Strategy Rules:**
1. Buy when close >= highest adjusted close in stock's entire history (all-time high breakout)
2. Exit when price falls below 10-ATR trailing stop (updated daily, never lowered)
3. Minimum price and liquidity filters

**Original Backtest (1983-2004, per Quantpedia):**
| Metric | Value |
|--------|-------|
| Annual Return | 19.3% |
| Sharpe Ratio | **1.24** |
| Volatility | 15.6% |
| Max Drawdown | -33.74% |
| Universe | 24,000+ US stocks (survivorship-bias-free) |
| Transaction Costs | 0.5% round-trip deducted |

**Updated Backtest (1950-2024, 66,000+ trades):**
| Metric | Value |
|--------|-------|
| CAGR | 15.02% |
| Annualized Alpha | 6.19% |
| Max Drawdown | 31.75% |
| Trade Distribution | <7% of trades drove cumulative profitability |
| Out-of-sample (2005-2024) | Results held, modest decline in avg trade profitability |

**Key findings:**
- 17% of trades gained 50%+ while <3% registered a loss worse than expected
- The strategy "cuts the left tail" of the return distribution — trend following acts as a built-in risk manager
- **Less than 7% of trades drive all the profitability** — the distribution is extremely right-skewed
- Results survived out-of-sample testing (2005-2024) after the original publication

### 3.4 Faber (2007) — 10-Month SMA Timing

**Source:** "A Quantitative Approach to Tactical Asset Allocation," *The Journal of Wealth Management*.
**URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461

**Strategy:** Buy when monthly price > 10-month SMA; sell when below.

**Results (S&P 500 since 1900):**
- CAGR: 10.66% (compounded) vs 9.75% for buy-and-hold
- **Average winning trade 7x larger than average losing trade**
- Win rate across five asset classes: 54.8%
- Dramatically reduced drawdowns vs buy-and-hold

---

## 4. Which MA is Most Statistically Significant as Support?

Based on the academic and empirical evidence, here is a ranking of MAs by effectiveness as support during uptrends:

### 4.1 Summary Table

| MA | Best Use Case | Evidence Strength | Notes |
|----|--------------|-------------------|-------|
| **20 DMA / 21 EMA** | Shallow pullbacks in strong trends | **Strong** (Avramov et al. 2021, pullback backtests) | Most frequently used by institutions as short-term trend gauge. The 21-day/200-day distance (MAD) predicts returns with ~9% alpha. |
| **50 DMA** | Deeper pullbacks, re-entry points | **Strong** (multiple backtests, standard institutional level) | Combined with RSI oversold, bounce probability increases significantly. |
| **10 DMA / 9 EMA** | Very short-term mean reversion | **Moderate** (QQQ pullback tests: 63.8% win rate at 1:1 R/R) | Too noisy for swing trades; better for intraday. |
| **200 DMA** | Trend definition, not entry | **Very Strong** (Brock et al. 1992, Faber 2007) | Used as trend FILTER (above = bullish), not as pullback entry point for trend-following. |

### 4.2 Key Conclusion

**For our strategy (buying pullbacks in strongly trending momentum stocks), the 20 DMA / 21 EMA is the primary support level, with the 50 DMA as the secondary (deeper pullback) entry.**

Evidence:
- Avramov et al. (2021): The 21-day to 200-day distance predicts returns — this is precisely the "price near 20 DMA during uptrend" signal
- QQQ pullback tests: EMA 20 leads on profit factor at 2:1 R/R targets (58.2% win rate)
- The 20 DMA is the de facto institutional short-term trend line; it is monitored by virtually all professional traders
- In strong uptrends, price rarely touches the 50 DMA — the 20 DMA is the first and most frequent pullback level

**For deeper corrections within an intact uptrend, the 50 DMA serves as the secondary support level.** If price breaks below the 50 DMA, the trend is more likely to be failing, and the probability of a successful bounce degrades substantially.

---

## 5. Quantifying "MA Respect"

### 5.1 Proposed Quantitative Definition

Based on the research, "MA respect" can be operationalized as follows:

**A stock "respects" a moving average when:**
1. Price touches or penetrates the MA (within a defined band, e.g., +/-1%)
2. Price subsequently closes back above the MA within N days
3. This has occurred K or more times in the trailing M-day window

**Proposed parameters (to be validated in backtest):**
- Touch band: price within 1.5% of MA (accounts for intraday wicks)
- Recovery window: closes back above MA within 3 trading days
- Minimum bounces: >= 2 bounces in the trailing 60 trading days
- Trend requirement: price > 50 DMA > 200 DMA at time of touch

### 5.2 Academic Support

- Multiple consecutive touches create stronger support signals (per StockCharts technical analysis research)
- "The more times the price bounces off a moving average line, the stronger the line is as support/resistance"
- A strong, high-volume bounce indicates likely trend continuation; a slow, low-volume bounce can break either way
- If RSI is oversold (< 30-45) at the time of the touch, bounce probability increases significantly

### 5.3 Breakdown Detection

A "failed bounce" (breakdown) is defined as:
- Price closes below the MA by more than the touch band (e.g., > 2% below)
- OR price remains below the MA for more than the recovery window (e.g., > 3 consecutive closes below)
- This triggers the stop-loss and signals that the MA support has broken

### 5.4 Degradation Signal

**Warning signs that MA support is weakening:**
- Each successive bounce is shallower (lower highs after each bounce)
- Volume on bounces is declining
- Time spent below the MA before recovery is increasing
- OBV is diverging bearishly (price making higher highs but OBV is not)

---

## 6. Volume and Bounce Probability

### 6.1 Key Findings

Volume plays a critical role in determining whether a pullback to MA support will result in a bounce or breakdown:

**Volume confirmation requirements:**
1. **Volume on the bounce day should be > 1.5x the 20-period volume average** (institutional order block threshold, per Luxalgo research)
2. **OBV should be trending up** even as price pulls back — this indicates institutional accumulation during the dip
3. **A volume dry-up before the bounce is bullish** — it means selling pressure is exhausted, and the bounce is more likely to occur on lower supply rather than just high demand

**Evidence:**
- VWAP outperformed all EMA/SMA setups on profit factor (1.69) and average profit per trade in QQQ pullback tests
- Dual-confirmation entries combining MA pullback with volume-based support have win rates 8-12 percentage points higher than MA pullback alone
- High Wave candlestick patterns with volume > 150% of daily average are particularly reliable reversal signals

### 6.2 Volume Divergence as a Predictive Signal

| Signal | Interpretation | Action |
|--------|---------------|--------|
| Price pulls back to MA + volume dries up | Selling exhausted, bounce likely | Prepare for entry |
| Price bounces from MA + volume surges (> 1.5x avg) | Institutional buying, strong bounce | Enter with full position |
| Price bounces from MA + volume is low | Weak bounce, may retest | Enter with half position or wait |
| Price at MA + OBV making new highs | Hidden accumulation | Strong buy signal |
| Price at MA + OBV diverging bearishly | Distribution, breakdown risk | Reduce position or avoid |

---

## 7. Institutional Accumulation Detection

### 7.1 On-Balance Volume (OBV)

**Academic finding:** The OBV trading rule is not consistently profitable in US/European markets after transaction costs (per peer-reviewed study on OBV profitability). However, OBV divergences remain powerful as a CONFIRMATION indicator when combined with price action signals.

**How to use OBV for our strategy:**
- OBV making higher highs while price pulls back to MA = institutional accumulation during pullback = **high-probability bounce**
- OBV making lower highs while price recovers = distribution = **avoid or reduce**
- Steady rising OBV during consolidation = institutions loading before next move

### 7.2 VWAP Analysis

**Key finding:** Institutions use VWAP as an execution benchmark, creating reliable support/resistance levels.

**Application:**
- Price pulling back to VWAP + 20 DMA convergence = dual institutional support
- Institutional algorithms target VWAP fills, creating natural buying pressure at VWAP levels
- VWAP anchored from a catalyst event (earnings, major order announcement) acts as institutional cost basis

### 7.3 Block Trade Detection

**Quantitative thresholds:**
- Volume on a single candle > 1.5x the 20-period average = potential block trade (institutional)
- A bullish order block = last bearish candle before a swing high where volume exceeds 1.5x the 20-period average
- These zones act as support on retests because institutional participants defend their positions

### 7.4 Composite Institutional Signal

**Proposed scoring system (to be validated):**

| Indicator | Signal | Score |
|-----------|--------|-------|
| OBV | Rising during pullback | +1 |
| OBV | Higher high than previous pullback | +1 |
| VWAP | Price at or above anchored VWAP | +1 |
| Volume | Bounce day volume > 1.5x 20-day avg | +1 |
| Volume | Volume dry-up before bounce (< 0.7x avg) | +1 |
| Block trades | Large individual prints on up-tick | +1 |

**Entry requirement:** Score >= 3 out of 6 for standard entry; >= 5 for full conviction entry.

---

## 8. Sector Momentum Spillover Effects

### 8.1 Industry Momentum is the Primary Driver

Per Moskowitz & Grinblatt (1999), **industry momentum accounts for most of individual stock momentum**. After controlling for industry effects, individual stock momentum profits are largely insignificant.

**Implication for our strategy:** The semiconductor/optics sector's trend (SOXX, SMH) is MORE important than any individual stock signal. If the sector is not trending, individual stock pullback entries will have dramatically lower success rates.

### 8.2 Lead-Lag Effects Within Sectors

**Source:** "Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum," arXiv 2501.07135 (2025).
**URL:** https://arxiv.org/html/2501.07135v1

**Key findings:**
- Cross-sectional momentum spillover occurs due to lead-lag relationships between related markets
- High equity returns in one area can predict returns in related areas with a time delay
- Drivers: firm size, institutional ownership, analyst coverage, industry affiliation
- **Network momentum models improve Sharpe ratio by ~26%** (from 0.277 to 0.350) over baseline trend-following
- Maximum drawdown reduction: Calmar ratio improved from 0.515 to 0.679
- Best results from ensemble approaches combining multiple lookback windows (22, 44, 66, 88, 110, 132 days)

**Application to our strategy:**
- NVDA leads, then COHR/LITE follow, then AAOI follows (typical information diffusion pattern in semis)
- Watch NVDA, Broadcom, Marvell for leading signals; optics stocks (AAOI, LITE, COHR) tend to lag by 1-3 days
- When the lead stocks bounce from their MAs, the lagging stocks are more likely to bounce as well

### 8.3 Shared Analyst Coverage Spillover

**Source:** Ali & Hirshleifer (2020), "Shared Analyst Coverage: Unifying Momentum Spillover Effects," NBER Working Paper 25201.
**URL:** https://www.sciencedirect.com/science/article/abs/pii/S0304405X19302533

**Key finding:** Momentum spillover effects across firms are largely explained by shared analyst coverage — information transmits sluggishly across fundamentally related firms.

**Application:** AAOI, COHR, and LITE share many of the same semiconductor/optics analysts. When one reports strong results, information about sector demand takes time to fully incorporate into the others, creating predictable spillover.

### 8.4 Sector Regime Filter

**Proposed implementation:**
- SOXX or SMH must be above its 20 DMA AND its 50 DMA for individual stock entries to be valid
- If SOXX/SMH is below its 20 DMA, all pullback entries are suspended (sector headwind)
- SOXX/SMH above 50 DMA but below 20 DMA = reduced position size (sector in minor pullback)

---

## 9. Optimal Stop-Loss and Exit Methodology

### 9.1 ATR-Based Trailing Stops

**Evidence from Wilcox & Crittenden (2005, 2025):**
- 10-ATR trailing stop on individual stocks: Sharpe 1.24, 19.3% annual return, -33.74% max drawdown
- Only ~2% of historical trades (out of 18,000+) caused worse-than-expected losses
- The stop is updated daily but never lowered

**Other research findings:**
- 2x ATR stop: reduces max drawdowns by 32% compared to static stops
- 3x ATR stop: boosts performance by 15% compared to fixed stop methods
- ATR combined with trend indicators improves performance by 15%

**Recommended for our strategy:**
- **Initial stop: 2-3 ATR below the MA support level** (tighter than Wilcox's 10 ATR because we are entering at a defined support level, not at all-time highs)
- **Trailing stop: 2-3 ATR from the highest close since entry**, never lowered
- **Rationale:** We have a defined risk point (the MA); we do not need 10 ATR because we are not entering at breakouts with no defined floor

### 9.2 Stop-Loss Distance by MA Type

| Entry MA | Initial Stop | Rationale |
|----------|-------------|-----------|
| 20 DMA | 2 ATR below 20 DMA at entry | Tight stop for shallow pullbacks |
| 50 DMA | 2.5 ATR below 50 DMA at entry | Slightly wider for deeper pullbacks |
| Breakdown of 50 DMA | No entry — signal invalid | If 50 DMA breaks, trend is likely failing |

### 9.3 Profit-Taking Methodology

Based on the research, trend-following strategies work best with **trailing stops rather than fixed targets**:

- The right tail of the return distribution is where all the profit comes from (<7% of trades drive profitability)
- Fixed profit targets cut off the right tail and reduce overall strategy performance
- **Recommended: partial exit at 1:1 risk/reward (recover risk), then trail the remainder with 2-3 ATR**

### 9.4 Time-Based Exit

If the position has not moved +1 ATR in the intended direction within 10 trading days, exit at market. This prevents dead capital in positions where the thesis is not working.

---

## 10. Position Sizing: Kelly Criterion

### 10.1 Formula

Kelly % = (W x R - L) / R

Where:
- W = win rate
- L = loss rate (1 - W)
- R = reward/risk ratio (avg win / avg loss)

### 10.2 Estimated Parameters for Our Strategy

Based on the pullback strategy backtests:
- Win rate (W): ~65-70% (estimated from 82% win rate on SPY pullback, discounted for higher-volatility individual stocks)
- Average winner / Average loser (R): ~1.5-2.0 (based on 2-3 ATR stop and trailing exit)
- Kelly %: (0.67 x 1.75 - 0.33) / 1.75 = ~0.48 = 48%

### 10.3 Practical Implementation

**Use Half Kelly (24%) as max position size per trade.**

Rationale:
- Half Kelly captures ~75% of optimal growth rate with ~50% less drawdown
- Full Kelly is too volatile for a $1M swing portfolio
- Accounts for estimation error in win rate and R/R ratio (which are based on backtests, not known values)

**Portfolio-level constraints:**
- Max position size: 20-25% of portfolio per trade (Half Kelly)
- Max sector exposure: 60% of portfolio in semiconductors/optics at any time
- Max correlated positions: 3 positions in the same sub-sector (e.g., optics)
- Cash reserve: minimum 20% cash at all times for new opportunities and margin of safety

---

## 11. Characteristics of Opto/Memory Stocks

### 11.1 AAOI (Applied Optoelectronics)

- **Market cap:** Small-cap (~$5-10B as of March 2026)
- **YTD return:** +217% (as of March 2026)
- **Key catalyst:** $200M+ volume order for 1.6T data center transceivers from a major hyperscaler
- **Revenue trajectory:** Q1 2026 guidance $150-165M; full-year 2026 could exceed $1B
- **Characteristics:** Highest volatility in the group, smallest cap, most aggressive growth trajectory, niche focus on hyperscale data center optical components
- **Differentiation:** While COHR and LITE manage diverse portfolios, AAOI is laser-focused on the hyperscale data center niche — agility and specialization vs diversified peers

### 11.2 COHR (Coherent Corp)

- **Market cap:** Mid-to-large cap
- **Key catalyst:** AI-driven optical demand, diversified portfolio spanning networking, industrial, and scientific
- **Characteristics:** More diversified than AAOI, lower pure-play AI exposure, more stable

### 11.3 LITE (Lumentum Holdings)

- **Market cap:** Mid-cap
- **YTD return:** +73.82% (as of March 2026)
- **Key catalyst:** Q2 FY2026 revenue $665.5M (+65.5% YoY); Q3 guidance $780-830M (+85% YoY)
- **Characteristics:** Pure-play optics, strong institutional coverage, less volatile than AAOI but strong momentum

### 11.4 What Makes Opto/Memory Stocks Different?

1. **Higher beta and volatility:** The semiconductor sector already has higher beta than the market; small-cap optics stocks (AAOI) have even higher beta. Han, Yang & Zhou (2013) found that MA signals work BETTER on high-volatility stocks.

2. **Catalyst sensitivity:** These stocks move on binary catalysts — earnings, product launches, hyperscaler orders, analyst upgrades. Pullbacks to MAs are often fast and V-shaped when catalysts are active.

3. **Correlated moves:** AAOI, COHR, and LITE move together — on March 4, 2026, all three surged 7-12% simultaneously; on March 9, both AAOI and LITE surged 15% on the same day. This validates the sector momentum spillover thesis.

4. **Information diffusion pattern:** Typically NVDA/Broadcom lead (large cap, heavily covered) → COHR/LITE follow (mid-cap, good coverage) → AAOI follows (small-cap, less coverage, most delayed reaction). This creates actionable lead-lag opportunities.

5. **AI demand cycle:** The current (2025-2026) momentum is driven by a structural demand cycle for AI data center infrastructure, not a speculative bubble with no fundamentals. Revenue growth rates of 65-217% YoY provide fundamental support for the trend.

---

## 12. Synthesized Strategy Parameters

Based on all research above, here is the proposed strategy for backtesting:

### 12.1 Entry Rules

| Rule | Parameter | Source/Justification |
|------|-----------|---------------------|
| **Sector filter** | SOXX AND SMH > 20 DMA AND > 50 DMA | Moskowitz & Grinblatt (1999): industry momentum is primary driver |
| **Trend definition** | Stock price > 50 DMA > 200 DMA | Standard trend confirmation; Faber (2007), Zhu & Zhou (2009) |
| **Pullback level (primary)** | Price touches 20 DMA (+/- 1.5% band) | Avramov et al. (2021): 21-day MA distance predicts returns |
| **Pullback level (secondary)** | Price touches 50 DMA (+/- 2% band) | Deeper pullback entry; still in trend if 200 DMA holds |
| **MA respect** | >= 2 bounces from 20 DMA in trailing 60 days | StockCharts research: more touches = stronger support |
| **RSI confirmation** | 5-day RSI < 45 | QuantifiedStrategies: 82% win rate with this filter |
| **Volume confirmation** | Bounce day volume > 1.5x 20-day average OR OBV making higher highs | Block trade/institutional detection threshold |
| **Lead-lag filter (optional)** | NVDA or sector leaders already bounced | Ali & Hirshleifer (2020): information spillover creates predictable lag |

### 12.2 Exit Rules

| Rule | Parameter | Source/Justification |
|------|-----------|---------------------|
| **Initial stop-loss** | 2 ATR below entry MA at entry | Research: 2x ATR reduces drawdown 32% vs fixed stops |
| **Trailing stop** | 3 ATR from highest close, never lowered | Wilcox & Crittenden: ATR trailing on stocks, Sharpe 1.24 |
| **Partial profit** | Trim 50% at +1 ATR from entry | Recover risk, let remainder trail |
| **Time exit** | Exit if position not +1 ATR within 10 trading days | Prevents dead capital |
| **MA breakdown exit** | Exit if close below 50 DMA by > 2% for 2+ days | MA support has failed, trend potentially over |

### 12.3 Position Sizing

| Parameter | Value | Source |
|-----------|-------|--------|
| Max per position | 20% of portfolio ($200K) | Half Kelly approximation |
| Max sector exposure | 60% of portfolio ($600K) | Concentration risk limit |
| Max correlated positions | 3 | Correlation within optics sub-sector |
| Cash reserve minimum | 20% ($200K) | Opportunity cost + margin of safety |

### 12.4 Expected Performance (Estimates Based on Research)

| Metric | Conservative | Base Case | Optimistic |
|--------|-------------|-----------|------------|
| Win Rate | 60% | 68% | 78% |
| Avg Winner / Avg Loser | 1.3 | 1.7 | 2.2 |
| CAGR | 12% | 20% | 32% |
| Max Drawdown | -35% | -25% | -18% |
| Sharpe Ratio | 0.8 | 1.2 | 1.6 |
| Profit Factor | 1.4 | 1.8 | 2.4 |
| Trades per Year | 15-20 | 25-35 | 40-50 |

These estimates are derived from:
- SPY pullback strategy (82% win rate, but on a less volatile universe)
- Wilcox individual stock trend following (Sharpe 1.24, 19.3% annual)
- Moskowitz TSMOM (Sharpe 1.31, 20.7% annual)
- Discounted for higher volatility and smaller universe of our specific stocks
- No out-of-sample validation yet — **backtesting required to validate**

---

## 13. Risks and Limitations

### 13.1 Strategy-Specific Risks

1. **Overfitting to recent regime:** The AI/optical boom of 2024-2026 may be a unique period. MA pullback success rates in this sector during this period may not generalize to different market environments.

2. **Survivorship bias in universe:** We selected AAOI, COHR, LITE because they are current winners. Stocks that failed are not in our universe. The strategy must include dynamic universe construction rules, not just analysis of current winners.

3. **Concentration risk:** Trading 3-5 highly correlated optics stocks is essentially a concentrated sector bet. A single negative catalyst (export ban, demand slowdown, pricing pressure) affects all positions simultaneously.

4. **Liquidity risk for AAOI:** As the smallest cap stock, AAOI may have significant slippage on larger orders (>$200K). Slippage modeling is critical for the backtest.

5. **MA erosion:** QuantifiedStrategies notes that moving averages "were much more useful in the past before the personal computer came about" and their effectiveness has "slowly eroded somewhat." However, Avramov et al. (2021) found the MAD signal survived through 2018, and Wilcox (2025) confirmed trend-following on stocks survived through 2024.

### 13.2 Statistical Risks

1. **Multiple comparisons:** Testing multiple MA periods, stop distances, RSI thresholds, and volume filters creates a multiple comparisons problem. We must use walk-forward validation, not in-sample optimization only. Per CLAUDE.md: p < 0.05 for any claimed edge.

2. **Small sample for individual stocks:** AAOI has a limited trading history with extreme momentum. Backtesting on a single stock's recent history is a sample of one regime. The backtest MUST include similar historical momentum stocks for cross-validation.

3. **Transaction cost sensitivity:** With 25-35 trades per year at $150-200K per trade, transaction costs (including slippage) must be modeled explicitly. Per CLAUDE.md: 0.1% round-trip assumption.

### 13.3 Regime Risks

1. **Sector rotation out of semis:** If the AI capex cycle slows or rotates to other beneficiaries (software, energy), sector momentum will die and pullback signals will fail. The sector filter (SOXX/SMH above MAs) is the primary defense.

2. **Macro shock:** A broad market crash will take all positions down simultaneously. The 200 DMA trend filter provides some protection, but in a crash, all supports break. Maximum drawdown tolerance should be sized assuming a 30-40% portfolio drawdown is possible.

3. **Regime change in volatility:** If the VIX regime shifts from low-to-moderate (current) to high (>30 sustained), MA pullback strategies may underperform as all supports break and rebuild at lower levels.

---

## 14. References

### Tier 1: Academic Papers (Peer-Reviewed)

1. Jegadeesh, N. & Titman, S. (1993). ["Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency."](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1993.tb04702.x) *The Journal of Finance*, 48(1), 65-91.

2. Moskowitz, T., Ooi, Y.H. & Pedersen, L.H. (2012). ["Time Series Momentum."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2089463) *Journal of Financial Economics*, 104(2), 228-250.

3. Asness, C., Moskowitz, T. & Pedersen, L.H. (2013). ["Value and Momentum Everywhere."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2174501) *The Journal of Finance*, 68, 929-985.

4. Moskowitz, T. & Grinblatt, M. (1999). ["Do Industries Explain Momentum?"](https://onlinelibrary.wiley.com/doi/abs/10.1111/0022-1082.00146) *The Journal of Finance*, 54(4), 1249-1290.

5. Hurst, B., Ooi, Y.H. & Pedersen, L.H. (2017). ["A Century of Evidence on Trend-Following Investing."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2993026) *The Journal of Portfolio Management*, 44(1), 15-29.

6. Brock, W., Lakonishok, J. & LeBaron, B. (1992). ["Simple Technical Trading Rules and the Stochastic Properties of Stock Returns."](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1992.tb04681.x) *The Journal of Finance*, 47(5), 1731-1764.

7. Lo, A., Mamaysky, H. & Wang, J. (2000). ["Foundations of Technical Analysis."](https://onlinelibrary.wiley.com/doi/abs/10.1111/0022-1082.00265) *The Journal of Finance*, 55(4), 1705-1765.

8. Zhu, Y. & Zhou, G. (2009). ["Technical Analysis: An Asset Allocation Perspective on the Use of Moving Averages."](https://www.sciencedirect.com/science/article/abs/pii/S0304405X09000361) *Journal of Financial Economics*, 92(3), 519-544.

9. Avramov, D., Kaplanski, G. & Subrahmanyam, A. (2021). ["Moving Average Distance as a Predictor of Equity Returns."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3111334) *Review of Financial Economics*, 39(2), 127-145.

10. Han, Y., Yang, K. & Zhou, G. (2013). ["A New Anomaly: The Cross-Sectional Profitability of Technical Analysis."](https://www.researchgate.net/publication/255724859_Trend_Factor_A_New_Determinant_of_Cross-Section_Stock_Returns) *Journal of Financial and Quantitative Analysis*.

11. Ali, U. & Hirshleifer, D. (2020). ["Shared Analyst Coverage: Unifying Momentum Spillover Effects."](https://www.sciencedirect.com/science/article/abs/pii/S0304405X19302533) *Journal of Financial Economics*.

### Tier 2: Working Papers & Institutional Research

12. Wilcox, C. & Crittenden, E. (2005). ["Does Trend Following Work on Stocks?"](https://static.twentyoverten.com/593e8a9e7299b471eaecf644/HyWAN8TXM/Does-Trend-Following-Work-on-Stocks.pdf)

13. Zarattini, C., Pagani, A. & Wilcox, C. (2025). ["Does Trend-Following Still Work on Stocks?"](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5084316) SSRN.

14. Faber, M. (2007). ["A Quantitative Approach to Tactical Asset Allocation."](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461) *The Journal of Wealth Management*.

15. Man AHL. ["The Need for Speed in Trend-Following Strategies."](https://www.man.com/insights/need-for-speed-trend-following)

16. CFM. ["Trend Following: A Persistent Market Anomaly."](https://www.cfm.com/wp-content/uploads/2022/12/298-2015-CFM-Trend-Following-a-Persistent-Market-Anomaly.pdf)

17. Chen et al. (2025). ["Follow the Leader: Enhancing Systematic Trend-Following Using Network Momentum."](https://arxiv.org/html/2501.07135v1) arXiv.

### Tier 3: Quantitative Backtests & Practitioner Research

18. QuantifiedStrategies.com. ["Pullback Trading Strategy: Setup and Backtest Analysis."](https://www.quantifiedstrategies.com/pullback-trading-strategy/)

19. QuantifiedStrategies.com. ["Exponential Moving Average Strategy (EMA): Backtest and Evaluation."](https://www.quantifiedstrategies.com/exponential-moving-average-trading-strategy/)

20. QuantifiedStrategies.com. ["Trend Following Trading Strategy: Backtest Results."](https://www.quantifiedstrategies.com/trend-following-trading-strategy/)

21. Quantpedia. ["Trend-Following Effect in Stocks."](https://quantpedia.com/strategies/trend-following-effect-in-stocks)

22. Quantpedia. ["Time Series Momentum Effect."](https://quantpedia.com/strategies/time-series-momentum-effect)

23. StockCharts. ["Finding Support and Resistance in Moving Averages."](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/moving-average-trading-strategies/finding-support-and-resistance-in-moving-averages)

---

## Appendix A: Speed of Trend-Following — Fast vs. Slow

From Man AHL research on trend-following speeds:

| Speed | Sharpe Ratio (Gross) | Skewness | Correlation to Equities | Transaction Cost Impact |
|-------|---------------------|----------|------------------------|------------------------|
| Fast | 0.87 | Positive (good) | Low | High (more turnover) |
| Medium | 1.12 | Moderate | Moderate | Moderate |
| Slow | 0.81 | Negative (bad) | Higher | Low |

**Key trade-off:** Fast trend models truncate losses quickly (better skewness), but slower models have better risk-adjusted returns (higher Sharpe). Fast models are better during crises. For our swing trading approach (2-60 days), we are in the "medium" speed regime, which conveniently has the highest Sharpe.

## Appendix B: Historical MA Signal Decay

QuantifiedStrategies notes that moving averages "were much more useful in the past before the personal computer came about" — their effectiveness has "slowly eroded somewhat." However:

1. Avramov et al. (2021) found MAD signal survived through December 2018
2. Zarattini et al. (2025) confirmed trend following on stocks survived through November 2024
3. Hurst et al. (2017) found trend following worked across 140 years of data
4. The erosion is real but modest; the signal persists because it is driven by behavioral biases (anchoring, herding, slow information diffusion) that are fundamental to human cognition, not arbitrageable away

## Appendix C: Next Steps for Backtesting

1. Download daily price/volume data for AAOI, COHR, LITE, SNDK, NVDA, SOXX, SMH (yfinance)
2. Calculate 20 DMA, 50 DMA, 200 DMA, 14-day ATR, 5-day RSI, OBV for all tickers
3. Identify all pullback-to-20-DMA events where trend criteria were met
4. Measure subsequent 5-day, 10-day, 20-day, 40-day returns after each event
5. Calculate win rate, average winner/loser, Sharpe, max drawdown for each variant
6. Compare with and without: RSI filter, volume filter, sector filter, lead-lag filter
7. Walk-forward validation: train on 2015-2022, validate on 2023-2026
8. Include cross-validation on historical momentum stocks outside current universe
9. Model transaction costs at 0.1% round-trip per CLAUDE.md rules
10. Statistical significance: p < 0.05 via bootstrap or permutation test
