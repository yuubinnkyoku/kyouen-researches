'use strict';
// D7-SLICE verifier: batteries X0/V0*/V0o*/V1*/V2..V6, fail-closed, deterministic.
// Engine pin: engine.js sha256 865b2f71... (K3513 pin, same blob as d1..d6 kits).
// D7-SLICE LAW + OFF0-D8 claims: required from claims_d7.js (this work).
// V0a verifies the D7 law engine-direct s=1..18 k=1..30 (in-sample, the range the
// law was extracted from); V0x1/2/3 verify out-of-sample s=19..24 (k<=24, s=24 k<=20).
// V0o1..3 verify OFF0-D8 s=1..24 all families; V0ox1/2 extend OUT-OF-SAMPLE s=25..30.
// Each battery phase runs in a fresh child process (D7_PHASE env).
const { spawnSync } = require('child_process');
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
const { d6claim, off0d7claim } = require('./claims_d6.js');
const { d7claim, off0d8claim } = require('./claims_d7.js');
// ---- CLAIM: D1-SLICE LAW (K3546, published) ----
function d1claim(s, X, k) {
  if (X.length === 0) return 0;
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
// ---- CLAIM: D3-SLICE LAW (K3548, published conjecture) ----
function d3claim(s, X, k) {
  if (s <= 3) return s % 2;
  const base = s % 2;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s % 2 === 1) return (s >= 5 && k === 4) ? 2 : 1;
    return (k === 2) ? 1 : 0;
  }
  if (mu === 1) {
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (r === 1) {
      if (Y.length === 2 && Y[0] === 2 && Y[1] === 2)
        return (k === 2) ? 2 : base;
      const muY = Y[Y.length - 1];
      return (k % 2 !== s % 2 && k <= muY - 1) ? 2 : base;
    }
    if (Y.length === 1 && Y[0] === 2 && s % 2 === 0)
      return (k === 1) ? 2 : base;
    return base;
  }
  if (X.length === 3 && X[0] === 2 && X[1] === 2 && X[2] === 2)
    return (k === 3) ? 2 : base;
  const T = (X.length === 1) ? s - 4 : mu - 2;
  if (k <= T && k % 2 === s % 2) return (s + 1) % 2;
  return base;
}
// ---- CLAIM: D4-SLICE LAW (K3549, published conjecture) ----
function d4claim(s, X, k) {
  const base = s % 2;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s <= 3) return base;
    if (s === 4) return k === 1 ? 1 : 0;
    if (s % 2 === 1) return (k === 3) ? 0 : 1;
    return (k === 1) ? 1 : ((k === 5 && s >= 6) ? 2 : 0);
  }
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === 0) {
    if (s <= 4) return base;
    if (X.length === 1) return (k % 2 !== s % 2 && k <= s - 5) ? (s + 1) % 2 : base;
    if (mu === 2) {
      if (X.length === 3 && s === 6) return k === 2 ? 1 : base;
      if (X.length === 4 && s === 8) return k === 5 ? 2 : base;
      return base;
    }
    if (k % 2 !== s % 2 && k <= mu - 2) return (k === mu - 2) ? 2 : (s + 1) % 2;
    return base;
  }
  if (s <= 4) return base;
  if (r === 1) {
    if (Y.length === 1) {
      const m = Y[0];
      return (k % 2 === s % 2 && k <= m - 3) ? (s + 1) % 2 : base;
    }
    const muY = minOf(Y);
    if (muY === 2) {
      if (Y.length === 2 && Y[0] === 2 && Y[1] === 2 && s === 5) return k === 1 ? 0 : base;
      if (Y.length === 3 && s === 7) return k === 4 ? 2 : base;
      return base;
    }
    return (k % 2 === s % 2 && k <= muY - 2) ? (s + 1) % 2 : base;
  }
  if (Y.length === 1) {
    const m = Y[0];
    if (r === 2) return (k % 2 !== s % 2 && k <= m - 3) ? 2 : base;
    if (m === 2) return (k === (s % 2 === 0 ? 1 : 2)) ? 2 : base;
    if (m === 3) return base;
    return (k === 1 && s % 2 === 0) ? 2 : base;
  }
  const muY = minOf(Y);
  const ks = '[' + X.join(',') + ']';
  if (r === 2) {
    if (ks === '[2,2,1,1]' && s === 6) return k === 3 ? 2 : base;
    if (ks === '[3,3,1,1]' && s === 8) return k === 1 ? 2 : base;
    if (ks === '[3,2,1,1]' && s === 7) return base;
    const T = (muY % 2 !== s % 2) ? muY : muY - 1;
    return (k % 2 !== s % 2 && k <= T) ? 2 : base;
  }
  const is22 = Y.length === 2 && Y[0] === 2 && Y[1] === 2;
  if (is22) return base;
  return (k === 1 && s % 2 === 0) ? 2 : base;
}
// ---- CLAIM: D5-SLICE LAW (K3557 kit, published conjecture) ----
function d5claim(s, X, k) {
  const base = s % 2;
  const flip = (s + 1) % 2;
  if (s <= 4) return base;
  if (allOnes(X)) {
    if (s === 5) return k === 2 ? 0 : base;
    if (s % 2 === 1) return (k === 2) ? 0 : ((k === 6) ? 2 : base);
    return (k === 4) ? 1 : base;
  }
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === 0) {
    if (X.length === 1) {
      const m = X[0];
      if (m <= 6) return base;
      return (k % 2 === s % 2 && k <= s - 6) ? flip : base;
    }
    const mu = minOf(X);
    if (mu === 2) {
      if (X.every(x => x === 2)) {
        if (X.length === 3 && s === 6) return k === 1 ? 1 : base;
        if (X.length === 4 && s === 8) return k === 4 ? 1 : base;
        if (X.length === 5 && s === 10) return k === 7 ? 2 : base;
        return base;
      }
      const ks = '[' + X.join(',') + ']';
      if (ks === '[3,2,2]' && s === 7) return k === 2 ? 2 : base;
      if (ks === '[3,3,2]' && s === 8) return (k === 1 || k === 3) ? 2 : base;
      const nu2 = X[X.length - 2];
      return (k % 2 !== s % 2 && k <= nu2 - 2) ? 2 : base;
    }
    if (X.every(x => x === 3) && X.length % 2 === 1 && X.length >= 3) {
      if (k === 2) return 2;
      if (X.length === 3 && k === 4) return 2;
      return base;
    }
    return (k % 2 === s % 2 && k <= mu - 3) ? flip : base;
  }
  if (r === 1) {
    if (Y.length === 1) {
      const m = Y[0];
      return (k % 2 !== s % 2 && k <= m - 4) ? flip : base;
    }
    const muY = minOf(Y);
    if (muY === 2) {
      const ks = '[' + X.join(',') + ']';
      if (ks === '[3,2,1]' && s === 6) return k === 1 ? 2 : base;
      if (ks === '[2,2,2,1]' && s === 7) return k === 3 ? 0 : base;
      if (ks === '[2,2,2,2,1]' && s === 9) return k === 6 ? 2 : base;
      return base;
    }
    const ks = '[' + X.join(',') + ']';
    if (ks === '[3,3,1]' && s === 7) return k === 2 ? 2 : base;
    return (k % 2 !== s % 2 && k <= muY - 2) ? ((k === muY - 2) ? 2 : flip) : base;
  }
  if (r === 2) {
    if (Y.length === 1) {
      const m = Y[0];
      return (k % 2 === s % 2 && k <= m - 4) ? flip : base;
    }
    const muY = minOf(Y);
    const ks = '[' + X.join(',') + ']';
    if (ks === '[3,2,1,1]' && s === 7) return base;
    if (ks === '[3,3,1,1]' && s === 8) return base;
    if (ks === '[2,2,1,1]' && s === 6) return k === 2 ? 1 : base;
    if (ks === '[2,2,2,1,1]' && s === 8) return k === 5 ? 2 : base;
    return (k % 2 === s % 2 && k <= muY - 1) ? flip : base;
  }
  if (Y.length === 1) {
    const m = Y[0];
    if (m === 2) return s % 2 === 1 ? (k === 1 ? flip : base) : (k === 3 ? 2 : base);
    return base;
  }
  const ks = '[' + X.join(',') + ']';
  if (ks === '[2,2,1,1,1]' && s === 7) return k === 4 ? 2 : base;
  return base;
}
// ---- CLAIM: OFFSET-0 d=1..5 (K3547/K3548/K3549, published conjectures) ----
function off0claim(s, X, d) {
  if (d === 1) return 1;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s === 1) return 1;
    if (d === 2) return 2 * (s % 2);
    if (d === 3) return 0;
    if (d === 4) return s <= 3 ? s % 2 : 2 * (s % 2);
    return s === 2 ? 0 : 1;
  }
  if (mu >= 2) {
    if (d === 2) return 0;
    if (d === 3) return s === 2 ? 0 : 1;
    if (d === 4) {
      if (s <= 3) return s % 2;
      return (s % 2 === 1 && mu === 2 && X.length >= 2) ? 2 : 0;
    }
    if (s <= 4) return s % 2;
    if (s % 2 === 1) return mu === 2 ? 2 : 1;
    return mu >= 3 ? 1 : 0;
  }
  if (d === 2) return 2 * (s % 2);
  if (d === 3) return 2 * (s % 2);
  if (d === 4) {
    if (s <= 3) return s % 2;
    const r4 = X.filter(x => x === 1).length;
    const Y4 = X.filter(x => x !== 1);
    return (r4 === 1 || (Y4.length === 1 && Y4[0] === 2)) ? 1 : 2 * (s % 2);
  }
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === 1) {
    if (s <= 5) return s <= 4 ? s % 2 : 0;
    return (s % 2 === 1 && Y[Y.length - 1] === 2) ? 2 : 0;
  }
  if (r === 2) {
    if (s <= 5) return s === 5 ? 2 : 0;
    if (s === 6 && Y.length === 2 && Y[0] === 2 && Y[1] === 2) return 0;
    return 1;
  }
  if (Y.length === 1 && Y[0] === 3) return 2 * (s % 2);
  if (Y.length === 2 && Y[0] === 2 && Y[1] === 2) return 2 * (s % 2);
  return 1;
}
// ---- CLAIM: OFFSET-0 d=6 (K3557 kit, published conjecture) ----
function off0d6claim(s, X) {
  if (allOnes(X)) {
    if (s <= 6) return s % 2;
    return s % 2 === 1 ? 2 : 0;
  }
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === 0) {
    if (X.length === 1) return s <= 6 ? s % 2 : 0;
    const mu = minOf(X);
    if (mu >= 3) return (s % 2 === 1 && mu === 3) ? 2 : 0;
    const n2 = X.filter(x => x === 2).length;
    if (s % 2 === 0) {
      if (X.length === 3 && s === 6 && X[0] === 2) return 1;
      return n2 === 1 ? 1 : 0;
    }
    if (n2 === 1) return 1;
    const is32 = X[0] === 3 && X.slice(1).every(x => x === 2);
    if (is32) return 1;
    return 2;
  }
  if (r === 1) {
    if (Y.length === 1) return s <= 5 ? s % 2 : 1;
    const muY = minOf(Y);
    if (muY === 2) {
      if (s <= 6) return 1;
      return s % 2 === 1 ? 2 : 0;
    }
    return 1;
  }
  if (r === 2) {
    if (Y.length === 1) {
      if (s === 5) return 2;
      return 0;
    }
    const ks = '[' + X.join(',') + ']';
    if (ks === '[3,2,1,1]' && s === 7) return 2;
    return 0;
  }
  if (Y.length === 1) {
    const m = Y[0];
    return (s % 2 === 1 && m >= 3) ? 2 : 0;
  }
  return s % 2 === 1 ? 2 : 0;
}
// ---- CLAIM: [m,1] STAIRCASE (K3548, published conjecture) ----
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

