"""Zero-dependency Python client for the live Crypto Winter Index API."""
import json
import urllib.request

URL = "https://crypto-winter.xyz/api/crypto-winter-index"
req = urllib.request.Request(URL, headers={"User-Agent": "crypto-winter-index-oss/1.0"})
with urllib.request.urlopen(req, timeout=10) as resp:
    data = json.loads(resp.read().decode("utf-8"))

print(f"Crypto Winter Index: {data['score']}/100 ({data['regime']})")
print(f"Cycle Day: {data.get('cycle_days')} since {data.get('cycle_peak_date')}")
f = data.get("factors", {})
print(f"BTC: ${f.get('btc_price_usd')} (-{f.get('btc_drawdown_pct')}%) | ETH: ${f.get('eth_price_usd')} (-{f.get('eth_drawdown_pct')}%) | Alts: -{f.get('alt_median_drawdown_pct')}%")
