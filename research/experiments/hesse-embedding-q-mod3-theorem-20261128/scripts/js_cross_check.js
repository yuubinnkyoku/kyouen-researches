#!/usr/bin/env node
// Independent re-implementation (JS) of the anchored Hesse sweep for
// GF(16) = GF(2)[x]/(x^4+x+1) and GF(27) = GF(3)[x]/(x^3+2x+1).
// Checks: anchored valid count = (q-1)^2 * m(q), uniformity, all valid t are
// roots of t^2+t+1.  No shared code with the Python implementation.
"use strict";

function makeGF(p, irr) {
  // elements: arrays of coefficients [c0..c_{k-1}]; field of size p^k
  const k = irr.length - 1;
  const size = Math.pow(p, k);
  const toInt = (arr) => arr.reduce((s, c, i) => s + c * Math.pow(p, i), 0);
  const fromInt = (v) => {
    const a = new Array(k).fill(0);
    for (let i = 0; i < k; i++) { a[i] = v % p; v = Math.floor(v / p); }
    return a;
  };
  const add = (x, y) => x.map((c, i) => (c + y[i]) % p);
  const sub = (x, y) => x.map((c, i) => (c - y[i] + p) % p;
  const mullod = (x, y) => {
    if (k === 1) return [ (x[0] * y[0]) % p ];
    const r = new Array(2 * k - 1).fill(0);
    for (let i = 0; i < k; i++) for (let j = 0; j < k; j++)
      r(i + j] = (r(i + j] + x[i] * y[j]) % p;
    for (let d = 2 * k - 2; d >= k; d--) {
      const c = r[d]; if (!c) continue;
      for (let i = 0; i <= k; i++) r[d - k + i] = (r[d - k + i] - c * irr[i] + p * 1000) % p;
      r[d] = 0;
    }
    return r.slice(0, k);
  };
  const isZero = (x) => x.every(c => c === 0);
  const pow_ = (x, e) => { let acc = fromInt(1); while (e) { if (e & 1) acc = mullod(acc, x); x = mullod(x, x); e >>>= 1; } return acc; };
  const inv = (x) => pow_(x, size - 2);
  const elts = [];
  for (let v = 0; v < size; v++) elts.push(fromInt(v));
  return { p, k, size, add, sub, mul: mulmod, inv, isZero, elts, toInt };
}

function sweep(F) {
  const q = F.size;
  const one = F.elts[1], zero = F.elts[0];
  const X = (P, Q) => [
    F.sub(F.mul(P[1], Q[2]), F.mul(P[2], Q[1])),
    F.sub(F.mul(P[2], Q[0]), F.mul(P[0], Q[2])),
    F.sub(F.mul(P[0], Q[1]), F.mul(P[1], Q[0])),
  ];
  const det3 = (P, Q, R) => {
    let t = zero;
    for (let i = 0; i < 3; i++) {
      const j = (i + 1) % 3, k = (i + 2) % 3;
      t = F.add(t, F.mul(F.mul(P[i], Q[j]), R[k]));
      t = F.sub(t, F.mul(F.mul(P[i], Q[k]), R[j]));
    }
    return t;
  };
  const a = [one, zero, zero], b = [zero, one, zero], d = [zero, zero, one];
  const DESIGN = [["a","b","c"],["d","e","f"],["g","h","i"],["a","d","g"],["b","e","h"],
    ["c","f","i"],["a","e","i"],["b","f","g"],["c","d","h"],["a","f","h"],["b","d","i"],["c","e","g"]];
  const designSet = new Set(DESIGN.map(t => t.slice().sort().join("")));
  const NAME = "abcdefghi";
  const others = [];
  for (let x = 0; x < 9; x++) for (let y = x+1; y < 9; y++) for (let z = y+1; z < 9; z++) {
    const key = [NAME[x],NAME[y],NAME[z]].sort().join("");
    if (!designSet.has(key)) others.push([NAME[x],NAME[y],NAME[z]]);
  }
  if (others.length !== 72) throw new Error("72 check");
  const nonzero = F.elts.filter(x => !F.isZero(x));
  if (nonzero.length !== q - 1) throw new Error("q-1");
  let anchored = 0;
  const perGD = new Set();
  for (const g of nonzero) for (const dd of nonzero) {
    let cnt = 0;
    const c = [one, g, zero], g_ = [one, zero, dd];
    for (const t of nonzero) {
      const e = [F.add(one, t), g, F.mul(t, dd)];
      const f = X(X(b, g_), X(d, e));
      const h = X(X(a, f), X(b, e));
      const i = X(X(a, e), X(b, d));
      if (!F.isZero(det3(g_, h, i))) continue;
      if (!F.isZero(det3(c, f, i))) continue;
      if (!F.isZero(det3(c, d, h))) continue;
      const pts = { a, b, c, d, e, f, g: g_, h, i };
      let ok = true;
      for (const tri of DESIGN) if (!F.isZero(det3(pts[tri[0]], pts[tri[1]], pts[tri[2]]))) { ok = false; break; }
      if (!ok) continue;
      for (let x = 0; x < 9 && ok; x++) for (let y = x+1; y < 9 && ok; y++) {
        const L = X(pts[NAME[x]], pts[NAME[y]]);
        if (L.every(F.isZero)) ok = false;
      }
      if (!ok) continue;
      for (const tri of others) if (F.isZero(det3(pts[tri[0]], pts[tri[1]], pts[tri[2]]))) { ok = false; break; }
      if (!ok) continue;
      // theorem cross-check
      if (!F.isZero(F.add(F.add(F.mul(t, t), t), one))) throw new Error("valid t not a root of t^2+t+1");
      cnt++;
    }
    perGD.add(cnt);
    anchored += cnt;
  }
  return { q, anchored, uniform: perGD.size === 1, counts: [...perGD] };
}

const F16 = makeGF(2, [1,1,0,0,1]);
const F27 = makeGF(3, [1,2,0,1]);
const r16 = sweep(F16);
const r27 = sweep(F27);
console.log(JSON.stringify({ GF16: r16, GF27: r27 }));
if (r16.anchored !== 450 || !r16.uniform || r16.counts[0] !== 2) { console.error("GF16 MISMATCH"); process.exit(1); }
if (r27.anchored !== 676 || !r27.uniform || r27.counts[0] !== 1) { console.error("GF27 MISMATCH"); process.exit(1); }
console.log("JS cross-check PASS: GF(16) anchored=450 uniform m=2; GF(27) anchored=676 uniform m=1");
