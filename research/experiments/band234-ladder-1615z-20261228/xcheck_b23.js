// xcheck_b23.js - independent JS cross-check: js engine (865b2f71 mirror, empty-fiber
// shortcut) + independently transcribed law port. Confirms the laws hold in BOTH
// engine lineages (py raw 952fcdae / js shortcut 865b2f71) - in-domain cells agree.
'use strict';
const memo = new Map();
function norm(X) { return X.slice().sort((a, b) => b - a); }
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }
function H(R, X, z) {
  if (R === 0) return 0;
  if (X.length === 0) return 0; // empty-fiber shortcut (865b2f71 lineage)
  const key = R + '|' + X.join(',') + '|' + z;
  const hit = memo.get(key);
  if (hit !== undefined) return hit;
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(H(R - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))), z));
    else opts.add(H(R - 1, norm(X.slice(0, i).concat(X.slice(i + 1))), z + 1));
  }
  if (z >= 1) opts.add(1 ^ H(R - 1, X, z - 1));
  const v = mex(opts);
  memo.set(key, v);
  return v;
}
function partitions(s) {
  const out = [];
  (function rec(rem, mx, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    for (let x = Math.min(mx, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return out;
}
const has1 = X => X.includes(1);
const hasge2 = X => X.some(x => x >= 2);
const lawB2 = (R, X) => R === 1 ? 1 : (has1(X) ? 2 * (R % 2) : 0);
function lawB3(R, X) {
  if (R === 1) return 1;
  if (R === 2) return 0;
  if (has1(X)) return hasge2(X) ? 2 * (R % 2) : 0;
  return 1;
}
function lawB4(R, X) {
  if (R === 1) return 1;
  if (R === 2) return 0;
  if (R === 3) return 1;
  const r1 = X.filter(x => x === 1).length;
  if (!has1(X)) return X.includes(2) ? 2 * (R % 2) : 0;
  if (!hasge2(X)) return 2 * (R % 2);
  if (r1 === 1) return 1;
  if (X.every(x => x === 1 || x === 2) && X.filter(x => x === 2).length === 1) return 1;
  return 2 * (R % 2);
}
const smax = parseInt(process.argv[2] || '16', 10);
let bad = 0, total = 0;
const bads = [];
for (let s = 1; s <= smax; s++) {
  for (const X of partitions(s)) {
    for (let R = 1; R <= s; R++) {
      const checks = [[H(R, X, R - 2), lawB2(R, X)], [H(R, X, R - 3), lawB3(R, X)], [H(R, X, R - 4), lawB4(R, X)]];
      total += 3;
      checks.forEach(([v, l], i) => {
        if (v !== l) { bad++; if (bads.length < 10) bads.push(`B${i + 2} s=${s} X=[${X}] R=${R} eng=${v} law=${l}`); }
      });
    }
  }
}
console.log(`xcheck_b23.js (js engine 865b2f71 mirror): s<=${smax}: ${total} cell-checks, bad=${bad}`);
for (const b of bads) console.log('  ' + b);
process.exit(bad === 0 ? 0 : 1);
