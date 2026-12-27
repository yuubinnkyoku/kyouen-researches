'use strict';
// D2-SLICE verifier: batteries X0/X1/V0..V6, fail-closed, deterministic.
// Engine pin: published engine.js sha256 865b2f71... (K3513 pin).
const { H, Hraw } = require('./engine.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const mex = (s) => { let g = 0; while (s.has(g)) g++; return g; };
const minOf = (X) => X[X.length - 1];
const allOnes = (X) => X.every(x => x === 1);

// ---- CLAIM: D2-SLICE LAW (this work, conjecture) ----
// H(s+k; X; s-2), s=sum(X), k>=1.
function d2claim(s, X, k) {
  const base = s % 2 === 1 ? 1 : 0;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s % 2 === 1) return (s >= 3 && k === 1) ? 0 : 1;  // s=1: all 1 (row -1, no C)
    return (s >= 4 && k === 3) ? 2 : 0;                   // s=2: all 0 (row 0, no C)
  }
  if (mu === 1) return base;                               // has-1 non-all-ones: clean
  let T;
  if (X.length === 1) T = s - 3;
  else T = mu - 1 - ((mu % 2 === s % 2) ? 0 : 1);         // largest k<=mu-1, k not â¡ s (mod 2)
  if (k > T || k % 2 === s % 2) return base;
  return (k === mu - 1) ? 2 : (s % 2 === 1 ? 0 : 1);
}
// ---- CLAIM: OFFSET-0 points ----
// off0(d): H(s; X; s-d). d=1: r(X)=1 (K3545 region (b) instance, proved).
function off0claim(s, X, d) {
  if (d === 1) return 1;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s === 1) return 1;
    if (d === 2) return 2 * (s % 2);
    return 0;                                              // d===3, s>=2
  }
  if (mu >= 2) {
    if (d === 2) return 0;
    return s === 2 ? 0 : 1;                                // [2]@2 row -1: no C move
  }
  return 2 * (s % 2);                                      // has-1 non-all-ones
}
// ---- CLAIM: D1-SLICE LAW (K3546, published conjecture) ----
function d1claim(s, X, k) {
  const mu = minOf(X);
  if (s % 2 === 1) {
    if (allOnes(X)) return (s >= 3 && k === 2) ? 2 : 1;
    if (mu === 1) return 1;
    return (k % 2 === 1 && k <= mu - 1) ? 0 : 1;
  } else {
    if (mu <= 2) return 0;
    return (k % 2 === 0 && k <= mu - 1) ? 1 : 0;
  }
}
// ---- proved region values (K3545) ----
const colHead = (sChild) => sChild % 2 === 1 ? 1 : 2;      // region (d): 1 (odd) / 2 (even)
const farField = (sChild) => sChild % 2 === 1 ? 1 : 0;     // region (c)
// column-(e) claim via K3546 proved reduction (k>=2):
function colClaim(sChild, Z, k) {
  if (Z.length === 0) return 0;                            // empty-fiber lemma (K3545)
  if (k === 1) return colHead(sChild);
  return mex(new Set([(sChild + 1) % 2, 1 ^ d1claim(sChild, Z, k - 1)]));
}
// children helpers (mirror engine move enumeration: distinct values)
function aChildren(X) {
  const out = []; const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i]; if (seen.has(x)) continue; seen.add(x);
    if (x >= 2) out.push(X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a));
  }
  return out;
}
const hasOne = (X) => X.includes(1);
const removeOne = (X) => { const i = X.indexOf(1); return X.slice(0, i).concat(X.slice(i + 1)); };

let bad = 0, n = 0; const fails = [];
const audit = { fails: [] };
function chk(tag, cond, info) { n++; if (!cond) { bad++; if (fails.length < 40) fails.push(tag + ' ' + info); } }

