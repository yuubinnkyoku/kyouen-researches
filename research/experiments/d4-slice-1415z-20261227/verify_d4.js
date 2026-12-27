'use strict';
// D4-SLICE verifier: batteries X0/V0..V6, fail-closed, deterministic.
// Engine pin: published engine.js sha256 865b2f71... (K3513 pin, same blob as d1/d2/d3 kits).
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

// ---- CLAIM: D4-SLICE LAW (this work, conjecture; all-ones class = K3509 CF instance) ----
// H(s+k; X; s-4), s=sum(X), k>=1. Base s%2.
function d4claim(s, X, k) {
  const base = s % 2;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s <= 3) return base;                    // row <= -1: no C move
    if (s === 4) return k === 1 ? 1 : 0;       // row 0: no C move
    if (s % 2 === 1) return (k === 3) ? 0 : 1;  // s>=5 odd: defect k=3 value 0 (flipped)
    return (k === 1) ? 1 : ((k === 5 && s >= 6) ? 2 : 0); // s>=6 even: k=1 -> 1, k=5 -> 2
  }
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (r === 0) {                                 // 1-free
    if (s <= 4) return base;                     // row <= 0: no C move
    if (X.length === 1) return (k % 2 !== s % 2 && k <= s - 5) ? (s + 1) % 2 : base;
    if (mu === 2) {
      if (X.length === 3 && s === 6) return k === 2 ? 1 : base;      // [2,2,2]@6
      if (X.length === 4 && s === 8) return k === 5 ? 2 : base;      // [2,2,2,2]@8
      return base;
    }
    if (k % 2 !== s % 2 && k <= mu - 2) return (k === mu - 2) ? 2 : (s + 1) % 2;
    return base;
  }
  // has-1 non-all-ones
  if (s <= 4) return base;                       // row <= 0: no C move
  if (r === 1) {
    if (Y.length === 1) {
      const m = Y[0];
      return (k % 2 === s % 2 && k <= m - 3) ? (s + 1) % 2 : base;
    }
    const muY = minOf(Y);
    if (muY === 2) {
      if (Y.length === 2 && Y[0] === 2 && Y[1] === 2 && s === 5) return k === 1 ? 0 : base; // [2,2,1]@5
      if (Y.length === 3 && s === 7) return k === 4 ? 2 : base;                           // [2,2,2,1]@7
      return base;
    }
    return (k % 2 === s % 2 && k <= muY - 2) ? (s + 1) % 2 : base;
  }
  // r >= 2
  if (Y.length === 1) {
    const m = Y[0];
    if (r === 2) return (k % 2 !== s % 2 && k <= m - 3) ? 2 : base;
    // r >= 3, Y=[m]
    if (m === 2) return (k === (s % 2 === 0 ? 1 : 2)) ? 2 : base; // [2,1^r]: defect at smallest k with k%2!==s%2
    if (m === 3) return base;                                     // [3,1^r]: always clean
    return (k === 1 && s % 2 === 0) ? 2 : base;                   // [m,1^r] m>=4: defect k=1 iff sigma even
  }
  const muY = minOf(Y);
  const ks = '[' + X.join(',') + ']';
  if (r === 2) {
    if (ks === '[2,2,1,1]' && s === 6) return k === 3 ? 2 : base;
    if (ks === '[3,3,1,1]' && s === 8) return k === 1 ? 2 : base;
    if (ks === '[3,2,1,1]' && s === 7) return base;              // [3,2,1,1]@7 clean
    const T = (muY % 2 !== s % 2) ? muY : muY - 1;  // largest k<=muY with k not congruent s
    return (k % 2 !== s % 2 && k <= T) ? 2 : base;
  }
  // r >= 3, multi-part Y
  const is22 = Y.length === 2 && Y[0] === 2 && Y[1] === 2;
  if (is22) return base;                                          // [2,2,1^r]: always clean
  return (k === 1 && s % 2 === 0) ? 2 : base;                     // generic: defect k=1 iff sigma even
}
// ---- CLAIM: OFFSET-0 d=5 (this work, conjecture); d=1..4 = published K3547/K3548 ----
function off0claim(s, X, d) {
  if (d === 1) return 1;
  const mu = minOf(X);
  if (allOnes(X)) {
    if (s === 1) return 1;
    if (d === 2) return 2 * (s % 2);
    if (d === 3) return 0;                                  // s>=2
    if (d === 4) return s <= 3 ? s % 2 : 2 * (s % 2);
    return s === 2 ? 0 : 1;                                 // d===5
  }
  if (mu >= 2) {                                            // 1-free
    if (d === 2) return 0;
    if (d === 3) return s === 2 ? 0 : 1;
    if (d === 4) {
      if (s <= 3) return s % 2;
      return (s % 2 === 1 && mu === 2 && X.length >= 2) ? 2 : 0;
    }
    // d === 5
    if (s <= 4) return s % 2;
    if (s % 2 === 1) return mu === 2 ? 2 : 1;
    return mu >= 3 ? 1 : 0;
  }
  // has-1 non-all-ones
  if (d === 2) return 2 * (s % 2);
  if (d === 3) return 2 * (s % 2);
  if (d === 4) {
    if (s <= 3) return s % 2;
    const r4 = X.filter(x => x === 1).length;
    const Y4 = X.filter(x => x !== 1);
    return (r4 === 1 || (Y4.length === 1 && Y4[0] === 2)) ? 1 : 2 * (s % 2);
  }
  // d === 5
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

let bad = 0, n = 0; const fails = [];
const audit = { fails: [] };
function chk(tag, cond, info) { n++; if (!cond) { bad++; if (fails.length < 40) fails.push(tag + ' ' + info); } }

// X0: H vs Hraw cross (d4 points + off0 d=5 points), s<=9, k<=12
{
  let c = 0;
  for (let s = 1; s <= 9; s++) for (const X of parts(s)) {
    for (let k = 1; k <= 12; k++) {
      chk('X0', H(s + k, X, s - 4) === Hraw(s + k, X, s - 4), `d4 s=${s} X=[${X}] k=${k}`);
      c++;
    }
    chk('X0', H(s, X, s - 5) === Hraw(s, X, s - 5), `off0 d=5 s=${s} X=[${X}]`);
    c++;
  }
  audit.x0 = c;
}
// V0: D4 law, s=1..18 all families, k=1..24
{
  let c = 0, fams = 0;
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) {
    fams++;
    for (let k = 1; k <= 24; k++) {
      const v = H(s + k, X, s - 4);
      chk('V0', v === d4claim(s, X, k), `s=${s} X=[${X.join(',')}] k=${k} got=${v} exp=${d4claim(s, X, k)}`);
      c++;
    }
  }
  audit.v0 = { points: c, families: fams };
}
// V1: OFFSET-0 law (d=1..4 republished + d=5 new), s=1..18 all families
{
  let c = 0;
  for (let s = 1; s <= 18; s++) for (const X of parts(s)) for (let dd = 1; dd <= 5; dd++) {
    const v = H(s, X, s - dd);
    chk('V1', v === off0claim(s, X, dd), `d=${dd} s=${s} X=[${X.join(',')}] got=${v} exp=${off0claim(s, X, dd)}`);
    c++;
  }
  audit.v1 = c;
}
// V2: D4-REDUCTION identity (engine values at classified child coordinates), s=1..14, k=1..16
//     d4(X,k) = mex{ d3(A-child, k), d2(X\1, k), 1 XOR d5(X, k-1) }  (C-child iff s>=5)
{
  let c = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(H(s - 1 + k, Y, s - 4));       // d3 point of child Y at offset k
    if (hasOne(X)) opts.add(H(s - 1 + k, removeOne(X), s - 3));           // d2 point of Z=X\1 at offset k
    if (s >= 5) opts.add(1 ^ H(s + k - 1, X, s - 5));                     // d5 offset k-1 (k>=2) / off0_d5 (k=1)
    const red = mex(opts);
    const v = H(s + k, X, s - 4);
    chk('V2', v === red, `s=${s} X=[${X.join(',')}] k=${k} v=${v} red=${red}`);
    c++;
  }
  audit.v2 = c;
}
// V3: D3-IMPLICATION step-rewrite: D3 claim = mex{D2 claims (A), D1 claims (B), 1 XOR (D4 claim | off0 d4) (C)}.
//     claims ONLY (no engine slice values). s=1..14, k=1..16.
{
  let steps = 0, mismCl = 0, mismEng = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d2claim(s - 1, Y, k));          // D2 point of child Y at offset k
    if (hasOne(X)) opts.add(d1claim(s - 1, removeOne(X), k));              // D1 point of Z at offset k
    if (s >= 4) opts.add(1 ^ (k >= 2 ? d4claim(s, X, k - 1) : off0claim(s, X, 4)));
    const red = mex(opts);
    const cl = d3claim(s, X, k);
    const eng = H(s + k, X, s - 3);
    steps++;
    if (red !== cl) { mismCl++; if (fails.length < 40) fails.push(`V3 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); bad++; }
    if (red !== eng) { mismEng++; if (fails.length < 40) fails.push(`V3e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); bad++; }
  }
  audit.v3 = { steps, mismatches_claim: mismCl, mismatches_engine: mismEng };
}
// V4: D4 step-rewrite from {D3 claims, D2 claims, OFF0 d=5 claim} + engine d5 (the obstruction). s=1..14, k=1..16
{
  let steps = 0, mismCl = 0, mismEng = 0;
  for (let s = 1; s <= 14; s++) for (const X of parts(s)) for (let k = 1; k <= 16; k++) {
    const opts = new Set();
    for (const Y of aChildren(X)) opts.add(d3claim(s - 1, Y, k));          // D3 point of child Y at offset k
    if (hasOne(X)) opts.add(d2claim(s - 1, removeOne(X), k));              // D2 point of Z at offset k
    if (s >= 5) opts.add(1 ^ (k >= 2 ? H(s + k - 1, X, s - 5) : off0claim(s, X, 5)));
    const red = mex(opts);
    const cl = d4claim(s, X, k);
    const eng = H(s + k, X, s - 4);
    steps++;
    if (red !== cl) { mismCl++; if (fails.length < 40) fails.push(`V4 s=${s} X=[${X.join(',')}] k=${k} claim=${cl} rewrite=${red}`); bad++; }
    if (red !== eng) { mismEng++; if (fails.length < 40) fails.push(`V4e s=${s} X=[${X.join(',')}] k=${k} eng=${eng} rewrite=${red}`); bad++; }
  }
  audit.v4 = { steps, mismatches_claim: mismCl, mismatches_engine: mismEng };
}
// V5: [m,1] STAIRCASE vs engine (K3548 V5 replica, d=1..8) + d4claim/stairClaim consistency at d=4
{
  let c = 0;
  for (let m = 2; m <= 14; m++) {
    const X = [m, 1]; const s = m + 1;
    for (let d = 1; d <= 8; d++) for (let k = 1; k <= 16; k++) {
      const v = H(s + k, X, s - d);
      chk('V5', v === stairClaim(m, d, k), `m=${m} d=${d} k=${k} got=${v} exp=${stairClaim(m, d, k)}`);
      c++;
    }
    for (let k = 1; k <= 16; k++) {
      chk('V5', d4claim(s, X, k) === stairClaim(m, 4, k), `consistency m=${m} k=${k}`);
      c++;
    }
  }
  audit.v5 = c;
}
// V6: TAMPER — each perturbed d4claim must be detected (det > 0) on s=1..12, k=1..12
{
  function d4claimT(s, X, k, fl) {
    const base = fl.flipBase ? 1 - (s % 2) : s % 2;
    const mu = minOf(X);
    if (allOnes(X)) {
      if (s <= 3) return base;
      if (s === 4) return k === 1 ? 1 : 0;
      if (s % 2 === 1) return (k === 3) ? 0 : 1;
      if (fl.noAllOnesK5) return (k === 1) ? 1 : 0;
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
      const T = fl.threshMu1 ? mu - 1 : mu - 2;
      if (k % 2 !== s % 2 && k <= T) return (k === mu - 2) ? 2 : (s + 1) % 2;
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
      if (m === 3) return fl.fake31defect && k === 1 && s % 2 === 0 ? 2 : base;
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
    if (fl.flipR3Parity) return (k === 1 && s % 2 === 1) ? 2 : base;
    return (k === 1 && s % 2 === 0) ? 2 : base;
  }
  const variants = [
    ['T1-flip-r>=3-parity', { flipR3Parity: true }],
    ['T2-fake-[3,1^r]-defect', { fake31defect: true }],
    ['T3-1free-threshold-mu-1', { threshMu1: true }],
    ['T4-flip-base', { flipBase: true }],
    ['T5-allones-even-no-k5', { noAllOnesK5: true }],
    ['T6-remove-[2,1^r]-defect', { no21defect: true }],
  ];
  // T6 needs its own hook: treat [2,1^r] as clean
  function d4claimT6(s, X, k) {
    const r = X.filter(x => x === 1).length;
    const Y = X.filter(x => x !== 1);
    if (r >= 3 && Y.length === 1 && Y[0] === 2) return s % 2;  // tampered: clean
    return d4claim(s, X, k);
  }
  audit.v6 = {};
  for (const [name, fl] of variants) {
    let det = 0;
    if (name === 'T6-remove-[2,1^r]-defect') {
      for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++)
        if (d4claimT6(s, X, k) !== H(s + k, X, s - 4)) det++;
    } else {
      for (let s = 1; s <= 12; s++) for (const X of parts(s)) for (let k = 1; k <= 12; k++)
        if (d4claimT(s, X, k, fl) !== H(s + k, X, s - 4)) det++;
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
