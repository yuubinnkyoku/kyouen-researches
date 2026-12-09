'use strict';
// zeroj_scan.js — zeroJ の P4(k,c) = 0 の整数解の広域スキャン
// P4(k,c) = 64k⁴ −120k³c +100k²c² −44kc³ +8c⁴ −56kc +56k² +20c² +12
// 実零点集合は t=k/c ∈ (1/2, t₀≈0.6116) 方向の漸近分枝を持つので、
// スキャン範囲を明示的な m 上限として記録する。
const R = parseInt(process.argv[2] || '1000', 10);
function P4(k, c) {
  return 64n*k**4n - 120n*k**3n*c + 100n*k*k*c*c - 44n*k*c**3n + 8n*c**4n
       - 56n*k*c + 56n*k*k + 20n*c*c + 12n;
}
let zeros = [];
for (let k = -R; k <= R; k++) {
  for (let c = -R; c <= R; c++) {
    if (P4(BigInt(k), BigInt(c)) === 0n) zeros.push([k, c]);
  }
}
console.log(`scan |k|,|c| <= ${R}: ${zeros.length} integer zeros`);
if (zeros.length) console.log(JSON.stringify(zeros.slice(0, 20)));
// 最小 |P4| の位置も記録（分枝の通過を確認）
let best = null;
for (let k = -60; k <= 60; k++) for (let c = -60; c <= 60; c++) {
  const v = P4(BigInt(k), BigInt(c));
  const a = v < 0n ? -v : v;
  if (!best || a < best[0]) best = [a, k, c];
}
console.log(`min |P4| on [-60,60]^2: ${best[0]} at (k,c)=(${best[1]},${best[2]})`);
