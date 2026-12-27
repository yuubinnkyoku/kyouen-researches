'use strict';
// D3-SLICE verifier: batteries X0/V0..V6, fail-closed, deterministic.
// Engine pin: published engine.js sha256 865b2f71... (K3513 pin, same blob as d1/d2 kits).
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
const sumOf = (X) => X.reduce((a, b) => a + b, 0);

// ---- CLAIM: D3-SLICE LAW (this work, conjecture) ----
// H(s+k; X; s-3), s=sum(X), k>=1. Base s%2.
function d3claim(s, X, k) {
  if (s <= 3) return s % 2;                                // row <= 0: no C move (engine-verified constant)
  const base = s % 2;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s % 2 === 1) return (s >= 5 && k === 4) ? 2 : 1;
    return (k === 2) ? 1 : 0;                             // s>=4 even
  }
  if (mu === 1) {                                          // has-1 non-all-ones
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (r === 1) {
      if (Y.length === 2 && Y[0] === 2 && Y[1] === 2)      // [2,2,1]@5 exception
        return (k === 2) ? 2 : base;
      const muY = Y[Y.length - 1];
      return (k % 2 !== s % 2 && k <= muY - 1) ? 2 : base;
    }
    // r >= 2
    if (Y.length === 1 && Y[0] === 2 && s % 2 === 0)       // [2,1^(s-2)], s even
      return (k === 1) ? 2 : base;
    return base;
  }
  // 1-free
  if (X.length === 3 && X[0] === 2 && X[1] === 2 && X[2] === 2)  // [2,2,2]@6 exception
    return (k === 3) ? 2 : base;
  const T = (X.length === 1) ? s - 4 : mu - 2;
  if (k <= T && k % 2 === s % 2) return (s + 1) % 2;
  return base;
}
// ---- CLAIM: OFFSET-0 d=4 (this work, conjecture); d=1..3 = published K3547 ----
function off0claim(s, X, d) {
  if (d === 1) return 1;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s === 1) return 1;
    if (d === 2) return 2 * (s % 2);
    if (d === 3) return 0;                                  // s>=2
    return s <= 3 ? s % 2 : 2 * (s % 2);                   // d===4: s>=4 -> 2(s%2); s<=3 noC
  }
  if (mu >= 2) {                                            // 1-free
    if (d === 2) return 0;
    if (d === 3) return s === 2 ? 0 : 1;                   // [2]@2 row -1: no C move
    // d === 4
    if (s <= 3) return s % 2;                               // noC: [2]@2=0, [3]@3=1
    return (s % 2 === 1 && mu === 2 && X.length >= 2) ? 2 : 0;
  }
  // has-1 non-all-ones
  if (d === 2) return 2 * (s % 2);
  if (d === 3) return 2 * (s % 2);
  // d === 4
  if (s <= 3) return s % 2;                                 // noC: [2,1]@3=1
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  return (r === 1 || (Y.length === 1 && Y[0] === 2)) ? 1 : 2 * (s % 2);
}
// ---- CLAIM: D2-SLICE LAW (K3547, published conjecture) ----
function d2claim(s, X, k) {
  const base = s % 2 === 1 ? 1 : 0;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s % 2 === 1) return (s >= 3 && k === 1) ? 0 : 1;
    return (s >= 4 && k === 3) ? 2 : 0;
  }
  if (mu === 1) return base;
  let T;
  if (X.length === 1) T = s - 3;
  else T = mu - 1 - ((mu % 2 === s % 2) ? 0 : 1);
  if (k > T || k % 2 === s % 2) return base;
  return (k === mu - 1) ? 2 : (s % 2 === 1 ? 0 : 1);
}
// ---- CLAIM: D1-SLICE LAW (K3546, published; has-1/all-ones part proved via K3547) ----
function d1claim(s, X, k) {
  if (X.length === 0) return 0;                               // empty-fiber lemma (K3545 proved)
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
const colHead = (sChild) => sChild % 2 === 1 ? 1 : 2;
const farField = (sChild) => sChild % 2 === 1 ? 1 : 0;
function colClaim(sChild, Z, k) {
  if (Z.length === 0) return 0;
  if (k === 1) return colHead(sChild);
  return mex(new Set([(sChild + 1) % 2, 1 ^ d1claim(sChild, Z, k - 1)]));
}
// ---- CLAIM: [m,1] STAIRCASE (this work, conjecture) ----
function stairClaim(m, d, k) {
  const s = m + 1;
  const base = s % 2;
  if (d <= 2 || d > m) return base;
  const depth = m - d + 1;
  const parity = (d % 2 === 1) ? (s + 1) % 2 : s % 2;
  if (k % 2 !== parity || k > depth) return base;
  return d === 3 ? 2 : (s + 1) % 2;
}
// children helpers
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

// X0: H vs Hraw cross (d3 points + off0 d=4 points), s<=9, k<=12
{
  let c = 0;
  for (let s = 1; s <= 9; s++) for (const X of parts(s)) {
    for (let k = 1; k <= 12; k++) {
      chk('X0', H(s + k, X, s - 3) === Hraw(s + k, X, s - 3), `d3 s=${s} X=[${X}] k=${k}`);
      c++;
    }
    chk('X0', H(s, X, s - 4) === Hraw(s, X, s - 4), `off0 d=4 s=${s} X=[${X}]`);
    c++;
  }
  audit.x0 = c;
}
// V0: D3 law, s=1..18 all families, k=1..24
{
  let c = 0, fams = 0;
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) {
    fams++;
    for (let k = 1; k <= 24; k++) {
      const v = H(s + k, X, s - 3);
      chk('V0', v === d3claim(s, X, k), `s=${s} X=[${X.join(',')}] k=${k} got=${v} exp=${d3claim(s, X, k)}`);
      c++;
    }
  }
  audit.v0 = { points: c, families: fams };
}
// V1: OFFSET-0 law (d=1,2,3 republished + d=4 new), s=1..18 all families
{
  let c = 0;
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) for (const d of [1, 2, 3, 4]) {
    const v = H(s, X, s - d);
    chk('V1', v === off0claim(s, X, d), `d=${d} s=${s} X=[${X.join(',')}] got=${v} exp=${off0claim(s, X, d)}`);
    c++;
  }
  audit.v1 = c;
}
// V2: D3-REDUCTION identity (engine values at classified child coordinates), s=1..14, k=1..16
{
  let c = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 3));       // D2 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 2));            // D1 point of Z=X\1 at offset k
    if (s >= 4) opts.add(1 ^ H(s + k - 1, X, s - 4));                      // d4 offset k-1 (k>=2) / off0_d4 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 3);
    chk('V2', v === red, `s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`);
    c++;
  }
  audit.v2 = c;
}
// V3: D2-IMPLICATION step-rewrite: D2 claim = mex{D1 claims (A), column claim (B), 1 XOR (D3 claim | off0 d3) (C)}.
//     claims + proved regions ONLY (no engine slice values). s=1..14, k=1..16.
{
  let steps = 0, mismCl = 0, mismEng = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d1claim(s - 1, Y, k));          // D1 point of child Y at offset k
    if (hasOne(X)) opts.add(colClaim(s - 1, removeOne(X), k));             // column point of Z at offset k
    if (s >= 3) opts.add(1 ^ (k >= 2 ? d3claim(s, X, k - 1) : off0claim(s, X, 3)));
    const red = mex(opts);
    const cl = d2claim(s, X, k);
    const eng = H(s + k, X, s - 2);
    steps++;
    if (red !== cl) { mismCl++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); bad++; }
    if (red !== eng) { mismEng++; if (fails.length < 40) fails.push(`V3e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); bad++; }
  }
  audit.v3 = { steps, mismatches_claim: mismCl, mismatches_engine: mismEng };
}
// V4: D3 step-rewrite from {D2 claims, D1 claims, OFF0 d=4 claim} + engine d4 (the obstruction). s=1..14, k=1..16
{
  let steps = 0, mismCl = 0, mismEng = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d2claim(s - 1, Y, k));          // D2 point of child Y at offset k
    if (hasOne(X)) opts.add(d1claim(s - 1, removeOne(X), k));              // D1 point of Z at offset k
    if (s >= 4) opts.add(1 ^ (k >= 2 ? H(s + k - 1, X, s - 4) : off0claim(s, X, 4)));
    const red = mex(opts);
    const cl = d3claim(s, X, k);
    const eng = H(s + k, X, s - 3);
    steps++;
    if (red !== cl) { mismCl++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); bad++; }
    if (red !== eng) { mismEng++; if (fails.length < 40) fails.push(`V4e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); bad++; }
  }
  audit.v4 = { steps, mismatches_claim: mismCl, mismatches_engine: mismEng };
}
// V5: [m,1] STAIRCASE, m=2..14, d=1..8, k=1..16
{
  let c = 0;
  for (let m = 2; m <= 14; m++) {
    const X = [m, 1]; const s = m + 1;
    for (let d = 1; d <= 8; d++) for (let k = 1; k <= 16; k++) {
      const v = H(s + k, X, s - d);
      chk('V5', v === stairClaim(m, d, k), `m=${m} d=${d} k=${k} got=${v} exp=${stairClaim(m, d, k)}`);
      c++;
    }
  }
  audit.v5 = c;
}
// V6: TAMPER — each perturbed claim must be detected (bad > 0) on s=1..12, k=1..12
{
  const tamperFns = {
    'T1-no-[2,2,1]-exc': (s, X, k) => {
      const c = JSON.parse(JSON.stringify(X));
      return d3claimT(s, c, k, { no221: true });
    },
  };
  // simpler: textual variants of d3claim via flags
  function d3claimT(s, X, k, fl) {
    if (s <= 3) return s % 2;
    const base = s % 2;
    const mu = minOf(X);
    if (allOnes(X)) {
      if (s % 2 === 1) return (s >= 5 && k === (fl.allOnesK2 ? 2 : 4)) ? 2 : 1;
      return (k === 2) ? 1 : 0;
    }
    if (mu === 1) {
      const r = X.filter(x => x === 1).length;
      const Y = X.filter(x => x !== 1);
      if (r === 1) {
        if (!fl.no221 && Y.length === 2 && Y[0] === 2 && Y[1] === 2) return (k === 2) ? 2 : base;
        const muY = Y[Y.length - 1];
        const parityOk = fl.flipHas1 ? (k % 2 === s % 2) : (k % 2 !== s % 2);
        return (parityOk && k <= muY - 1) ? 2 : base;
      }
      if (Y.length === 1 && Y[0] === 2 && s % 2 === 0) return (k === 1) ? 2 : base;
      return base;
    }
    if (!fl.no222 && X.length === 3 && X[0] === 2 && X[1] === 2 && X[2] === 2) return (k === 3) ? 2 : base;
    const T = (X.length === 1) ? s - 4 : (fl.threshMu1 ? mu - 1 : mu - 2);
    if (k <= T && k % 2 === s % 2) return (s + 1) % 2;
    return fl.flipBase ? 1 - base : base;
  }
  const variants = [
    ['T1-remove-[2,2,1]-exc', { no221: true }],
    ['T2-flip-has1-parity', { flipHas1: true }],
    ['T3-1free-threshold-mu-1', { threshMu1: true }],
    ['T4-remove-[2,2,2]-exc', { no222: true }],
    ['T5-flip-base', { flipBase: true }],
    ['T6-allones-odd-defect-k2', { allOnesK2: true }],
  ];
  audit.v6 = {};
  for (const [name, fl] of variants) {
    let det = 0;
    for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++) {
      if (d3claimT(s, X, k, fl) !== H(s + k, X, s - 3)) det++;
    }
    audit.v6[name] = det;
    chk('V6', det > 0, `${name} det=${det}`);
  }
}
audit.total_checks = n;
audit.bad = bad;
audit.fails = fails;
console.log(JSON.stringify(audit, null, 1));
if (bad > 0) { console.error('FAIL-CLOSED: ' + bad + ' bad checks'); process.exit(1); }
console.error('ALL PASS: ' + n + ' checks');
