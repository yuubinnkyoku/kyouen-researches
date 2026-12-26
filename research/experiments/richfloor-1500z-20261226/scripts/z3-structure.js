#!/usr/bin/env node
// z3-structure.js — locate Z1/Z2/Z3 (and excess points) in the Gaussian roster
// of M=(t^2+h^2)(b^2+h^2) as twist vectors over the split primes.
// For each split prime p^e || M we record how many copies of pi_p (vs conj)
// divide each standard element. Z1=(t+hi)(b-hi), Z2=(t+hi)(b+hi),
// Z3=(|A3|,y3) (c=k point of the CLASS-CONIC ellipse), excess = other points.
// Usage: node z3-structure.js HMIN HMAX OUT.json [MAXREC]
'use strict';
const { famBand, classPointsConic } = require('./conic-class.js');
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');

function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function gdiv(a, b) { // exact gaussian division
  const n = b[0] * b[0] + b[1] * b[1];
  const num = gmul(a, [b[0], -b[1]]);
  if (num[0] % n !== 0n || num[1] % n !== 0n) return null;
  return [num[0] / n, num[1] / n];
}
function sqrtMinus1(p) {
  for (let g = 2n; g < p; g++) {
    let x = 1n, e = (p - 1n) / 4n, base = g % p;
    while (e > 0n) { if (e & 1n) x = x * base % p; base = base * base % p; e >>= 1n; }
    if ((x * x) % p === p - 1n) return x;
  }
  throw new Error('no sqrt(-1) for ' + p);
}
function gaussianPrime(p) { // [x,y] with x^2+y^2=p, x>y>0 canonical-ish
  const x = sqrtMinus1(p);
  let r0 = [p, 0n], r1 = [x % p, 1n];
  let guard = 0;
  while (guard++ < 200) {
    const n1 = r1[0] * r1[0] + r1[1] * r1[1];
    if (n1 === p) return r1;
    const num0 = r0[0] * r1[0] + r0[1] * r1[1];
    const num1 = -r0[0] * r1[1] + r0[1] * r1[0];
    const q0 = num0 / n1, q1 = num1 / n1;
    const qq0 = num0 - q0 * n1 > n1 / 2n ? q0 + 1n : q0;
    const qq1 = num1 - q1 * n1 > n1 / 2n ? q1 + 1n : q1;
    const r2 = [r0[0] - qq0 * r1[0] + qq1 * r1[1], r0[1] - qq0 * r1[1] - qq1 * r1[0]];
    r0 = r1; r1 = r2[0] < 0n ? [-r2[0], -r2[1]] : r2;
  }
  throw new Error('gaussianPrime fail ' + p);
}
// how many copies of pi divide g (g assumed to have norm divisible by p^a)
function piExp(g, pi, p) {
  let a = 0, cur = [g[0], g[1]];
  while (true) {
    const q = gdiv(cur, pi);
    if (!q) break;
    cur = q; a++;
  }
  return a;
}
// full twist profile of a Gaussian integer g with N(g)=M-ish: per split prime
// p^e: a = #pi copies. Returns Map p -> a. Also unit and residual norm check.
function twistProfile(g, splitPow) {
  const prof = {};
  let cur = [g[0], g[1]];
  for (const { p, e, pi } of splitPow) {
    const a = piExp(cur, pi, p);
    prof[p.toString()] = a;
    for (let i = 0; i < a; i++) cur = gdiv(cur, pi);
  }
  // residual must be a unit times inert base (norm = inertBase^2)
  return { prof, resid: cur };
}

const HMIN = Number(process.argv[2] || 3);
const HMAX = Number(process.argv[3] || 999);
const OUT = process.argv[4];
const MAXREC = Number(process.argv[5] || 40);
if (!OUT) { console.error('usage: node z3-structure.js HMIN HMAX OUT.json [MAXREC]'); process.exit(1); }

const out = [];
for (let h = HMIN; h <= HMAX; h += 4) {
  const cands = famBand(h);
  for (const cand of cands) {
    const { t, b } = cand;
    const { pts } = classPointsConic(h, t, b);
    const ic = pts.length;
    // take: all failures + the smallest-R witnesses, up to MAXREC per band-ish
    const th2 = BigInt(t) * BigInt(t) + BigInt(h * h);
    const bh2 = BigInt(b) * BigInt(b) + BigInt(h * h);
    const fa = factorBig(th2), fb = factorBig(bh2);
    const fall = new Map();
    for (const [p, e] of fa) fall.set(p, (fall.get(p) || 0) + e);
    for (const [p, e] of fb) fall.set(p, (fall.get(p) || 0) + e);
    let R = 1;
    const splitPow = [];
    let inertBase = 1n;
    for (const [p, e] of fall) {
      if (Number(p % 4n) === 1) {
        R *= (e + 1);
        splitPow.push({ p, e, pi: gaussianPrime(p) });
      } else inertBase *= p ** BigInt(e / 2);
    }
    if (ic === 3 && R > 64 && out.length >= MAXREC) continue;
    if (ic === 3 && out.filter(o => o.h === h).length >= 2) continue;
    // source tags: which side each split prime comes from
    const src = {};
    for (const { p } of splitPow) {
      const inA = fa.has(p), inB = fb.has(p);
      src[p.toString()] = inA && inB ? 'AB' : inA ? 'A' : 'B';
    }
    const k = h + 1;
    const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
    const rec = { h, F: cand.F, t, b, ic, R, src, primes: [], std: {}, excess: [] };
    // standard elements as Gaussian integers
    const Z1 = [A1, BigInt(h * (b - t))];           // (t+hi)(b-hi)
    const Z2 = [A1 - 2n * BigInt(h * h), BigInt(h * (t + b))]; // (t+hi)(b+hi)
    const gammaOf = (p) => { // conic point -> gamma
      const o = BigInt(p.o);
      return [o, BigInt(2 * h * p.y)];
    };
    for (const name of ['Z1', 'Z2']) {
      const g = name === 'Z1' ? Z1 : Z2;
      const tp = twistProfile(g, splitPow);
      rec.std[name] = tp.prof;
    }
    for (const pt of pts) {
      const g = gammaOf(pt);
      const tp = twistProfile(g, splitPow);
      const isStd = pt.c === 0 || pt.c === 1 || pt.c === k;
      const tag = pt.c === 0 ? 'Z1' : pt.c === 1 ? 'Z2' : pt.c === k ? 'Z3' : 'X';
      rec.primes.push({ p: null }); // placeholder removed below
      (isStd ? (rec.std[tag] = tp.prof) : rec.excess.push({ c: pt.c, y: pt.y, prof: tp.prof, ray: pt.ray }));
    }
    rec.primes = splitPow.map(s => ({ p: s.p.toString(), e: s.e }));
    // sanity: Z1/Z2 profiles must match (t+hi)(b∓hi) via direct factorization
    out.push(rec);
    if (out.length >= MAXREC * 3) break;
  }
  if (out.length >= MAXREC * 3) break;
}
fs.writeFileSync(OUT, JSON.stringify(out, null, 1) + '\n');
console.error('records: ' + out.length);