// ================= PHASES (each returns {audit fragment, bad, fails[]}) =================
function phaseX0() {
  const { H, Hraw } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 9; s++) for (const X of parts(s)) {
    for (let k = 1; k <= 12; k++) {
      if (H(s + k, X, s - 7) !== Hraw(s + k, X, s - 7)) { bad++; if (fails.length < 40) fails.push(`X0 d7 s=${s} X=[${X}] k=${k}`); }
      c++;
    }
    if (H(s, X, s - 8) !== Hraw(s, X, s - 8)) { bad++; if (fails.length < 40) fails.push(`X0 off0d8 s=${s} X=[${X}]`); }
    c++;
  }
  return { frag: { x0: c }, bad, fails };
}
function censusPhase(sList, kmaxOf, tag) {  // D7 law vs engine, self-contained
  const { H } = require('./engine.js');
  let bad = 0, c = 0, fams = 0; const fails = [];
  for (const s of sList) {
    const kmax = kmaxOf(s);
    for (const X of parts(s)) {
      fams++;
      const xs = X.join(',');
      for (let k = 1; k <= kmax; k++) {
        const exp = H(s + k, X, s - 7);
        const got = d7claim(s, X, k);
        if (got !== exp) { bad++; if (fails.length < 40) fails.push(`${tag} s=${s} X=[${xs}] k=${k} got=${got} exp=${exp}`); }
        c++;
      }
    }
  }
  return { frag: { points: c, families: fams }, bad, fails };
}
function phaseV0a() { return censusPhase([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18], () => 30, 'V0'); }
function phaseV0x1() { return censusPhase([19, 20, 21], () => 24, 'V0x'); }
function phaseV0x2() { return censusPhase([22, 23], () => 24, 'V0x'); }
function phaseV0x3() { return censusPhase([24], () => 20, 'V0x'); }
function off0Phase(sList, tag) {  // OFF0-D8 law vs engine, all families, single point each
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (const s of sList) for (const X of parts(s)) {
    const exp = H(s, X, s - 8);
    const got = off0d8claim(s, X);
    if (got !== exp) { bad++; if (fails.length < 40) fails.push(`${tag} s=${s} X=[${X.join(',')}] got=${got} exp=${exp}`); }
    c++;
  }
  return { frag: { points: c }, bad, fails };
}
function phaseV0o1() { return off0Phase([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18], 'V0o'); }
function phaseV0o2() { return off0Phase([19, 20, 21], 'V0o'); }
function phaseV0o3() { return off0Phase([22, 23, 24], 'V0o'); }
function phaseV0ox1() { return off0Phase([25, 26, 27], 'V0ox'); }   // OUT-OF-SAMPLE
function phaseV0ox2() { return off0Phase([28, 29, 30], 'V0ox'); }   // OUT-OF-SAMPLE
function phaseV1() {   // OFF0 law d=1..5 (published) + d=6 (K3557) + d=7 (K3564) + d=8 (new), s=1..18
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) {
    for (let dd = 1; dd <= 5; dd++) {
      const v = H(s, X, s - dd);
      if (v !== off0claim(s, X, dd)) { bad++; if (fails.length < 40) fails.push(`V1 d=${dd} s=${s} X=[${X.join(',')}] got=${v} exp=${off0claim(s, X, dd)}`); }
      c++;
    }
    const v6 = H(s, X, s - 6);
    if (v6 !== off0d6claim(s, X)) { bad++; if (fails.length < 40) fails.push(`V1 d=6 s=${s} X=[${X.join(',')}] got=${v6} exp=${off0d6claim(s, X)}`); }
    const v7 = H(s, X, s - 7);
    if (v7 !== off0d7claim(s, X)) { bad++; if (fails.length < 40) fails.push(`V1 d=7 s=${s} X=[${X.join(',')}] got=${v7} exp=${off0d7claim(s, X)}`); }
    const v8 = H(s, X, s - 8);
    if (v8 !== off0d8claim(s, X)) { bad++; if (fails.length < 40) fails.push(`V1 d=8 s=${s} X=[${X.join(',')}] got=${v8} exp=${off0d8claim(s, X)}`); }
    c += 3;
  }
  return { frag: { v1: c }, bad, fails };
}
function phaseV1x() {  // OFF0 d=6,7,8 out-of-sample s=19..24, direct engine
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 19; s <= 24; s++) for (const X of parts(s)) {
    const v6 = H(s, X, s - 6);
    if (v6 !== off0d6claim(s, X)) { bad++; if (fails.length < 40) fails.push(`V1x d=6 s=${s} X=[${X.join(',')}] got=${v6} exp=${off0d6claim(s, X)}`); }
    const v7 = H(s, X, s - 7);
    if (v7 !== off0d7claim(s, X)) { bad++; if (fails.length < 40) fails.push(`V1x d=7 s=${s} X=[${X.join(',')}] got=${v7} exp=${off0d7claim(s, X)}`); }
    const v8 = H(s, X, s - 8);
    if (v8 !== off0d8claim(s, X)) { bad++; if (fails.length < 40) fails.push(`V1x d=8 s=${s} X=[${X.join(',')}] got=${v8} exp=${off0d8claim(s, X)}`); }
    c += 3;
  }
  return { frag: { v1x: c }, bad, fails };
}
function phaseV2() {   // D7-REDUCTION identity (engine child values), s=1..14, k=1..16
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 7));   // d6 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 6));      // d5 point of Z=X\1 at offset k
    if (s >= 8) opts.add(1 ^ H(s + k - 1, X, s - 8));                // d8 offset k-1 (k>=2) / off0_d8 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 7);
    if (v !== red) { bad++; if (fails.length < 40) fails.push(`V2 s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`); }
    c++;
  }
  return { frag: { v2: c }, bad, fails };
}
function phaseV3() {   // D6-IMPLICATION step-rewrite: D6 claim = mex{D5 claims (A), D4 claims (B), 1 XOR (D7 claim | off0 d7) (C)}
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d5claim(s - 1, Y, k));       // D5 point of child Y at offset k
    if (hasOne(X)) opts.add(d4claim(s - 1, removeOne(X), k));           // D4 point of Z at offset k
    if (s >= 7) opts.add(1 ^ (k >= 2 ? d7claim(s, X, k - 1) : off0d7claim(s, X)));
    const red = mex(opts);
    const cl = d6claim(s, X, k);
    const eng = H(s + k, X, s - 6);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V3e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v3: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV4() {   // D7 obstruction refinement: D7 claim rebuilt from {D6,D5 claims, off0 d8 claim} + ENGINE d8 values
  const { H } = require('./engine.js');
  let bad = 0, steps = 0, mismCl = 0, mismEng = 0; const fails = [];
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d6claim(s - 1, Y, k));       // D6 point of child Y at offset k
    if (hasOne(X)) opts.add(d5claim(s - 1, removeOne(X), k));            // D5 point of Z at offset k
    if (s >= 8) opts.add(1 ^ (k >= 2 ? H(s + k - 1, X, s - 8) : off0d8claim(s, X)));
    const red = mex(opts);
    const cl = d7claim(s, X, k);
    const eng = H(s + k, X, s - 7);
    steps++;
    if (red !== cl) { mismCl++; bad++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); }
    if (red !== eng) { mismEng++; bad++; if (fails.length < 40) fails.push(`V4e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); }
  }
  return { frag: { v4: { steps, mismatches_claim: mismCl, mismatches_engine: mismEng } }, bad, fails };
}
function phaseV5() {   // [m,1] staircase vs engine, d=1..11 + d7claim/stairClaim consistency at d=7
  const { H } = require('./engine.js');
  let bad = 0, c = 0; const fails = [];
  for (let m = 2; m <= 14; m++) {
    const X = [m, 1]; const s = m + 1;
    for (let d = 1; d <= 11; d++) for (let k = 1; k <= 16; k++) {
      const v = H(s + k, X, s - d);
      if (v !== stairClaim(m, d, k)) { bad++; if (fails.length < 40) fails.push(`V5 m=${m} d=${d} k=${k} got=${v} exp=${stairClaim(m, d, k)}`); }
      c++;
    }
    for (let k = 1; k <= 16; k++) {
      if (d7claim(s, X, k) !== stairClaim(m, 7, k)) { bad++; if (fails.length < 40) fails.push(`V5 consistency m=${m} k=${k}`); }
      c++;
    }
  }
  return { frag: { v5: c }, bad, fails };
}
function phaseV6() {   // TAMPER: each perturbed d7claim must be detected (det>0), s=1..12, k=1..12
  const { H } = require('./engine.js');
  let bad = 0; const fails = []; const frag = {};
  function d7claimT(s, X, k, fl) {
    const base = s % 2;
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (fl.flipBase) { const v = d7claim(s, X, k); return v === base ? 1 - base : v; }
    if (fl.noAllOnesDefect && X.every(x => x === 1)) return base;
    if (fl.noMu3Unified && r === 0 && Y.length > 1 && Y[Y.length - 1] === 3) {
      const n3 = Y.filter(y => y === 3).length;
      if (n3 === 1 && !(Y.length === 2 && Y[0] === 4 && Y[1] === 3)) return base;  // drop one-3 rule
    }
    if (fl.noSingleStair && r === 0 && Y.length === 1) return base;    // drop [m] staircase
    if (fl.singleThreshM9 && r === 0 && Y.length === 1 && Y[0] >= 9) {
      const m = Y[0];
      return (k % 2 === s % 2 && k <= m - 9) ? (s + 1) % 2 : base;    // m-9 instead of m-8 (detected at k=m-8)
    }
    if (fl.noStair && r === 1 && Y.length === 1) return base;          // drop [m,1] staircase
    if (fl.r1R3n1OffByOne && r === 1) {
      const n2 = Y.filter(y => y === 2).length;
      const R = Y.filter(y => y !== 2);
      if (R.length >= 3 && n2 === 1) {
        const mR = R[R.length - 1];
        return (k % 2 === s % 2 && k <= mR - 1) ? (s + 1) % 2 : base;  // mR-1 instead of mR-2
      }
    }
    if (fl.r0R3n1Two && r === 0) {
      const n2 = Y.filter(y => y === 2).length;
      const R = Y.filter(y => y !== 2);
      if (R.length >= 3 && n2 === 1 && R.every(y => y === 3) === false) {
        const mR = R[R.length - 1];
        if (mR === 3) return (k % 2 !== s % 2 && k <= 2) ? 2 : base;  // invent 2s where engine is clean
      }
    }
    return d7claim(s, X, k);
  }
  const variants = [
    ['T1-flip-base', { flipBase: true }],
    ['T2-allones-no-defect', { noAllOnesDefect: true }],
    ['T3-no-mu3-one3-rule', { noMu3Unified: true }],
    ['T4-no-[m]-staircase', { noSingleStair: true }],
    ['T5-single-threshold-m-9', { singleThreshM9: true }],
    ['T6-no-[m,1]-staircase', { noStair: true }],
    ['T7-r1R3n1-off-by-one', { r1R3n1OffByOne: true }],
    ['T8-r0R3n1-mR3-invent-2', { r0R3n1Two: true }],
  ];
  for (const [name, fl] of variants) {
    let det = 0;
    for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++)
      if (d7claimT(s, X, k, fl) !== H(s + k, X, s - 7)) det++;
    frag[name] = det;
    if (!(det > 0)) { bad++; if (fails.length < 40) fails.push(`V6 ${name} det=${det}`); }
  }
  return { frag: { v6: frag }, bad, fails };
}

const PHASES = {
  x0: phaseX0, v0a: phaseV0a, v0x1: phaseV0x1, v0x2: phaseV0x2, v0x3: phaseV0x3,
  v0o1: phaseV0o1, v0o2: phaseV0o2, v0o3: phaseV0o3, v0ox1: phaseV0ox1, v0ox2: phaseV0ox2,
  v1: phaseV1, v1x: phaseV1x, v2: phaseV2, v3: phaseV3, v4: phaseV4, v5: phaseV5, v6: phaseV6,
};
const PHASE_ORDER = ['x0', 'v0a', 'v0x1', 'v0x2', 'v0x3', 'v0o1', 'v0o2', 'v0o3', 'v0ox1', 'v0ox2', 'v1', 'v1x', 'v2', 'v3', 'v4', 'v5', 'v6'];

const PH = process.env.D7_PHASE;
if (PH) {
  if (!PHASES[PH]) { console.error('unknown phase ' + PH); process.exit(2); }
  const { frag, bad, fails } = PHASES[PH]();
  console.log(JSON.stringify({ phase: PH, frag, bad, fails }));
  if (bad > 0) process.exit(1);
  process.exit(0);
} else {
  const audit = { fails: [] };
  let bad = 0, checks = 0;
  const countOf = (ph, fr) => {
    if (ph === 'x0') return fr.x0;
    if (ph.startsWith('v0x') && !ph.startsWith('v0o')) return fr.points;
    if (ph.startsWith('v0o')) return fr.points;
    if (ph === 'v0a') return fr.points;
    if (ph === 'v1') return fr.v1;
    if (ph === 'v1x') return fr.v1x;
    if (ph === 'v2') return fr.v2;
    if (ph === 'v3') return fr.v3.steps * 2;
    if (ph === 'v4') return fr.v4.steps * 2;
    if (ph === 'v5') return fr.v5;
    if (ph === 'v6') return 8;
    return 0;
  };
  for (const ph of PHASE_ORDER) {
    const r = spawnSync(process.execPath, [__filename], { env: { ...process.env, D7_PHASE: ph }, maxBuffer: 64 * 1024 * 1024 });
    if (r.status !== 0) {
      console.error(`PHASE ${ph} FAILED (status ${r.status})`);
      if (r.stderr) console.error(r.stderr.toString().split('\n').slice(-5).join('\n'));
      process.exit(1);
    }
    const out = JSON.parse(r.stdout.toString());
    audit[ph] = out.frag;
    bad += out.bad;
    checks += countOf(ph, out.frag);
    for (const f of out.fails) if (audit.fails.length < 40) audit.fails.push(f);
  }
  audit.total_checks = checks;
  audit.bad = bad;
  console.log(JSON.stringify(audit, null, 1));
  if (bad > 0) { console.error('FAIL-CLOSED: ' + bad + ' bad checks'); process.exit(1); }
  console.error('ALL PASS: ' + checks + ' checks');
}
