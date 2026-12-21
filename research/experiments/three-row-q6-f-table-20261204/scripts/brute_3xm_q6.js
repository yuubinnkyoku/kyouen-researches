// brute_3xm_q6.js — direct enumeration control: count row-full (5 stones/row)
// configs on 3 x m containing no full catalog 6-point circle. No IE, no pools.
// Usage: node brute_3xm_q6.js <census_w3.json> <m1,m2,...>
'use strict';
const fs = require('fs');
const census = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const ms = process.argv[3].split(',').map(Number);
const ALL_TYPES = census.A.types;
function compute(m) {
  const types = ALL_TYPES.filter(t => Math.max(...t) <= m - 1);
  const circles = [];
  for (const t of types) {
    const C = Math.max(...t);
    for (let s = C; s <= 2 * (m - 1) - C; s += 2)
      circles.push([0, 1, 2].map(r => [(s - t[r]) / 2, (s + t[r]) / 2]));
  }
  // all 5-subsets per row as bitmasks
  const subs = [];
  const rec = (start, left, cur) => {
    if (left === 0) { subs.push(cur.reduce((a, x) => a | (1 << x), 0)); return; }
    for (let x = start; x <= m - left; x++) { cur.push(x); rec(x + 1, left - 1, cur); cur.pop(); }
  };
  rec(0, 5, []);
  // per circle: row masks
  const cm = circles.map(c => c.map(row => row.reduce((a, x) => a | (1 << x), 0)));
  let cnt = 0n;
  for (const S0 of subs) for (const S1 of subs) for (const S2 of subs) {
    let ok = true;
    for (let ci = 0; ci < cm.length && ok; ci++)
      if ((cm[ci][0] & S0) === cm[ci][0] && (cm[ci][1] & S1) === cm[ci][1] && (cm[ci][2] & S2) === cm[ci][2]) ok = false;
    if (ok) cnt++;
  }
  return { m, N: circles.length, brute: cnt.toString() };
}
console.log(JSON.stringify(ms.map(compute)));
