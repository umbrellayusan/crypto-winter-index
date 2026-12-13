// Zero-dependency Node.js 18+ client for the live Crypto Winter Index API.
const res = await fetch("https://crypto-winter.xyz/api/crypto-winter-index");
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const data = await res.json();
console.log(`Crypto Winter Index: ${data.score}/100 (${data.regime}) — Day ${data.cycle_days}`);
console.log(data.factors);
