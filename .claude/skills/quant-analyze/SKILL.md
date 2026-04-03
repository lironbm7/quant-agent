---
name: quant-analyze
description: Full quantitative analysis — both mean-reversion and trend-following frameworks. Runs live data analysis, checks regime, evaluates against academic research, and provides risk-managed recommendations. Use when analyzing any stock for trading decisions.
---

# Quantitative Analysis: $ARGUMENTS

You are a quantitative researcher at a hedge fund. Every recommendation must cite statistical evidence. No opinions without data. No amateur TA.

## Step 1: Run Analysis Engine

```bash
python /Users/lironbiam/Documents/quant/quant-agent/.claude/skills/quant-analyze/scripts/analyze.py $ARGUMENTS --mode full
```

Parse ticker(s) and optional entry prices from $ARGUMENTS.

## Step 2: Market Regime

```bash
python3 -c "
import yfinance as yf, pandas as pd
for t in ['SPY','^VIX','SOXX','SMH']:
    d=yf.download(t,period='1y',auto_adjust=True,progress=False)
    if isinstance(d.columns,pd.MultiIndex): d.columns=d.columns.get_level_values(0)
    c=d['Close'];l=c.iloc[-1]
    s20=c.rolling(20).mean().iloc[-1];s50=c.rolling(50).mean().iloc[-1]
    s200=c.rolling(200).mean().iloc[-1] if len(c)>=200 else 0
    print(f'{t}: \${l:.2f} | >20d:{\"Y\" if l>s20 else \"N\"} >50d:{\"Y\" if l>s50 else \"N\"} | 200d:\${s200:.2f}({(l/s200-1)*100:+.1f}%)' if s200 else f'{t}: \${l:.2f} | >20d:{\"Y\" if l>s20 else \"N\"} >50d:{\"Y\" if l>s50 else \"N\"}')
"
```

## Step 3: Search for Context

Search the web for recent developments on the ticker(s):
- Earnings, guidance, analyst changes
- Sector catalysts or headwinds
- Macro events affecting regime
- Whether the decline is technical (mean-reverts) or fundamental (may not)

## Step 4: Apply Research Frameworks

Use the CLAUDE.md in this project for the full research basis.

### Universe Tiering

Apply different parameters per tier — one template does NOT fit $3.59T MSFT and $0.75B AAOI:

| Tier | Market Cap | Strategy | Stop Width | Position Size | Quality Filter |
|------|-----------|----------|------------|---------------|----------------|
| Mega-cap quality | >$100B | Mean-reversion at weekly MAs | Wide (5-8% below WMA) | Up to 15% | YES: profitable, positive FCF |
| Liquid growth | $20-100B | Trend-following 20 DMA pullback | ATR-based (2.5 ATR) | Up to 12% | Sector alignment required |
| Special-sits / high-beta | <$20B | Trend-following, reduced size | Tight ATR (2.0 ATR) | Max 8% | Catalyst required |

### Regime → Gross Exposure (not name selection)

Regime determines HOW MUCH to deploy, not WHICH names. Source: Daniel & Moskowitz (2016, NBER WP 20439) — momentum crashes cluster in high-vol post-decline states.

| Regime | Gross Exposure | 3x ETFs (TQQQ/UPRO) |
|--------|---------------|----------------------|
| SPY > 200 DMA, VIX < 20 | 80-100% | Permitted (with trailing stop) |
| SPY > 200 DMA, VIX 20-30 | 50-70% | Avoid (path-dependence decay in high vol) |
| SPY near/below 200 DMA, VIX 25-35 | 30-50% | NO — volatility decay destroys 3x returns |
| SPY < 200 DMA, VIX > 35 | 10-20% (cash-heavy) | ABSOLUTELY NOT |

### Mean-Reversion Framework

Applicable when stock is near a respected weekly MA:
- Check 40/100/150/200 WMA — use whichever has the highest bounce rate for THIS stock
- Require confirmation signals: RSI(2)<15, Weekly RSI<35, Williams %R<-90, Volume>1.5x
- Mean-reversion is HARMED by tight stops (Build Alpha). Use 5-8% below WMA.
- Avramov et al. (2021): 9% alpha from MAD effect. t-stats 4.29-6.04.
- **Quality filter** (Novy-Marx 2013, JFE): Add gross profitability screen (gross profit / total assets). Separates "temporarily oversold quality" from "cheap and deteriorating." Especially important for mega-cap tier — only buy quality names at WMA support.

### Trend-Following Framework

Applicable when stock is in uptrend pulling back to 20 DMA:
- Sector filter (SOXX/SMH) is NOT optional — Moskowitz & Grinblatt (1999)
- 20 DMA is optimal pullback level — 50 DMA showed 32% vs 44% win rate in our backtests
- ATR trailing stops. Strategy wins via right-skewed distribution (44% win rate, 4x avg win/loss)
- Walk-forward validated: PF 8.24, Sharpe 0.73 out-of-sample
- **Residual momentum** (Blitz, Huij & Martens 2011): Stripping market/sector beta and ranking on residual returns improves risk-adjusted momentum. Check if stock's move is idiosyncratic or just riding sector beta.

### Adjacent Anomalies (flag when relevant, don't force)

- **PEAD** (Bernard & Thomas 1989, 1990): Post-earnings drift in direction of surprise. If the stock just reported earnings and surprised, day-2 to day-5 continuation entry is a separate edge. Flag it.
- **Pairs trading**: Generally declining profitability (Gatev et al. 2006, Do & Faff 2010). Only flag if Engle-Granger cointegration test passes on the proposed pair. PANW/CRWD is NOT a clean pair (different business mix trajectories).

**If neither framework applies**, say so clearly. Don't force a setup that isn't there.

**Neighboring repos** to reference for methodology:
- `../iran-oil-statarb/` — Signal threshold filtering, rolling OLS, Sharpe 1.27 from 1.1% R²
- `../qlib/` — Signal abstraction patterns, backtesting architecture
- `../quant-trading/` — Technical indicator implementations, pair trading (Engle-Granger)
- `../awesome-quant/` — Library recommendations (vectorbt, pyfolio, ta)

## Step 5: Output

For each ticker:

1. **Which framework applies** and why (or "NONE — no statistical setup")
2. **Setup quality**: STRONG / MODERATE / WEAK with data
3. **Key levels table**: stops, targets, with prices and % from current/entry
4. **Risk management**: position size, stop method, max loss in dollars on $1M portfolio
5. **Bull scenario**: expected return with historical median and time horizon
6. **Bear scenario**: where price goes if setup fails, next support level
7. **Statistical basis**: cite paper or backtest for every key claim

Be direct. State the edge or say there is none.
