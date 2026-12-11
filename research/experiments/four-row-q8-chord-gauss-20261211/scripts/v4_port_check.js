#!/usr/bin/env node
// v4_port_check.js — K2140 アメンド 4 の V4（s-組全枚挙 |s| ≤ 301）の JS 直接移植。
// 出版 Python (verify_equal_sum_family.py V4) と同じ規約・同じ 48 個（fam1=16, fam2=32）を再現するか。
// 用法: node v4_port_check.js [L=301]
'use strict';
const L = Number(process.argv[2] || 301);
const odds = [];
for (let s = -L; s <= L; s++) if (s % 2 !== 0) odds.push(s);
const sq = new Map();
for (const s of odds) sq.set(s, s * s);
const tuples = [];
for (const s2 of odds) {
  for (const s1 of odds) {
    const v = 2 * sq.get(s1) - 8 - sq.get(s2);
    if (v <= 0) continue;
    let r = Math.floor(Math.sqrt(v));
    if (r * r !== v) continue;
    if (r % 2 === 0 || r > L) continue;
    for (const s0 of [r, -r]) {
      const v3 = 2 * sq.get(s2) - 8 - sq.get(s1);
      if (v3 <= 0) continue;
      let r3 = Math.floor(Math.sqrt(v3));
      if (r3 * r3 !== v3) continue;
      if (r3 % 2 === 0 || r3 > L) continue;
      for (const s3 of [r3, -r3]) tuples.push([s0, s1, s2, s3]);
    }
  }
}
const key = (t) => t.join(',');
const absSorted = (t) => t.map(Math.abs).sort((a, b) => a - b).join(',');
const famCount = new Map();
for (const t of tuples) {
  const k = absSorted(t);
  famCount.set(k, (famCount.get(k) || 0) + 1);
}
console.log('L=' + L);
console.log('total s-tuples: ' + tuples.length);
for (const [k, c] of [...famCount.entries()].sort((a, b) => b[1] - a[1])) {
  console.log('  |s|=' + k + ' : ' + c + ' tuples');
}
const expect48 = L === 301 && tuples.length === 48;
console.log(expect48 ? 'PASS (48 at L=301, matches published V4)' : (L === 301 ? 'FAIL (expected 48)' : 'info'));
