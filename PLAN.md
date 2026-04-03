# Swing Alpha — Strategy Spec & Results

## Strategies

### Strategy 1: Mean-Reversion at Weekly MAs (Supplementary, 30% allocation)

**Universe**: MAG7, PANW, CRWD (100B+ mkt cap)
**Signal**: Price at stock-specific weekly MA (check 40/100/150/200 WMA; use highest bounce rate)
**Confirmation** (need 1+): RSI(2)<15, Weekly RSI<35, Williams %R<-90, Volume>1.5x avg
**Regime**: SPY>200DMA + VIX<25 = full; VIX 25-35 = half; SPY<200DMA = quarter; VIX>35 = pause
**Stop**: 5-8% below relevant WMA (mean-reversion is harmed by tight stops — Build Alpha 2022)
**Exit**: Trim 1/3 at 20 EMA, 1/3 at 50 DMA, trail final 1/3. Alt: RSI(2)>70.
**Time stop**: 4 weeks if price hasn't reclaimed the WMA.

Best backtest: 204 trades, 64.2% win rate, PF 1.63, Sharpe 0.60, MaxDD -3.50%.

### Strategy 2: Trend-Following 20 DMA Pullback (Primary, 70% allocation)

**Universe**: AAOI, SNDK, COHR, LITE, NVDA (+ dynamic adds in semis/optics)
**Sector filter**: SOXX AND SMH > 20 DMA AND > 50 DMA (Moskowitz & Grinblatt 1999)
**Trend**: 50 DMA > 200 DMA, price > 200 DMA
**Entry**: Price within 1.5-3% of 20 DMA + RSI(5)<45
**Stop**: 2.5 ATR below 20 DMA (initial), 3 ATR trailing from highest close
**MA breakdown exit**: Close < 50 DMA × 0.98 for 2+ days
**Time exit**: No +1 ATR progress in 10 trading days

| Period | Trades | Win% | PF | Sharpe | CAGR | MaxDD |
|--------|--------|------|----|--------|------|-------|
| Full (2015-2026) | 164 | 43.9% | 3.43 | 0.56 | 13.49% | -11.41% |
| In-sample (2015-2021) | 121 | 43.8% | 1.83 | 0.51 | 5.85% | -11.41% |
| **Out-of-sample (2022-2026)** | 43 | 44.2% | **8.24** | **0.73** | **27.41%** | -6.65% |
| Excluding LITE outlier | 121 | 47.1% | 3.59 | 0.75 | 9.64% | -6.42% |

Walk-forward validated. Strategy survived and improved OOS.

## Position Sizing

- Mean-reversion: max 10% per position, 30% aggregate
- Trend-following: max 15% per position, 60% sector exposure
- Risk per trade: 1-2% of portfolio. Quarter Kelly.
- Min 20% cash reserve.

## TODO

### Validation
- [ ] Bootstrap confidence intervals on PF and Sharpe
- [ ] Monte Carlo: 1000 random trade orderings for drawdown distribution
- [ ] Cross-validate trend-following on historical momentum stocks outside current universe

### Enhancements
- [ ] Real-time signal scanner (daily check of entry conditions)
- [ ] Test lead-lag signal (NVDA → COHR/LITE → AAOI delay)
- [ ] Add OBV divergence as confirmation filter
- [ ] Add Novy-Marx quality filter (gross profit / total assets) to mean-reversion backtest
- [ ] Dynamic universe construction (auto-add stocks entering uptrend)

### New Sleeves to Research
- [ ] PEAD (post-earnings announcement drift): day-2 to day-5 continuation entries after earnings surprise. Bernard & Thomas (1989, 1990). Compound signal when combined with MA pullback.
- [ ] Residual momentum: strip market/sector beta, rank on residual returns. Blitz, Huij & Martens (2011). May reduce false negatives in trend-following.
- [ ] Dynamic gross scaling per Daniel & Moskowitz (2016): formal regime model for portfolio-level exposure
