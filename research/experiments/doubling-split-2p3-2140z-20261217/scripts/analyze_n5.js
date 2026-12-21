#!/usr/bin/env node
// analyze_n5.js — spans + Lemma A (parity-fixity) verification for the census
// 5-point primitive classes. Lemma A: on a class circle at k ≡ 0 mod 4 (M odd),
// the coordinate where w0 is odd is parity-constant across all points; the
// K2598 \"(x−y)-parity split\" is exactly the free coordinate's parity split.
'use strict';
const fs = require('fs');
const KMAX = parseInt(process.argv[2] || '128', 10);
const MMAX = parseInt(process.argv[3] || '2000000', 10);
const IN = process.argv[4] || 'census-n5.jsonl';

// reuse census functions
const { repsOf } = require('./census_2p3.js');

const lines = fs.readFileSync(IN, 'utf8').trim().split('\n').map(JSON.parse);
let lemmaAFail = 0, checked = 0;
const rows = [];
for (const rec of lines) {
  const { k, M, r } = rec;
  const reps = repsOf(M).filter(([x, y]) => ((x % k) + k) % k === r[0] && ((y % k) + k) % k === r[1]);
  if (reps.length !== 5) throw new Error('rep count mismatch ' + JSON.stringify(rec));
  const w0x = (-r[0]) % k, w0y = (-r[1]) % k; // JS % keeps sign; r in [0,k) so -r in (-k,0]; fix:
  const W0x = ((-r[0]) % k + k) % k, W0y = ((-r[1]) % k + k) % k;
  const pts = reps.map(([x, y]) => [(x + W0x) / k, (y + W0y) / k]);
  for (const [px, py] of pts) if (!Number.isInteger(px) || !Number.isInteger(py)) throw new Error('non-integer point');
  // Lemma A
  checked++;
  const wOddX = W0x % 2 === 1, wOddY = W0y % 2 === 1;
  if (wOddX === wOddY) throw new Error('w0 parity not mixed ' + JSON.stringify(rec));
  const fixed = wOddX ? 0 : 1; // coordinate index that must be parity-constant
  const par = ((pts[0][fixed] % 2) + 2) % 2;
  if (pts.some(p => ((p[fixed] % 2) + 2) % 2 !== par)) { lemmaAFail++; console.log('LEMMA A FAIL', JSON.stringify(rec), JSON.stringify(pts)); }
  // span
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  const n0 = rec.n0, n1 = rec.n1;
  const balanced = Math.abs(n0 - n1) <= 1;
  // verify n0/n1 from points: free coordinate = 1-fixed
  const free = 1 - fixed;
  const cnt0 = pts.filter(p => ((p[free] % 2) + 2) % 2 === 0).length;
  const cnt1 = 5 - cnt0;
  const ok = (Math.min(cnt0, cnt1) === Math.min(n0, n1)) && (Math.max(cnt0, cnt1) === Math.max(n0, n1));
  if (!ok) throw new Error('split mismatch from points ' + JSON.stringify(rec) + ' pts=' + JSON.stringify(pts));
  rows.push({ k, M, r, span, n0, n1, balanced, fixedCoord: fixed, pts });
}
// aggregates
const byK = {};
for (const row of rows) {
  const key = row.k;
  byK[key] = byK[key] || { n5: 0, bal: 0, unbal: 0, minSpanBal: Infinity, minSpanUnbal: Infinity, minMUnbal: Infinity };
  const a = byK[key];
  a.n5++;
  if (row.balanced) { a.bal++; a.minSpanBal = Math.min(a.minSpanBal, row.span); }
  else { a.unbal++; a.minSpanUnbal = Math.min(a.minSpanUnbal, row.span); a.minMUnbal = Math.min(a.minMUnbal, row.M); }
}
console.log('LemmaA: checked', checked, 'fails', lemmaAFail);
console.log('k | n5 | balanced | unbalanced | minSpanBal | minSpanUnbal | minMUnbal');
for (const k of Object.keys(byK).map(Number).sort((a, b) => a - b)) {
  const a = byK[k];
  console.log(`${k} | ${a.n5} | ${a.bal} | ${a.unbal} | ${a.minSpanBal === Infinity ? '-' : a.minSpanBal} | ${a.minSpanUnbal === Infinity ? '-' : a.minSpanUnbal} | ${a.minMUnbal === Infinity ? '-' : a.minMUnbal}`);
}
// dump unbalanced with spans for the record
fs.writeFileSync('unbal-with-span.jsonl', rows.filter(r => !r.balanced).map(r => JSON.stringify({ k: r.k, M: r.M, r: r.r, span: r.span, n0: r.n0, n1: r.n1, fixedCoord: r.fixedCoord, pts: r.pts })).join('\n') + '\n');
console.log('unbalanced rows with spans:', rows.filter(r => !r.balanced).length);
