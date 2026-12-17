#!/usr/bin/env node
// probe_dgap0.js — 2026-12-17 0730z session (high-speed lane s11), batch 2.
// Complete census of classes with dgap = ndiagMin - ncut5 <= 0 over the wide
// corpus (q0=3..33 odd, M<=1e6, M%4!=3, odd+even). Result: exactly 28
// classes at 7 values of M, ALL type-c symmetric (center on the vertical
// axis x=0, w0x=0). The horizontal-code family.
//
// Mechanism (algebra, verified by verify_extremal.py sym checks):
//   type a: rho(x,y)=(1-y,1-x): pairs SHARE u, v -> 2-v   (u preserved)
//   type b: rho(x,y)=(y,x):     pairs SHARE v, u -> -u    (v preserved)
//   type c: rho(x,y)=(-x,y):    (u,v) -> (-v,-u)          (u,v swapped)
//   type d: rho(x,y)=(x,-y):    (u,v) -> (v,u)           (u,v swapped)
// a/b preserve one diagonal coordinate on pairs -> diagonal spread is
// forced UP (slack 0/2 and even -2 live only at a/b). c/d swap u and v ->
// per-pair sign choice acts as a binary code that can compress BOTH ranges
// (dgap can go negative), but never reaches slack < 4 in the corpus.
'use strict';
const V = require('./verify_doubling.js');

function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}
function factorize(M) {
  const f = []; let m = M;
  for (let p = 2; p * p <= m; p++) { while (m % p === 0) { f.push(p); m /= p; } }
  if (m > 1) f.push(m);
  return f.join('*');
}

function main() {
  const found = [];
  for (let q0 = 3; q0 <= 33; q0 += 2) {
    for (let M = 5; M <= 1000000; M += 1) {
      if (M % 4 === 3) continue;
      for (const c of V.classesOf(M, q0)) {
        if (c.pts.length < 5) continue;
        const n = V.ncut5(c.pts), d = V.ndiagMin(c.pts);
        if (d - n <= 0) {
          found.push({ q0, M, factorization: factorize(M), w0: c.w0, size: c.pts.length, n, d, dgap: d - n, slack: 2 * n - 4 - d, sym: symTypes(c.w0, q0).join('') });
        }
      }
    }
  }
  const out = { total: found.length, allTypeCD: found.every(f => f.sym === 'c' || f.sym === 'd'), classes: found };
  require('fs').writeFileSync(__dirname + '/../outputs/dgap0.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ total: found.length, allTypeCD: out.allTypeCD }));
  for (const f of found) console.log(JSON.stringify(f));
}
main();
