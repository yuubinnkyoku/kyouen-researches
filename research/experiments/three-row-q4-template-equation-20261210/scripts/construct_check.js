// construct_check.js: direct construction of (1,2,2)/(2,2,1) class keys from
// Pell surface solutions K^2+W^2 = 2u^2-8 (surface_unify.js construction):
//   S = M- = max(-K, u, |W|), x0 = (S+K)/2 (row0 single point),
//   P1 = {(S-u)/2, (S+u)/2} (row1), P2 = {(S+W)/2, (S-W)/2} (row2, W-gauge),
//   span = (M+ + M-)/2, M+ = max(K, u, |W|).
// K = 0 -> 1 class; K > 0 -> 2 classes (x0 = (S+-K)/2).
// Checks the SET of constructed class keys (after min-normalization, rows
// sorted) against the dump's (1,2,2) keys (and row-reversed (2,2,1) mirror),
// for every span <= min(99, M-1). This is the class-key-level bijection
// ("direct construction verification"), stronger than the span-count check.
'use strict';
const fs = require('fs');

function construct(UMAX) {
  const out = new Map(); // cls key -> span
  for (let u = 1; u <= UMAX; u++) for (let K = 0; K <= 2 * UMAX; K++) {
    if ((K - u) % 2 !== 0) continue;
    const W2 = 2 * u * u - 8 - K * K;
    if (W2 <= 0) continue;
    const W = Math.round(Math.sqrt(W2));
    if (W * W !== W2 || (W - u) % 2 !== 0 || W === 0) continue;
    const Mp = Math.max(K, u, W), Mm = Math.max(-K, u, W);
    const sp = (Mp + Mm) / 2;
    if (!Number.isInteger(sp)) continue;
    for (const Ks of (K === 0 ? [0] : [K, -K])) {
      const rows = [[(Mm + Ks) / 2], [(Mm - u) / 2, (Mm + u) / 2], [(Mm + W) / 2, (Mm - W) / 2]];
      let mn = Infinity;
      for (const r of rows) for (const c of r) if (c < mn) mn = c;
      const key = rows.map(r => r.map(c => c - mn).sort((a, b) => a - b).join(',')).join('|');
      if (out.has(key)) throw new Error('duplicate constructed key ' + key);
      out.set(key, sp);
    }
  }
  return out;
}

const M = parseInt(process.argv[3] || '100', 10);
const HI = Math.min(99, M - 1);
const surf = construct(300);
// sanity: constructed spans <=99 must reproduce the published span table
const pub = { 3:4, 8:3, 9:2, 13:2, 15:2, 17:2, 18:2, 19:2, 21:4, 24:2, 30:2, 31:2, 32:2, 33:2, 35:2, 37:2, 43:2, 46:2, 47:4, 48:3, 50:2, 51:2, 53:2, 55:4, 57:4, 63:4, 68:2, 72:2, 73:4, 75:2, 76:2, 80:2, 81:2, 83:2, 87:2, 89:2, 91:2, 93:2, 96:2, 98:2, 99:6 };
const bySpan = new Map();
for (const [k, s] of surf) if (s <= 99) bySpan.set(s, (bySpan.get(s) || 0) + 1);
let pubOk = true;
for (let s = 1; s <= 99; s++) if ((bySpan.get(s) || 0) !== (pub[s] || 0)) { pubOk = false; console.log('  construction span table MISMATCH at ' + s + ': ' + (bySpan.get(s) || 0) + ' vs pub ' + (pub[s] || 0)); }
console.log('constructed (1,2,2) span table <=99 vs published: ' + (pubOk ? 'PASS (' + surf.size + ' classes total, ' + Array.from(bySpan.values()).reduce((a, b) => a + b, 0) + ' with span<=99)' : 'FAIL'));

const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const dump122 = new Map(), dump221 = new Map();
for (const e of d) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  if (prof === '1,2,2') dump122.set(e.cls, e.span);
  if (prof === '2,2,1') dump221.set(e.cls, e.span);
}
// compare sets for spans <= HI
let miss = 0, extra = 0, spanBad = 0, n = 0;
for (const [k, s] of surf) {
  if (s > HI) continue;
  n++;
  if (!dump122.has(k)) { miss++; if (miss <= 5) console.log('  constructed but not in dump: ' + k + ' span=' + s); continue; }
  if (dump122.get(k) !== s) { spanBad++; console.log('  span mismatch at ' + k + ': constructed=' + s + ' dump=' + dump122.get(k)); }
}
for (const [k, s] of dump122) {
  if (s > HI) continue;
  if (!surf.has(k)) { extra++; if (extra <= 5) console.log('  in dump but not constructed: ' + k + ' span=' + s); }
}
console.log('(1,2,2) class-key bijection spans<=' + HI + ': constructed=' + n + ' dump=' + Array.from(dump122.values()).filter(s => s <= HI).length + ' missing=' + miss + ' extra=' + extra + ' spanMismatch=' + spanBad + ' -> ' + (miss === 0 && extra === 0 && spanBad === 0 ? 'PASS' : 'FAIL'));
// mirror: (2,2,1) keys must be exactly the row-reversed constructed keys
let mMiss = 0, mExtra = 0, mSpan = 0;
const revKey = (k) => { const r = k.split('|'); return r[2] + '|' + r[1] + '|' + r[0]; };
for (const [k, s] of surf) {
  if (s > HI) continue;
  const rk = revKey(k);
  if (!dump221.has(rk)) { mMiss++; if (mMiss <= 5) console.log('  mirror missing: ' + rk); continue; }
  if (dump221.get(rk) !== s) { mSpan++; }
}
for (const [k, s] of dump221) {
  if (s > HI) continue;
  const fwd = revKey(k);
  if (!surf.has(fwd)) { mExtra++; if (mExtra <= 5) console.log('  mirror extra: ' + k); }
}
console.log('(2,2,1) mirror class-key bijection spans<=' + HI + ': missing=' + mMiss + ' extra=' + mExtra + ' spanMismatch=' + mSpan + ' -> ' + (mMiss === 0 && mExtra === 0 && mSpan === 0 ? 'PASS' : 'FAIL'));
