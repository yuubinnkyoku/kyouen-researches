#!/usr/bin/env node
// K1486's member-count formula N(h) = 3 + 6(phi(h)/2 - 1) was stated and machine-checked for
// EVEN h=4..30 (translation orbits: orbit(2)=3 elements, others 6, inverse-class merges,
// pairwise disjoint). The h=13/15 censuses (K1491) show the same structure at odd h.
// This script machine-verifies the structural claims for ALL h in 5..31 (odd and even):
//  (1) orbit(2^i) = orbit(2^(h-i)) for gcd(i,h)=1
//  (2) every orbit has size 3 (only orbit(2), i.e. i in {1,h-1}) or 6
//  (3) orbits of distinct inverse classes {i,h-i} are pairwise disjoint
//  (4) union size = 3 + 6(phi(h)/2 - 1)
//  (5) every orbit's 2-power elements are exactly {2^a, 2^(h-a)} (disjointness mechanism)
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function phi(h) { let c = 0; for (let i = 1; i <= h; i++) if (gcd(i, h) === 1) c++; return c; }
function inv(x, n) { x = ((x % n) + n) % n; let [oldr, r] = [x, n], [olds, s] = [1, 0]; while (r !== 0) { const q = Math.floor(oldr / r); [oldr, r] = [r, oldr - q * r]; [olds, s] = [s, olds - q * s]; } return ((olds % n) + n) % n; }
function sixClosure(d0, n) {
  const set = new Set(); const stack = [((d0 % n) + n) % n];
  while (stack.length) { const x = stack.pop(); if (set.has(x) || x === 0 || gcd(x, n) !== 1) continue; set.add(x);
    const ix = inv(x, n); stack.push(ix); const omx = ((1 - x) % n + n) % n;
    if (gcd(omx, n) === 1) { stack.push(omx); stack.push(inv(omx, n)); stack.push((x * inv(((x - 1) % n + n) % n, n)) % n); stack.push(((((x - 1) % n + n) % n) * ix) % n); } }
  return [...set].sort((a, b) => a - b);
}
let allOk = true;
for (let h = 5; h <= 31; h++) {
  const n = (1 << h) - 1;
  const seedSeen = new Set(); const orbits = [];
  for (let i = 1; i <= h - 1; i++) {
    if (gcd(i, h) !== 1) continue;
    let e = 1; for (let k = 0; k < i; k++) e = (e * 2) % n;
    if (seedSeen.has(e)) continue;
    const cl = sixClosure(e, n); cl.forEach(x => seedSeen.add(x));
    orbits.push({ i, elems: cl });
  }
  // (1)+(2)
  let ok12 = true;
  for (const o of orbits) {
    const expected = (o.i === 1 || o.i === h - 1) ? 3 : 6;
    if (o.elems.length !== expected) { ok12 = false; console.log('h=' + h + ' i=' + o.i + ' BAD size ' + o.elems.length); }
  }
  // (1): orbit(2^i) contains 2^(h-i)
  let ok1 = true;
  for (let i = 1; i < h; i++) { if (gcd(i, h) !== 1) continue;
    let e = 1, f = 1; for (let k = 0; k < i; k++) e = (e * 2) % n; for (let k = 0; k < h - i; k++) f = (f * 2) % n;
    if (!sixClosure(e, n).includes(f)) { ok1 = false; console.log('h=' + h + ' i=' + i + ' BAD merge'); }
  }
  // (3) disjoint
  let ok3 = true;
  for (let a = 0; a < orbits.length; a++) for (let b = a + 1; b < orbits.length; b++) {
    const sa = new Set(orbits[a].elems);
    if (orbits[b].elems.some(x => sa.has(x))) { ok3 = false; console.log('h=' + h + ' BAD overlap ' + orbits[a].i + '/' + orbits[b].i); }
  }
  // (4) union size
  const U = new Set(); orbits.forEach(o => o.elems.forEach(x => U.add(x)));
  const pred = 3 + 6 * (phi(h) / 2 - 1);
  const ok4 = U.size === pred;
  // (5) 2-power exactness
  let ok5 = true;
  for (const o of orbits) {
    const pw = new Set(); let v = 1; for (let k = 1; k <= h - 1; k++) { v = (v * 2) % n; pw.add(v); }
    const twoPow = o.elems.filter(x => pw.has(x));
    if (twoPow.length !== 2 && o.elems.length !== 3) ok5 = false;
    if (o.elems.length === 3 && twoPow.length !== 2) ok5 = false; // orbit(2) has {2, 2^(h-1)} powers + q-2
  }
  const ok = ok12 && ok1 && ok3 && ok4 && ok5;
  if (!ok) allOk = false;
  console.log('h=' + h + (h % 2 === 0 ? ' even' : ' ODD ') + ' orbits=' + orbits.length + ' union=' + U.size + ' pred=' + pred + ' checks=' + (ok ? 'ALL_OK' : 'FAIL'));
}
console.log('ALL h=5..31: ' + (allOk ? 'ALL_OK' : 'FAIL'));
