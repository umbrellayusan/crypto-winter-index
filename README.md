# Crypto Winter Index

Open-source cryptocurrency market cycle and bear-market drawdown telemetry (0–100 stress scale), published under CC BY 4.0 at crypto-winter.xyz.

## Overview

The Crypto Winter Index quantifies cryptocurrency bear-market stress on a continuous 0–100 scale, where higher scores indicate deeper crypto winter stress and lower scores indicate cycle expansion.

In addition to composite drawdown and defensive liquidity telemetry, the index tracks the live cycle day counter (cycle_days) elapsed since the October 6, 2025 Bitcoin cycle peak ($126,198), benchmarked against the historical average crypto winter duration of 480 days.

### Regime Thresholds

Each composite score maps deterministically to one of five market cycle regimes (localized in 9 languages via the API: en, fr, zh, de, ja, ko, es, pt, ru):

Score Range | Regime (en) | regime_key | Accent Color |
70 – 100 | Deep Crypto Winter | deep_winter | #38bdf8 |
55 – 69 | Crypto Winter | crypto_winter | #60a5fa |
40 – 54 | Late-Winter Thaw | late_winter_thaw | #6ce2ff |
25 – 39 | Neutral Cycle | neutral_cycle | #34d399 |
0 – 24 | Bull Expansion | bull_expansion | #22c55e |

### Weighted Factor Methodology

Asset drawdowns are computed from fixed cycle all-time high (ATH) benchmarks and clamped to [0.0, 99.0] (rounded to 1 decimal place):

drawdown_pct=clamp ⁣((1−priceATH)×100,  0.0,  99.0)\text{drawdown\_pct} = \text{clamp}\!\left(\left(1 - \frac{\text{price}}{\text{ATH}}\right) \times 100,\; 0.0,\; 99.0\right)drawdown_pct=clamp((1−ATHprice​)×100,0.0,99.0)

Each of the four factors is normalized to [0, 100] and combined into the rounded integer index score:

Factor | Weight | Normalization Formula (0–100, clamped) | Scope |
BTC Drawdown (btc_comp) | 35% | (btc_dd / 80.0) * 100 | bitcoin drawdown vs. $126,198 ATH (saturates at 80% drawdown) |
ETH Drawdown (eth_comp) | 25% | (eth_dd / 85.0) * 100 | ethereum drawdown vs. $4,953 ATH (saturates at 85% drawdown) |
Altcoin Median Drawdown (alt_comp) | 20% | (alt_dd / 90.0) * 100 | Median drawdown across 7 major altcoins (saturates at 90% drawdown) |
Stablecoin Share (stable_comp) | 20% | ((stable_share - 6.0) / 14.0) * 100 | Combined market-cap share of 7 tracked stablecoins (scales from 6% to 20%) |

Score=round ⁣(clamp ⁣(0.35⋅CBTC+0.25⋅CETH+0.20⋅CAlt+0.20⋅CStable,  0,  100))\text{Score} = \text{round}\!\left(\text{clamp}\!\left(0.35 \cdot C_{\text{BTC}} + 0.25 \cdot C_{\text{ETH}} + 0.20 \cdot C_{\text{Alt}} + 0.20 \cdot C_{\text{Stable}},\; 0,\; 100\right)\right)Score=round(clamp(0.35⋅CBTC​+0.25⋅CETH​+0.20⋅CAlt​+0.20⋅CStable​,0,100))

Data completeness flag: The API exposes "observed": true only when a valid quote timestamp and all four live components (btc_drawdown_pct, eth_drawdown_pct, alt_median_drawdown_pct, and stablecoin_share_pct) are present.

### Cycle ATH Benchmarks & Tracked Baskets

Cycle ATH Reference Benchmarks (CYCLE_ATH)

Asset ID | Role | Cycle ATH Benchmark (USD) |
bitcoin | Primary BTC Factor (35%) | $126,198.00 |
ethereum | Primary ETH Factor (25%) | $4,953.00 |
solana | Altcoin Median Basket (20%) | $295.00 |
binancecoin | Altcoin Median Basket (20%) | $1,370.00 |
cardano | Altcoin Median Basket (20%) | $1.32 |
avalanche-2 | Altcoin Median Basket (20%) | $65.00 |
chainlink | Altcoin Median Basket (20%) | $31.00 |
uniswap | Altcoin Median Basket (20%) | $19.00 |
sui | Altcoin Median Basket (20%) | $5.35 |

