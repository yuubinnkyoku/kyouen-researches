#!/usr/bin/env node
// brute.js — 第3族探索の基準（遅いが単純）実装。
// 系: 整数全8点共円（等弦和族）⟺ 奇数 0 でない s_0..s_3 が
//   s_0² = 2s_1² − s_2² − 8,   s_3² = 2s_2² − s_1² − 8
// を満たす（第2差分 −8）。max|s_h| ≤ L を全列挙。
// 逆順対称性 (s0,s1,s2,s3)→(s3,s2,s1,s0) があるので s_1 ≤ s_2 に制限して
// 各 |s| 族をちょうど1回（回文族は自分自身）列挙する。
// 用法: node brute.js L
'use strict';
const L = Number(process.argv[2] || 301);
function isqrt(v) {
  let r = Math.floor(Math.sqrt(v));
  while (r * r > v) r--;
  while ((r + 1) * (r + 1) <= v) r++;
  return r;
}
const t0 = Date.now();
const sols = [];
let pairs = 0;
for (let s1 = 3; s1 <= L; s1 += 2) {
  const s1sq = s1 * s1;
  const hi = Math.floor(Math.sqrt(2 * s1sq - 9)); // s0² ≥ 1
  for (let s2 = s1; s2 <= Math.min(hi, L); s2 += 2) {
    pairs++;
    const v0 = 2 * s1sq - s2 * s2 - 8;
    if (v0 < 1) continue;
    const r0 = isqrt(v0);
    if (r0 * r0 !== v0 || r0 % 2 === 0 || r0 > L) continue;
    const v3 = 2 * s2 * s2 - s1sq - 8;
    if (v3 < 1) continue;
    const r3 = isqrt(v3);
    if (r3 * r3 !== v3 || r3 % 2 === 0 || r3 > L) continue;
    sols.push([r0, s1, s2, r3]);
  }
}
const dt = (Date.now() - t0) / 1000;
console.log('brute L=' + L + ' pairs=' + pairs + ' solutions=' + sols.length + ' time=' + dt.toFixed(1) + 's');
for (const s of sols) console.log('  SOL |s|=(' + s.join(',') + ')');
