'use strict';
// D1-SLICE verifier: battery V0-V5, fail-closed, deterministic.
const { H, Hraw } = require('./engine.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const mex = (s) => { let g = 0; while (s.has(g)) g++; return g; };
// claimed D1 value at offset k (k>=1) for family X (sum s, min mu)
function d1claim(s, X, k) {
  const mu = X[X.length - 1];
  const allOnes = X.every(x => x === 1);
  if (s % 2 === 1) {
    if (allOnes) return (s >= 3 && k === 2) ? 2 : 1;
    const onefree = mu >= 2;
    if (!onefree) return 1;
    return (k % 2 === 1 && k <= mu - 1) ? 0 : 1;
  } else {
    const free12 = mu >= 3;
    if (!free12) return 0;
    return (k % 2 === 0 && k <= mu - 1) ? 1 : 0;
  }
}
let bad = 0, n = 0; const fails = [];
function chk(tag, cond, info) { n++; if (!cond) { bad++; if (fails.length < 20) fails.push(tag + ' ' + info); } }
const audit = { v0: 0, v1: 0, v2: 0, v3: 0, v4: 0, v5: 0, fails: [] };
// V0: d1-slice claim, s=1..14 all families, k=1..16
for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
  const v = H(s + k, X, s - 1);
  chk('V0', v === d1claim(s, X, k), 's=' + s + ' X=[' + X.join(',') + '] k=' + k + ' got=' + v + ' exp=' + d1claim(s, X, k));
  audit.v0++;
}
// V1: column-(e) reduction: engine col value === mex{p, 1^engineD1}, s=1..12, k=2..16
for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 2; k <= 16; k++) {
  const col = H(s + k, X, s);
  const p = (s + 1) % 2;
  const d1 = H(s + k - 1, X, s - 1);
  const red = mex(new Set([p, 1 ^ d1]));
  chk('V1', col === red, 's=' + s + ' X=[' + X.join(',') + '] k=' + k + ' col=' + col + ' red=' + red);
  audit.v1++;
}
// V2: column-(e) exact law (claim): col=2 iff (s odd: 1free & k even & k<=mu) / (s even: free12 & k odd & k<=mu); else 1/0
let defO = 0, defE = 0;
for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 2; k <= 16; k++) {
  const col = H(s + k, X, s);
  const mu = X[X.length - 1];
  const sOdd = s % 2 === 1;
  const isDef = sOdd ? (mu >= 2 && k % 2 === 0 && k <= mu) : (mu >= 3 && k % 2 === 1 && k <= mu);
  const exp = sOdd ? (isDef ? 2 : 1) : (isDef ? 2 : 0);
  chk('V2', col === exp, 's=' + s + ' X=[' + X.join(',') + '] k=' + k + ' col=' + col + ' exp=' + exp);
  if (s <= 12 && k <= 8) { if (isDef) { if (sOdd) defO++; else defE++; } }
  audit.v2++;
}
audit.defO = defO; audit.defE = defE;
chk('V2-count', defO === 41 && defE === 30, 'defO=' + defO + ' defE=' + defE);
// V3: Hraw cross-check on a subset (s<=8, k<=10)
for (let s = 1; s <= 8; s++) for (const X of parts(s)) for (let k = 1; k <= 10; k++) {
  const a = H(s + k, X, s - 1), b = Hraw(s + k, X, s - 1);
  chk('V3', a === b, 's=' + s + ' X=[' + X.join(',') + '] k=' + k + ' H=' + a + ' Hraw=' + b);
  audit.v3++;
}
// V4: all-ones exception detail: s odd [1^s]: d1 k=2 -> 2, k!=2 -> 1; s even [1^s]: all 0
for (let s = 1; s <= 14; s++) {
  const X = new Array(s).fill(1);
  for (let k = 1; k <= 16; k++) {
    const v = H(s + k, X, s - 1);
    const exp = s % 2 === 1 ? ((s >= 3 && k === 2) ? 2 : 1) : 0;
    chk('V4', v === exp, 's=' + s + ' k=' + k + ' got=' + v + ' exp=' + exp);
    audit.v4++;
  }
}
// V5: tamper checks (each tampered claim must produce violations > 0 when substituted)
let t1 = 0, t2 = 0, t3 = 0;
for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++) {
  const v = H(s + k, X, s - 1);
  const mu = X[X.length - 1];
  // T1: drop the k<=mu-1 cutoff (claim defect at ALL matching parity k)
  const tam1 = (s % 2 === 1) ? (mu >= 2 ? (k % 2 === 1 ? 0 : 1) : (X.every(x=>x===1) ? (k===2?2:1) : 1)) : (mu >= 3 ? (k % 2 === 0 ? 1 : 0) : 0);
  if (tam1 !== v) t1++;
  // T2: parity flip of defect condition
  const tam2 = (s % 2 === 1) ? (mu >= 2 ? (k % 2 === 0 && k <= mu - 1 ? 0 : 1) : (X.every(x=>x===1) ? (k===2?2:1) : 1)) : (mu >= 3 ? (k % 2 === 1 && k <= mu - 1 ? 1 : 0) : 0);
  if (tam2 !== v) t2++;
  // T3: min-part threshold off by one (k <= mu instead of mu-1)
  const tam3 = (s % 2 === 1) ? (mu >= 2 ? (k % 2 === 1 && k <= mu ? 0 : 1) : (X.every(x=>x===1) ? (k===2?2:1) : 1)) : (mu >= 3 ? (k % 2 === 0 && k <= mu ? 1 : 0) : 0);
  if (tam3 !== v) t3++;
  audit.v5++;
}
audit.tamper = { t1_no_cutoff: t1, t2_parity_flip: t2, t3_threshold_plus1: t3 };
chk('V5a', t1 > 0 && t2 > 0 && t3 > 0, 'tamper counts zero');
console.log(JSON.stringify({ bad, total: n, audit, fails }, null, 1));
process.exit(bad === 0 ? 0 : 1);