Stablecoin Defensive Liquidity Basket (STABLECOINS)

tether, usd-coin, usds, ethena-usde, usd1-wlfi, dai, gho

## Historical Crypto Winters

Cycle | Peak-to-Trough BTC Drawdown | Duration | Primary Catalyst / Trigger |
2014–2015 | 85.0% | 14 months | Mt. Gox collapse & liquidity freeze |
2018–2019 | 84.0% | 24 months | ICO unwind & global tightening |
2022–2023 | 77.0% | 14 months | Terra/FTX deleveraging & Fed hikes |
2025–2026 (Ongoing) | Live (factors.btc_drawdown_pct) | cycle_days since 2025-10-06 ($126,198 peak) | Live cycle telemetry vs. 480-day historical average |

## Free Zero-Key Public API

No API key or registration is required. All endpoints are served directly from [https://crypto-winter.xyz](https://crypto-winter.xyz):

Endpoint | Format | Description |
GET [https://crypto-winter.xyz/api/crypto-winter-index](https://crypto-winter.xyz/api/crypto-winter-index) | application/json | Live composite score, regime, cycle day count, factor telemetry, and historical winters |
GET [https://crypto-winter.xyz/api/crypto-winter-index/history](https://crypto-winter.xyz/api/crypto-winter-index/history) | application/json | Historical Crypto Winter Index series |
GET [https://crypto-winter.xyz/badge/crypto-winter-index.svg](https://crypto-winter.xyz/badge/crypto-winter-index.svg) | image/svg+xml | Live shield badge (score/100 · Regime) |
GET [https://crypto-winter.xyz/og/crypto-winter-index.png](https://crypto-winter.xyz/og/crypto-winter-index.png) | image/png | Live 1200x630 PNG social/dashboard card |
GET [https://crypto-winter.xyz/og/crypto-winter-index.svg](https://crypto-winter.xyz/og/crypto-winter-index.svg) | image/svg+xml | Live 1200x630 SVG social/dashboard card |
GET [https://crypto-winter.xyz/crypto-winter/](https://crypto-winter.xyz/crypto-winter/) | text/html | Live Crypto Winter Index dashboard |

### cURL

```shell
# Latest live snapshot
curl -s https://crypto-winter.xyz/api/crypto-winter-index

# Historical time series
curl -s https://crypto-winter.xyz/api/crypto-winter-index/history
```

### Python (Zero Dependencies)

```python
import json
import urllib.request

URL = "https://crypto-winter.xyz/api/crypto-winter-index"

with urllib.request.urlopen(URL, timeout=15) as resp:
    data = json.loads(resp.read().decode("utf-8"))

factors = data["factors"]
print(f"Score: {data['score']}/100 ({data['regime']})")
print(f"Observed: {data['observed']} | Updated: {data['updated_at']}")
print(f"Cycle Day: {data['cycle_days']} / Hist. Avg {data['historical_avg_duration_days']}d (Peak: {data['cycle_peak_date']})")
print(
    f"BTC: ${factors['btc_price_usd']} (-{factors['btc_drawdown_pct']}%) | "
    f"ETH: ${factors['eth_price_usd']} (-{factors['eth_drawdown_pct']}%) | "
    f"Alts Median: -{factors['alt_median_drawdown_pct']}% | "
    f"Stablecoin Share: {factors['stablecoin_share_pct']}%"
)
```

### JavaScript / TypeScript (Fetch API)

```javascript
const res = await fetch("https://crypto-winter.xyz/api/crypto-winter-index");
if (!res.ok) throw new Error(`HTTP ${res.status}`);

const data = await res.json();
const { score, regime, cycle_days, cycle_peak_date, factors, updated_at } = data;

console.log({
  score,
  regime,
  cycle_days,
  cycle_peak_date,
  btc_drawdown_pct: factors.btc_drawdown_pct,
  eth_drawdown_pct: factors.eth_drawdown_pct,
  alt_median_drawdown_pct: factors.alt_median_drawdown_pct,
  stablecoin_share_pct: factors.stablecoin_share_pct,
  green_24h_breadth_pct: factors.green_24h_breadth_pct,
  updated_at,
});
```

### JSON Payload Fields

The /api/crypto-winter-index endpoint returns:

- Top-level metadata & score: name, url, badge_url, og_png_url, history_url, observed, score, scale, regime_key, regime, regime_labels, accent, updated_at, cycle_peak_date, cycle_days, historical_avg_duration_days
- factors: btc_price_usd, btc_change_24h_pct, btc_drawdown_pct, eth_price_usd, eth_change_24h_pct, eth_drawdown_pct, alt_median_drawdown_pct, stablecoin_share_pct, green_24h_breadth_pct, assets_tracked, xaut_price_usd, xaut_change_24h_pct
- historical_winters: array of historical cycle objects (cycle, btc_drawdown_pct, duration_months, trigger)

## Embed Snippets

### Markdown — Live SVG Shield Badge

```markdown
[![Crypto Winter Index](https://crypto-winter.xyz/badge/crypto-winter-index.svg)](https://crypto-winter.xyz/)
```

### Markdown — Live 1200×630 PNG Card

```markdown
[![Crypto Winter Index Live Card](https://crypto-winter.xyz/og/crypto-winter-index.png)](https://crypto-winter.xyz/crypto-winter/)
```

### HTML — Live SVG Shield Badge

```html
<a href="https://crypto-winter.xyz/" target="_blank" rel="noopener noreferrer">
  <img
    src="https://crypto-winter.xyz/badge/crypto-winter-index.svg"
    alt="Crypto Winter Index Live Status Badge"
    height="24"
  />
</a>
```

### HTML — Live 1200×630 Dashboard Card (PNG or SVG)

```html
<a href="https://crypto-winter.xyz/crypto-winter/" target="_blank" rel="noopener noreferrer">
  <img
    src="https://crypto-winter.xyz/og/crypto-winter-index.png"
    alt="Crypto Winter Index Live Market Telemetry Card"
    width="1200"
    height="630"
    style="max-width: 100%; height: auto; border-radius: 12px;"
    loading="lazy"
  />
</a>
```

(Swap .png for .svg using [https://crypto-winter.xyz/og/crypto-winter-index.svg](https://crypto-winter.xyz/og/crypto-winter-index.svg) if you prefer a lightweight vector card.)

## TradingView Indicator (Pine Script v5)

Paste the script below into TradingView's Pine Editor on any BTCUSD / BTCUSDT chart. It plots Bitcoin peak-to-trough drawdown against the $126,198 cycle ATH benchmark (or optional rolling ATH) and shades the Bull, Neutral, Thaw, Winter, and Deep Winter stress bands aligned with the btc_comp = clamp((btc_dd / 80) * 100) normalization used on crypto-winter.xyz.

```
//@version=5
indicator(
    "Crypto Winter Index — BTC Drawdown Zones (crypto-winter.xyz)",
    shorttitle="CWI BTC Drawdown",
    overlay=false,
    precision=1
)

// Inputs aligned with https://crypto-winter.xyz/crypto-winter/
athBenchmark  = input.float(126198.0, "BTC Cycle ATH Benchmark (USD)", minval=1.0, step=100.0)
useRollingAth = input.bool(false, "Use Rolling Chart ATH Instead of $126,198 Benchmark")
showTable     = input.bool(true, "Show Telemetry Summary Table")

// Peak reference and peak-to-trough drawdown (%)
var float rollingAth = high
rollingAth := math.max(rollingAth, high)

peakPrice   = useRollingAth ? rollingAth : athBenchmark
drawdownPct = math.min(99.0, math.max(0.0, (1.0 - close / peakPrice) * 100.0))

// BTC factor stress score (0-100): matches service/crypto_winter_index.py (saturates at 80% drawdown)
btcStress = math.min(100.0, math.max(0.0, (drawdownPct / 80.0) * 100.0))

// Equivalent BTC drawdown cutoffs corresponding to CWI regime floors (70 / 55 / 40 / 25 / 0 on 80% scale)
// 70 -> 56.0% DD | 55 -> 44.0% DD | 40 -> 32.0% DD | 25 -> 20.0% DD
cDeepWinter = #38bdf8
cWinter     = #60a5fa
cThaw       = #6ce2ff
cNeutral    = #34d399
cBull       = #22c55e

zoneLabel = btcStress >= 70.0 ? "Deep Crypto Winter" :
            btcStress >= 55.0 ? "Crypto Winter" :
            btcStress >= 40.0 ? "Late-Winter Thaw" :
            btcStress >= 25.0 ? "Neutral Cycle" : "Bull Expansion"

zoneColor = btcStress >= 70.0 ? cDeepWinter :
            btcStress >= 55.0 ? cWinter :
            btcStress >= 40.0 ? cThaw :
            btcStress >= 25.0 ? cNeutral : cBull

// Drawdown zone boundaries
hMax     = hline(100.0, "100% Ceiling", color=color.new(color.gray, 90), linestyle=hline.style_dotted)
hDeep    = hline(56.0,  "Deep Winter (56% DD / 70 Stress)", color=color.new(cDeepWinter, 45), linestyle=hline.style_dashed)
hWinter  = hline(44.0,  "Crypto Winter (44% DD / 55 Stress)", color=color.new(cWinter, 45), linestyle=hline.style_dashed)
hThaw    = hline(32.0,  "Late-Winter Thaw (32% DD / 40 Stress)", color=color.new(cThaw, 50), linestyle=hline.style_dashed)
hNeutral = hline(20.0,  "Neutral / Bull (20% DD / 25 Stress)", color=color.new(cBull, 50), linestyle=hline.style_dashed)
hZero    = hline(0.0,   "0% ATH", color=color.new(color.gray, 60), linestyle=hline.style_solid)

// Zone shading
fill(hMax,     hDeep,    color=color.new(cDeepWinter, 86), title="Deep Winter Zone")
fill(hDeep,    hWinter,  color=color.new(cWinter, 86),     title="Crypto Winter Zone")
fill(hWinter,  hThaw,    color=color.new(cThaw, 88),       title="Late-Winter Thaw Zone")
fill(hThaw,    hNeutral, color=color.new(cNeutral, 90),    title="Neutral Cycle Zone")
fill(hNeutral, hZero,    color=color.new(cBull, 88),       title="Bull Expansion Zone")

// Main drawdown plot
plot(drawdownPct, title="BTC Peak-to-Trough Drawdown (%)", color=zoneColor, linewidth=2)

// Compact HUD table
var table hud = table.new(position.top_right, 2, 5, bgcolor=color.new(#091324, 10), border_color=color.new(#3872a8, 40), border_width=1)
if showTable and barstate.islast
    table.cell(hud, 0, 0, "Crypto Winter Index", text_color=#9be4ff, text_size=size.small, text_halign=text.align_left)
    table.cell(hud, 1, 0, "crypto-winter.xyz", text_color=#9be4ff, text_size=size.small, text_halign=text.align_right)
    table.cell(hud, 0, 1, "Zone (BTC Factor)", text_color=#cbd5e1, text_size=size.small, text_halign=text.align_left)
    table.cell(hud, 1, 1, zoneLabel, text_color=zoneColor, text_size=size.small, text_halign=text.align_right)
    table.cell(hud, 0, 2, "BTC Drawdown", text_color=#cbd5e1, text_size=size.small, text_halign=text.align_left)
    table.cell(hud, 1, 2, "-" + str.tostring(drawdownPct, "0.0") + "%", text_color=zoneColor, text_size=size.small, text_halign=text.align_right)
    table.cell(hud, 0, 3, "BTC Stress (35% wt)", text_color=#cbd5e1, text_size=size.small, text_halign=text.align_left)
    table.cell(hud, 1, 3, str.tostring(btcStress, "0.0") + " / 100", text_color=#f2f9ff, text_size=size.small, text_halign=text.align_right)
    table.cell(hud, 0, 4, "Peak Ref (USD)", text_color=#cbd5e1, text_size=size.small, text_halign=text.align_left)
    table.cell(hud, 1, 4, "$" + str.tostring(peakPrice, "#,###"), text_color=#f2f9ff, text_size=size.small, text_halign=text.align_right)
```

## License & Citation

This project, its telemetry methodology, and its public API outputs are licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) license: https://creativecommons.org/licenses/by/4.0/.

You are free to share, embed, and adapt the data and visuals for commercial or non-commercial use with attribution linking back to [https://crypto-winter.xyz/](https://crypto-winter.xyz/).

### Plain-Text Attribution

```
Source: Crypto Winter Index (https://crypto-winter.xyz/crypto-winter/), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
```

### BibTeX

```
@misc{crypto_winter_index,
  title        = {Crypto Winter Index: Live Cryptocurrency Market Cycle and Drawdown Telemetry},
  author       = {{Crypto Winter Index}},
  howpublished = {\url{https://crypto-winter.xyz/crypto-winter/}},
  note         = {Open JSON API: https://crypto-winter.xyz/api/crypto-winter-index. Licensed under CC BY 4.0.}
}
```
