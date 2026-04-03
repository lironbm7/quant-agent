#!/usr/bin/env python3
"""
Quantitative stock analysis engine.
Usage: python analyze.py <TICKER> [entry_price] [--mode mean-reversion|trend-following|full]
"""

import sys
import argparse
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta


def fetch(ticker: str, years: int = 15) -> pd.DataFrame:
    start = (datetime.now() - timedelta(days=years * 365)).strftime("%Y-%m-%d")
    df = yf.download(ticker, start=start, auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    if df.empty:
        raise ValueError(f"No data for {ticker}")
    return df


def sma(s, n): return s.rolling(n, min_periods=n).mean()
def ema(s, n): return s.ewm(span=n, adjust=False).mean()


def rsi(s, n=14):
    d = s.diff()
    g = d.where(d > 0, 0.0)
    l = -d.where(d < 0, 0.0)
    ag = g.ewm(alpha=1/n, min_periods=n, adjust=False).mean()
    al = l.ewm(alpha=1/n, min_periods=n, adjust=False).mean()
    return 100 - 100 / (1 + ag / al)


def atr(h, l, c, n=14):
    tr = pd.concat([h-l, (h-c.shift(1)).abs(), (l-c.shift(1)).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=n).mean()


def williams_r(h, l, c, n=14):
    hh = h.rolling(n).max()
    ll = l.rolling(n).min()
    return -100 * (hh - c) / (hh - ll)


def obv(c, v):
    return (v * np.sign(c.diff())).cumsum()


def weekly_ma(daily_close, period, ma_type="sma"):
    w = daily_close.resample("W-FRI").last().dropna()
    vals = sma(w, period) if ma_type == "sma" else w.rolling(period).mean()
    return vals, w


def analyze_wma_touches(weekly_close, wma_series, label, pct_range=(-0.15, 0.05)):
    """Analyze historical touches of a weekly MA and compute forward returns."""
    episodes = []
    current_ep = []
    touches = []

    for i in range(len(weekly_close)):
        w = weekly_close.iloc[i]
        m = wma_series.iloc[i]
        if pd.isna(m):
            continue
        dist = (w - m) / m
        if pct_range[0] < dist < pct_range[1]:
            fwd = {}
            for wks in [4, 8, 13, 26]:
                if i + wks < len(weekly_close):
                    ret = (weekly_close.iloc[i + wks] - w) / w
                    fwd[f"{wks}w"] = ret
            touches.append({
                "date": weekly_close.index[i],
                "close": w, "ma": m,
                "dist": dist,
                "fwd": fwd,
            })

    if not touches:
        return None

    # Cluster into episodes (gap > 8 weeks = new episode)
    eps = []
    cur = [touches[0]]
    for t in touches[1:]:
        if (t["date"] - cur[-1]["date"]).days > 56:
            eps.append(cur)
            cur = [t]
        else:
            cur.append(t)
    eps.append(cur)

    # Stats
    fwd_13w = [t["fwd"].get("13w") for t in touches if "13w" in t["fwd"]]
    fwd_26w = [t["fwd"].get("26w") for t in touches if "26w" in t["fwd"]]
    bounced_13w = [r for r in fwd_13w if r is not None and r > 0]
    bounce_rate = len(bounced_13w) / len(fwd_13w) if fwd_13w else 0

    return {
        "label": label,
        "total_touches": len(touches),
        "episodes": len(eps),
        "bounce_rate_13w": bounce_rate,
        "median_13w_return": np.median(fwd_13w) if fwd_13w else None,
        "median_26w_return": np.median(fwd_26w) if fwd_26w else None,
        "current_dist": touches[-1]["dist"] if touches else None,
        "episode_details": [
            {
                "start": ep[0]["date"].strftime("%Y-%m-%d"),
                "end": ep[-1]["date"].strftime("%Y-%m-%d"),
                "deepest": min(t["dist"] for t in ep),
                "fwd_13w": ep[-1]["fwd"].get("13w"),
                "fwd_26w": ep[-1]["fwd"].get("26w"),
            }
            for ep in eps[-6:]  # Last 6 episodes
        ],
    }


def mean_reversion_analysis(ticker: str, entry_price: float | None = None):
    """Full mean-reversion analysis for a ticker."""
    daily = fetch(ticker)
    close = daily["Close"]
    high = daily["High"]
    low = daily["Low"]
    vol = daily["Volume"]
    last = close.iloc[-1]
    last_date = close.index[-1].strftime("%Y-%m-%d")

    # Daily indicators
    sma_200d = sma(close, 200).iloc[-1]
    sma_50d = sma(close, 50).iloc[-1]
    ema_20d = ema(close, 20).iloc[-1]
    ema_10d = ema(close, 10).iloc[-1]
    rsi_2 = rsi(close, 2).iloc[-1]
    rsi_14 = rsi(close, 14).iloc[-1]
    atr_14 = atr(high, low, close, 14).iloc[-1]
    wr_14 = williams_r(high, low, close, 14).iloc[-1]
    vol_ratio = vol.iloc[-1] / vol.rolling(50).mean().iloc[-1]
    high_52w = close[-252:].max()
    low_52w = close[-252:].min()

    # Weekly indicators
    weekly = close.resample("W-FRI").last().dropna()
    w_rsi_14 = rsi(weekly, 14).iloc[-1]

    # WMA levels
    wma_results = {}
    for period in [40, 100, 150, 200]:
        if len(weekly) >= period:
            wma_val = sma(weekly, period).iloc[-1]
            dist = (last - wma_val) / wma_val
            touch_analysis = analyze_wma_touches(weekly, sma(weekly, period), f"{period} WMA")
            wma_results[period] = {
                "value": wma_val,
                "distance": dist,
                "analysis": touch_analysis,
            }

    # Confirmations count
    confirmations = []
    if rsi_2 < 15: confirmations.append(f"RSI(2)={rsi_2:.1f} < 15")
    if w_rsi_14 < 35: confirmations.append(f"Weekly RSI={w_rsi_14:.1f} < 35")
    if vol_ratio > 1.5: confirmations.append(f"Vol ratio={vol_ratio:.1f}x > 1.5x")
    if wr_14 < -90: confirmations.append(f"Williams %R={wr_14:.1f} < -90")

    # Print report
    print(f"\n{'='*70}")
    print(f"MEAN-REVERSION ANALYSIS: {ticker}")
    print(f"{'='*70}")
    print(f"Last: ${last:.2f} on {last_date}")
    if entry_price:
        pnl = (last - entry_price) / entry_price
        print(f"Entry: ${entry_price:.2f} | P&L: {pnl:+.2%} (${last - entry_price:+.2f})")
    print(f"52w: ${low_52w:.2f} — ${high_52w:.2f} | From ATH: {(last/high_52w-1)*100:+.1f}%")
    print(f"ATR(14): ${atr_14:.2f} ({atr_14/last*100:.1f}% of price)")

    print(f"\n--- Daily Indicators ---")
    print(f"RSI(2):  {rsi_2:.1f}  {'EXTREME OVERSOLD' if rsi_2 < 10 else 'OVERSOLD' if rsi_2 < 20 else 'NEUTRAL' if rsi_2 < 50 else ''}")
    print(f"RSI(14): {rsi_14:.1f}  {'OVERSOLD' if rsi_14 < 30 else 'NEUTRAL' if rsi_14 < 70 else 'OVERBOUGHT'}")
    print(f"Weekly RSI(14): {w_rsi_14:.1f}  {'OVERSOLD' if w_rsi_14 < 30 else 'NEAR OVERSOLD' if w_rsi_14 < 40 else 'NEUTRAL'}")
    print(f"Williams %R: {wr_14:.1f}")
    print(f"Volume ratio (vs 50d avg): {vol_ratio:.2f}x")

    print(f"\n--- Moving Averages ---")
    for label, val in [("10 EMA", ema_10d), ("20 EMA", ema_20d), ("50 DMA", sma_50d), ("200 DMA", sma_200d)]:
        dist = (last - val) / val * 100
        print(f"  {label:8s}: ${val:.2f} ({dist:+.1f}%)")

    print(f"\n--- Weekly Moving Averages ---")
    for period, data in sorted(wma_results.items()):
        val = data["value"]
        dist = data["distance"]
        analysis = data["analysis"]
        br = f", bounce rate: {analysis['bounce_rate_13w']:.0%}" if analysis else ""
        med = f", median 13w: {analysis['median_13w_return']:.1%}" if analysis and analysis['median_13w_return'] else ""
        near = " *** NEAR/AT THIS LEVEL ***" if abs(dist) < 0.05 else ""
        print(f"  {period} WMA: ${val:.2f} ({dist*100:+.1f}%){br}{med}{near}")

    # Detail for the nearest WMA
    nearest = min(wma_results.items(), key=lambda x: abs(x[1]["distance"]))
    nearest_period, nearest_data = nearest
    if nearest_data["analysis"] and abs(nearest_data["distance"]) < 0.10:
        a = nearest_data["analysis"]
        print(f"\n--- {nearest_period} WMA Touch Analysis (NEAREST) ---")
        print(f"  Historical touches: {a['total_touches']} across {a['episodes']} episodes")
        print(f"  13-week bounce rate: {a['bounce_rate_13w']:.0%}")
        if a['median_13w_return']:
            print(f"  Median 13w forward return: {a['median_13w_return']:.1%}")
        if a['median_26w_return']:
            print(f"  Median 26w forward return: {a['median_26w_return']:.1%}")
        print(f"  Recent episodes:")
        for ep in a["episode_details"]:
            fwd13 = f"{ep['fwd_13w']:.1%}" if ep['fwd_13w'] else "n/a"
            fwd26 = f"{ep['fwd_26w']:.1%}" if ep['fwd_26w'] else "n/a"
            print(f"    {ep['start']} to {ep['end']}: deepest {ep['deepest']*100:+.1f}%, 13w: {fwd13}, 26w: {fwd26}")

    # Confirmations
    print(f"\n--- Confirmation Signals ({len(confirmations)}/4) ---")
    if confirmations:
        for c in confirmations:
            print(f"  [x] {c}")
    else:
        print(f"  [ ] No confirmation signals active")
    remaining = []
    if rsi_2 >= 15: remaining.append(f"RSI(2)={rsi_2:.1f} (need < 15)")
    if w_rsi_14 >= 35: remaining.append(f"Weekly RSI={w_rsi_14:.1f} (need < 35)")
    if vol_ratio <= 1.5: remaining.append(f"Vol ratio={vol_ratio:.1f}x (need > 1.5x)")
    if wr_14 >= -90: remaining.append(f"Williams %R={wr_14:.1f} (need < -90)")
    for r in remaining:
        print(f"  [ ] {r}")

    # Key levels
    best_wma = nearest_data["value"]
    best_period = nearest_period
    print(f"\n--- Key Levels (based on {best_period} WMA @ ${best_wma:.2f}) ---")
    stops = {
        "Stop (3% below WMA)": best_wma * 0.97,
        "Stop (5% below WMA)": best_wma * 0.95,
        "Stop (8% below WMA)": best_wma * 0.92,
        "Stop (2.5 ATR below WMA)": best_wma - 2.5 * atr_14,
    }
    targets = {
        "20 EMA": ema_20d,
        "50 DMA": sma_50d,
        "200 DMA": sma_200d,
        "52w High": high_52w,
    }
    print(f"  STOPS:")
    for label, price in stops.items():
        from_entry = f" | from entry: {(price/entry_price-1)*100:+.1f}%" if entry_price else ""
        print(f"    {label}: ${price:.2f} ({(price/last-1)*100:+.1f}% from current){from_entry}")
    print(f"  TARGETS:")
    for label, price in targets.items():
        from_entry = f" | from entry: {(price/entry_price-1)*100:+.1f}%" if entry_price else ""
        print(f"    {label}: ${price:.2f} ({(price/last-1)*100:+.1f}% from current){from_entry}")

    # Verdict
    score = len(confirmations)
    near_wma = abs(nearest_data["distance"]) < 0.05
    bounce_rate = nearest_data["analysis"]["bounce_rate_13w"] if nearest_data["analysis"] else 0

    print(f"\n--- VERDICT ---")
    if near_wma and bounce_rate >= 0.70 and score >= 2:
        print(f"  STRONG MEAN-REVERSION SETUP")
        print(f"  {best_period} WMA within {nearest_data['distance']*100:+.1f}%, "
              f"bounce rate {bounce_rate:.0%}, {score} confirmations")
    elif near_wma and bounce_rate >= 0.60:
        print(f"  MODERATE MEAN-REVERSION SETUP")
        print(f"  {best_period} WMA within {nearest_data['distance']*100:+.1f}%, "
              f"bounce rate {bounce_rate:.0%}, {score} confirmations")
    elif near_wma:
        print(f"  WEAK MEAN-REVERSION SETUP (low bounce rate or few confirmations)")
    else:
        print(f"  NO MEAN-REVERSION SETUP (not near any weekly MA)")
        print(f"  Nearest WMA: {best_period} WMA at ${best_wma:.2f} ({nearest_data['distance']*100:+.1f}% away)")


def trend_following_analysis(ticker: str, entry_price: float | None = None):
    """Full trend-following pullback analysis for a ticker."""
    daily = fetch(ticker)
    close = daily["Close"]
    high = daily["High"]
    low = daily["Low"]
    vol = daily["Volume"]
    last = close.iloc[-1]
    last_date = close.index[-1].strftime("%Y-%m-%d")

    # Indicators
    sma_20d = sma(close, 20).iloc[-1]
    sma_50d = sma(close, 50).iloc[-1]
    sma_200d = sma(close, 200).iloc[-1] if len(close) >= 200 else None
    ema_20d = ema(close, 20).iloc[-1]
    rsi_5 = rsi(close, 5).iloc[-1]
    rsi_14 = rsi(close, 14).iloc[-1]
    atr_14 = atr(high, low, close, 14).iloc[-1]
    vol_ratio = vol.iloc[-1] / vol.rolling(20).mean().iloc[-1]
    obv_val = obv(close, vol)
    obv_trend = "RISING" if obv_val.iloc[-1] > obv_val.iloc[-20] else "FALLING"
    high_52w = close[-252:].max() if len(close) >= 252 else close.max()

    # Sector ETFs
    soxx = fetch("SOXX", years=3)
    smh = fetch("SMH", years=3)
    soxx_c = soxx["Close"]
    smh_c = smh["Close"]
    soxx_above_20 = soxx_c.iloc[-1] > sma(soxx_c, 20).iloc[-1]
    soxx_above_50 = soxx_c.iloc[-1] > sma(soxx_c, 50).iloc[-1]
    smh_above_20 = smh_c.iloc[-1] > sma(smh_c, 20).iloc[-1]
    smh_above_50 = smh_c.iloc[-1] > sma(smh_c, 50).iloc[-1]

    # Trend check
    trend_up = sma_50d > sma_200d if sma_200d else None

    # Pullback to 20 DMA
    dist_20 = (last - sma_20d) / sma_20d

    # MA respect: count bounces at 20 DMA in last 60 days
    sma_20_series = sma(close, 20)
    lookback = close[-60:]
    sma_20_lb = sma_20_series[-60:]
    touches = ((lookback - sma_20_lb).abs() / sma_20_lb < 0.015)
    bounces = 0
    touch_idx = lookback.index[touches]
    for ti in touch_idx:
        pos = lookback.index.get_loc(ti)
        if pos + 5 < len(lookback):
            if lookback.iloc[pos + 5] > lookback.iloc[pos]:
                bounces += 1

    print(f"\n{'='*70}")
    print(f"TREND-FOLLOWING ANALYSIS: {ticker}")
    print(f"{'='*70}")
    print(f"Last: ${last:.2f} on {last_date}")
    if entry_price:
        pnl = (last - entry_price) / entry_price
        print(f"Entry: ${entry_price:.2f} | P&L: {pnl:+.2%} (${last - entry_price:+.2f})")
    print(f"ATR(14): ${atr_14:.2f} ({atr_14/last*100:.1f}% of price)")
    print(f"From 52w High: {(last/high_52w-1)*100:+.1f}%")

    print(f"\n--- Trend Status ---")
    if sma_200d:
        print(f"  50 DMA > 200 DMA: {'YES' if trend_up else 'NO'} (50d=${sma_50d:.2f}, 200d=${sma_200d:.2f})")
        print(f"  Price > 200 DMA: {'YES' if last > sma_200d else 'NO'} ({(last/sma_200d-1)*100:+.1f}%)")
    else:
        print(f"  200 DMA: N/A (insufficient history)")
    print(f"  Price > 50 DMA: {'YES' if last > sma_50d else 'NO'} ({(last/sma_50d-1)*100:+.1f}%)")

    print(f"\n--- Pullback to 20 DMA ---")
    print(f"  20 DMA: ${sma_20d:.2f} | Distance: {dist_20*100:+.1f}%")
    print(f"  20 EMA: ${ema_20d:.2f} | Distance: {(last/ema_20d-1)*100:+.1f}%")
    at_20dma = abs(dist_20) < 0.03
    print(f"  At 20 DMA (+/- 3%): {'YES' if at_20dma else 'NO'}")
    print(f"  Prior bounces at 20 DMA (60d): {bounces}")

    print(f"\n--- Momentum ---")
    print(f"  RSI(5): {rsi_5:.1f} {'< 45 PULLBACK' if rsi_5 < 45 else ''}")
    print(f"  RSI(14): {rsi_14:.1f}")
    print(f"  Volume ratio (vs 20d avg): {vol_ratio:.2f}x")
    print(f"  OBV trend (20d): {obv_trend}")

    print(f"\n--- Sector Health ---")
    soxx_ok = soxx_above_20 and soxx_above_50
    smh_ok = smh_above_20 and smh_above_50
    print(f"  SOXX > 20 DMA: {'YES' if soxx_above_20 else 'NO'} | > 50 DMA: {'YES' if soxx_above_50 else 'NO'}")
    print(f"  SMH  > 20 DMA: {'YES' if smh_above_20 else 'NO'} | > 50 DMA: {'YES' if smh_above_50 else 'NO'}")
    if soxx_ok and smh_ok:
        sector_status = "FULL (both aligned)"
    elif soxx_ok or smh_ok:
        sector_status = "HALF (one aligned)"
    else:
        sector_status = "OFF (sector broken)"
    print(f"  Sector signal: {sector_status}")

    # Key levels
    print(f"\n--- Key Levels ---")
    stop_initial = sma_20d - 2.5 * atr_14
    stop_tight = sma_20d - 2.0 * atr_14
    print(f"  STOPS:")
    print(f"    Initial (2.5 ATR below 20 DMA): ${stop_initial:.2f} ({(stop_initial/last-1)*100:+.1f}%)")
    print(f"    Tight (2.0 ATR below 20 DMA): ${stop_tight:.2f} ({(stop_tight/last-1)*100:+.1f}%)")
    if sma_50d:
        print(f"    MA breakdown (50 DMA -2%): ${sma_50d*0.98:.2f}")
    print(f"  TARGETS:")
    if last < sma_20d:
        print(f"    20 DMA reclaim: ${sma_20d:.2f} ({(sma_20d/last-1)*100:+.1f}%)")
    print(f"    +1 ATR from entry: ${(entry_price or last) + atr_14:.2f}")
    print(f"    Previous high (52w): ${high_52w:.2f} ({(high_52w/last-1)*100:+.1f}%)")

    # Verdict
    print(f"\n--- VERDICT ---")
    checks = {
        "Uptrend (50 > 200 DMA)": trend_up if trend_up is not None else False,
        "At 20 DMA pullback": at_20dma,
        "RSI(5) < 45": rsi_5 < 45,
        "Sector aligned": soxx_ok or smh_ok,
    }
    passed = sum(1 for v in checks.values() if v)
    for label, val in checks.items():
        print(f"  {'[x]' if val else '[ ]'} {label}")
    if passed >= 3:
        print(f"\n  TREND-FOLLOWING ENTRY SIGNAL ({passed}/4 checks)")
    elif passed >= 2:
        print(f"\n  PARTIAL SIGNAL ({passed}/4 checks) — wait for more alignment")
    else:
        print(f"\n  NO SIGNAL ({passed}/4 checks)")


def main():
    parser = argparse.ArgumentParser(description="Quantitative stock analysis")
    parser.add_argument("ticker", help="Stock ticker symbol")
    parser.add_argument("entry_price", nargs="?", type=float, help="Entry price (optional)")
    parser.add_argument("--mode", choices=["mean-reversion", "trend-following", "full"],
                        default="full", help="Analysis mode")
    args = parser.parse_args()

    ticker = args.ticker.upper()

    if args.mode in ("mean-reversion", "full"):
        mean_reversion_analysis(ticker, args.entry_price)

    if args.mode in ("trend-following", "full"):
        trend_following_analysis(ticker, args.entry_price)


if __name__ == "__main__":
    main()
