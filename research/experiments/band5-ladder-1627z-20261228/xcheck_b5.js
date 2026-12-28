// xcheck_b5.js - independent JS cross-check for Theorem B5: js engine
// (865b2f71 mirror, empty-fiber shortcut) + independently transcribed law port.
// Confirms the law holds in BOTH engine lineages (py raw 952fcdae / js
// shortcut 865b2f71) - in-domain cells agree.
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
// independent law transcription (Theorem B5 class table)
function lawB5(R, X) {
  if (R === 1) return 1;
  if (R === 2) return 0;
  if (R === 3) return 1;
  if (R === 4) return X.every(x => x === 1) ? 1 : 0;
  const par = R % 2;
  const ones = X.filter(x => x === 1).length;
  if (ones === 0) {
    if (Math.min(...X) >= 3) return 1;
    if (Math.max(...X) === 2) return 0;
    return 2 * par;
  }
  if (ones === 1) {
    if (!X.includes(2)) return 0;
    if (X.length === 3 && X[0] === 2 && X[1] === 2) return 0;
    return 2 * par;
  }
  const body = X.slice(0, X.length - ones);
  if (body.length === 2 && body[0] === 2 && body[1] === 2) return 2 * par;
  if (body.length === 1 && body[0] === 3) return 2 * par;
  return 1;
}
const smax = parseInt(process.argv[2] || '20', 10);
let bad = 0, total = 0;
const bads = [];
for (let s = 1; s <= smax; s++) {
  for (const X of partitions(s)) {
    for (let R = 1; R <= s; R++) {
      const v = H(R, X, R - 5);
      const l = lawB5(R, X);
      total++;
      if (v !== l) { bad++; if (bads.length < 10) bads.push(`s=${s} X=[${X}] R=${R} eng=${v} law=${l}`); }
    }
  }
}
console.log(`xcheck_b5.js (js engine 865b2f71 mirror): s<=${smax}: ${total} cell-checks, bad=${bad}`);
for (const b of bads) console.log('  ' + b);
process.exit(bad === 0 ? 0 : 1);