// X0: H vs Hraw cross (d2/d1 points and off0 points), s<=9, k<=12
{
  let c = 0;
  for (let s = 1; s <= 9; s++) for (const X of parts(s)) {
    for (let k = 1; k <= 12; k++) {
      chk('X0', H(s + k, X, s - 2) === Hraw(s + k, X, s - 2), `d2 s=${s} X=[${X}] k=${k}`);
      chk('X0', H(s + k, X, s - 1) === Hraw(s + k, X, s - 1), `d1 s=${s} X=[${X}] k=${k}`);
      c += 2;
    }
    for (const d of [1, 2, 3]) {
      chk('X0', H(s, X, s - d) === Hraw(s, X, s - d), `off0 d=${d} s=${s} X=[${X}]`);
      c++;
    }
  }
  audit.x0 = c;
}
// V0: D2 law, s=1..18 all families, k=1..24
{
  let c = 0; let fams = 0;
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) {
    fams++;
    for (let k = 1; k <= 24; k++) {
      const v = H(s + k, X, s - 2);
      chk('V0', v === d2claim(s, X, k), `s=${s} X=[${X.join(',')}] k=${k} got=${v} exp=${d2claim(s, X, k)}`);
      c++;
    }
  }
  audit.v0 = { points: c, families: fams };
}
// V1: OFFSET-0 law (d=1,2,3), s=1..18 all families
{
  let c = 0;
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) for (const d of [1, 2, 3]) {
    const v = H(s, X, s - d);
    chk('V1', v === off0claim(s, X, d), `d=${d} s=${s} X=[${X.join(',')}] got=${v} exp=${off0claim(s, X, d)}`);
    c++;
  }
  audit.v1 = c;
}
// V2: D2 reduction identity (engine values at classified child coordinates), s=1..14, k=1..16
{
  let c = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 2));       // D1 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 1));           // column point of Z at offset k
    if (s >= 3) opts.add(1 ^ H(s + k - 1, X, s - 3));                     // d3 slice offset k-1 (k>=2) / off0_d3 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 2);
    chk('V2', v === red, `s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`);
    c++;
  }
  audit.v2 = c;
}
// V3: D1 claim step-rewrite from {D2 claim, OFF0 claim, proved regions, D1 claim of children} ONLY. s=1..14, k=1..16
{
  let steps = 0, holes = 0, mism = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(colClaim(s - 1, Y, k));        // column point of child Y (sum s-1) at offset k
    if (hasOne(X)) {
      const Z = removeOne(X);
      opts.add(Z.length === 0 ? 0 : farField(s - 1));                     // region (c) of child / empty-fiber
    }
    if (s >= 2) opts.add(1 ^ (k >= 2 ? d2claim(s, X, k - 1) : off0claim(s, X, 2)));
    const red = mex(opts);
    const cl = d1claim(s, X, k);
    steps++;
    if (red !== cl) { mism++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); bad++; }
  }
  audit.v3 = { steps, holes, mismatches: mism };
  chk('V3-holes', holes === 0, 'holes');
}
// V4: D2 claim step-rewrite from {D1 claims, OFF0 claim, proved regions} + engine d3 (the obstruction). s=1..14, k=1..16
{
  let steps = 0, mism = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d1claim(s - 1, Y, k));          // D1 point of child Y at offset k
    if (hasOne(X)) opts.add(colClaim(s - 1, removeOne(X), k));            // column point of Z at offset k
    if (s >= 3) opts.add(1 ^ (k >= 2 ? H(s + k - 1, X, s - 3) : off0claim(s, X, 3)));
    const red = mex(opts);
    const cl = d2claim(s, X, k);
    steps++;
    if (red !== cl) { mism++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); bad++; }
  }
  audit.v4 = { steps, mismatches: mism };
}
// V5: published-agreement (K3522 SZ + K3523 J corollaries): has-1 non-all-ones base values
{
  let c = 0;
  for (let s = 4; s <= 18; s += 2) for (const X of parts(s)) {
    if (minOf(X) !== 1 || allOnes(X)) continue;
    for (let k = 1; k <= 24; k++) { chk('V5e', H(s + k, X, s - 2) === 0, `s=${s} X=[${X.join(',')}] k=${k}`); c++; }
  }
  for (let s = 5; s <= 17; s += 2) for (const X of parts(s)) {
    if (minOf(X) !== 1 || allOnes(X)) continue;
    for (let k = 1; k <= 24; k++) { chk('V5o', H(s + k, X, s - 2) === 1, `s=${s} X=[${X.join(',')}] k=${k}`); c++; }
  }
  audit.v5 = c;
}
// V6: TAMPER variants on the D2 claim (each must produce >0 violations), s=1..12, k=1..12
{
  const t = { nocut: 0, parflip: 0, thrp1: 0, no2: 0, baseflip: 0 };
  for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++) {
    const v = H(s + k, X, s - 2);
    const mu = minOf(X); const ao = allOnes(X); const base = s % 2 === 1 ? 1 : 0;
    if (ao || mu === 1) continue;                          // tamper the 1-free defect structure only
    const Tn = X.length === 1 ? s - 3 : mu - 1 - ((mu % 2 === s % 2) ? 0 : 1);
    const defectPar = (k % 2 !== s % 2);
    // T1: drop cutoff
    const c1 = defectPar ? ((k === mu - 1) ? 2 : (s % 2 === 1 ? 0 : 1)) : base;
    if (c1 !== v) t.nocut++;
    // T2: parity flip
    const c2 = (k % 2 === s % 2 && k <= Tn) ? ((k === mu - 1) ? 2 : (s % 2 === 1 ? 0 : 1)) : base;
    if (c2 !== v) t.parflip++;
    // T3: threshold mu-1 -> mu+1
    const T3 = X.length === 1 ? s - 1 : mu + 1 - ((mu % 2 === s % 2) ? 0 : 1);
    const c3 = (defectPar && k <= T3) ? ((k === mu - 1) ? 2 : (s % 2 === 1 ? 0 : 1)) : base;
    if (c3 !== v) t.thrp1++;
    // T4: remove terminal 2
    const c4 = (defectPar && k <= Tn) ? (s % 2 === 1 ? 0 : 1) : base;
    if (c4 !== v) t.no2++;
    // T5: base flip
    const c5 = (defectPar && k <= Tn) ? ((k === mu - 1) ? 2 : (s % 2 === 1 ? 0 : 1)) : (1 - base);
    if (c5 !== v) t.baseflip++;
  }
  audit.v6 = t;
  chk('V6a', t.nocut > 0 && t.parflip > 0 && t.thrp1 > 0 && t.no2 > 0 && t.baseflip > 0,
    `tamper counts ${JSON.stringify(t)}`);
}
audit.total = n; audit.bad = bad;
audit.fails = fails;
console.log(JSON.stringify(audit, null, 1));
process.exit(bad === 0 ? 0 : 1);
