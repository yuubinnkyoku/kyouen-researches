#!/usr/bin/env node
// K1488 — monomial hyperoval exponent census, GF(2^h), implementation B (independent: second primitive polynomial, descending exponent/a/x loops, different RNG seed & multiplier).
// Criterion (K1482 slope-injectivity lemma, proven):
//   M_d = {(t^d,t,1) : t in F_q} U {N=(0,1,0), INF=(1,0,0)} is a hyperoval of PG(2,q)
//   iff (i) gcd(d, q-1) = 1   [kills triples P(x),P(y),N via x^d = y^d]
//   and (ii) for every a in F_q, the slope map x -> (a^d + x^d)/(a + x)
//   is injective on F_q \ {a}   [kills triples P(a),P(x),P(y)].
//   INF is never on a 3-secant through two P-points (coordinate check, PROOF.md S2),
//   and the line N-INF contains no P-point. Hence (i)+(ii) is exhaustive over d.
// a = 0 gives slope x^(d-1) on F_q^*, injective iff gcd(d-1, q-1) = 1 (pre-filter).
// No q x q multiplication table is built (K1484 16MiB lesson): only log/exp tables of size q.
// Usage: node census_a.js <h> <polyHex> [seedLines]
'use strict';
function primeFactors(m) { const fs = []; let x = m; for (let p = 2; p * p <= x; p++) { if (x % p === 0) { fs.push(p); while (x % p === 0) x /= p; } } if (x > 1) fs.push(x); return fs; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function census(h, poly, seedLines) {
  const q = 1 << h, n = q - 1;
  const mulBy2 = v => { let r = v << 1; if (r & q) r ^= poly; return r; };
  const exp2 = new Uint16Array(n + 1); let cur = 1;
  for (let i = 0; i < n; i++) { exp2[i] = cur; cur = mulBy2(cur); }
  let prim = cur === 1; // order of element 2 divides n; check exact order below
  if (prim) for (const p of primeFactors(n)) { let e = 1; const k = n / p; for (let i = 0; i < k; i++) e = mulBy2(e); if (e === 1) { prim = false; break; } }
  const LOG = new Int32Array(q); LOG[0] = -1;
  const EXP2 = new Uint16Array(2 * n);
  for (let i = 0; i < n; i++) LOG[exp2[i]] = i;
  for (let i = 0; i < 2 * n; i++) EXP2[i] = exp2[i % n];
  const INVLOG = new Int32Array(q);
  for (let z = 1; z < q; z++) INVLOG[z] = (n - LOG[z]) % n;
  const members = [];
  // note: members are collected in descending-d order, sorted ascending before output
  const stats = { gcdReject: 0, a0Reject: 0, scanReject: 0, scanned: 0, fullScans: 0 };
  const seen = new Int32Array(q); let stamp = 0;
  const T = new Uint16Array(q);
  for (let d = Math.min(DHI, q - 1); d >= DLO; d--) {
    if (gcd(d, n) !== 1) { stats.gcdReject++; continue; }
    if (d > 1 && gcd(d - 1, n) !== 1) { stats.a0Reject++; continue; }
    if (d === 1) { stats.scanReject++; continue; } // slope identically 1 -> not injective (q > 2)
    T[0] = 0;
    for (let x = 1; x < q; x++) T[x] = EXP2[(LOG[x] * d) % n];
    stats.scanned++;
    let isMember = true;
    for (let a = q - 1; a >= 1 && isMember; a--) {
      const U = T[a]; stamp++;
      let collision = false;
      for (let x = q - 1; x >= 0; x--) {
        if (x === a) continue;
        const s = EXP2[LOG[U ^ T[x]] + INVLOG[a ^ x]];
        if (seen[s] === stamp) { collision = true; break; }
        seen[s] = stamp;
      }
      if (collision) { isMember = false; break; }
    }
    if (isMember) { members.push(d); stats.fullScans++; } else stats.scanReject++;
  }
  // third channel: seeded random lines must meet each member point set in 0 or 2 points
  let rngState = 987654321;
  const rng = () => (rngState = (rngState * 48271) % 2147483647);
  let lineBad = 0, lineChecked = 0;
  for (const d of members) {
    T[0] = 0;
    for (let x = 1; x < q; x++) T[x] = EXP2[(LOG[x] * d) % n];
    for (let li = 0; li < seedLines; li++) {
      const u = rng() % q, v = rng() % q, w = rng() % q;
      if (u === 0 && v === 0 && w === 0) { li--; continue; }
      lineChecked++;
      let cnt = 0;
      for (let t = 0; t < q; t++) {
        let term = w;
        if (u && T[t]) term ^= EXP2[LOG[u] + LOG[T[t]]];
        if (v && t) term ^= EXP2[LOG[v] + LOG[t]];
        if (term === 0) cnt++;
      }
      if (v === 0) cnt++; // N=(0,1,0)
      if (u === 0) cnt++; // INF=(1,0,0)
      if (cnt !== 0 && cnt !== 2) lineBad++;
    }
  }
  console.log('q=' + q + ' poly=0x' + poly.toString(16) + ' drange=[' + DLO + ',' + Math.min(DHI, q - 1) + ']' + ' prim=' + prim + ' members=[' + members.join(',') + '] count=' + members.length +
    ' stats=gcdReject:' + stats.gcdReject + ',a0Reject:' + stats.a0Reject + ',scanReject:' + stats.scanReject + ',scanned:' + stats.scanned + ',fullScans:' + stats.fullScans);
  console.log('third-channel: checked=' + lineChecked + ' bad=' + lineBad);
}
const h = parseInt(process.argv[2], 10), poly = parseInt(process.argv[3], 16), seedLines = process.argv[4] ? parseInt(process.argv[4], 10) : 128;
// optional [dLo dHi]: restrict the census to d in [dLo, min(dHi, q-1)]; default full range.
const DLO = process.argv[5] ? parseInt(process.argv[5], 10) : 1;
const DHI = process.argv[6] ? parseInt(process.argv[6], 10) : (1 << h);
if (DLO < 1 || DHI > (1 << h) || DLO > DHI) throw new Error('bad range');
census(h, poly, seedLines);
