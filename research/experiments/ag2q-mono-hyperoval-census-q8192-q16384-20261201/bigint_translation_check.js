#!/usr/bin/env node
// EXACT (BigInt) translation-orbit structure check for all h in 5..40.
// Motivation: naive double `a*b % n` loses exactness once a*b >= 2^53 (n >= 2^26.5),
// so double-based six-closure arithmetic is unreliable for h >= 27 (observed artifact:
// the double version reports h=28 orbit(2) "size 5" / orbit(2^5) "size 8"; S_3 orbits
// have size <= 6). This script redoes the K1486 structural claims with exact arithmetic:
//  (1) orbit(2^i) contains 2^(h-i)   (2) sizes: 3 for orbit(2) else 6
//  (3) pairwise disjoint over inverse classes   (4) union = 3 + 6(phi(h)/2 - 1)
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function phi(h) { let c = 0; for (let i = 1; i <= h; i++) if (gcd(i, h) === 1) c++; return c; }
function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function bigInv(x, n) { // exact egcd inverse mod n (BigInt), caller ensures gcd=1
  let [oldr, r] = [x, n], [olds, s] = [1n, 0n];
  while (r !== 0n) { const q = (oldr - (oldr % r)) / r; [oldr, r] = [r, oldr - q * r]; [olds, s] = [s, olds - q * s]; }
  return ((olds % n) + n) % n;
}
function sixClosureBig(d0, n) { // BigInt; returns sorted array of BigInt
  d0 = ((d0 % n) + n) % n;
  const set = new Set(); const stack = [d0];
  while (stack.length) {
    const x = stack.pop();
    if (set.has(x) || x === 0n || gcdBig(x, n) !== 1n) continue;
    set.add(x);
    const ix = bigInv(x, n); stack.push(ix);
    const omx = ((1n - x) % n + n) % n;
    if (gcdBig(omx, n) === 1n) {
      stack.push(omx); stack.push(bigInv(omx, n));
      const xm1 = ((x - 1n) % n + n) % n;
      if (gcdBig(xm1, n) === 1n) { stack.push((x * bigInv(xm1, n)) % n); stack.push((xm1 * ix) % n); }
    }
  }
  return [...set].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
let allOk = true;
const fails = [];
for (let h = 5; h <= 40; h++) {
  const nB = (1n << BigInt(h)) - 1n;
  const seedSeen = new Set(); const orbits = [];
  for (let i = 1; i <= h - 1; i++) {
    if (gcd(i, h) !== 1) continue;
    const e = 1n << BigInt(i);
    if (seedSeen.has(e)) continue;
    const cl = sixClosureBig(e, nB); cl.forEach(x => seedSeen.add(x));
    orbits.push({ i, elems: cl });
  }
  let ok = true; const bad = [];
  for (const o of orbits) {
    const expected = (o.i === 1 || o.i === h - 1) ? 3 : 6;
    if (o.elems.length !== expected) { ok = false; bad.push('i=' + o.i + ' size=' + o.elems.length); }
  }
  for (let i = 1; i < h; i++) { if (gcd(i, h) !== 1) continue;
    if (!seedSeen.has(1n << BigInt(h - i))) { ok = false; bad.push('merge i=' + i); } }
  for (let a = 0; a < orbits.length; a++) for (let b = a + 1; b < orbits.length; b++) {
    const sa = new Set(orbits[a].elems);
    if (orbits[b].elems.some(x => sa.has(x))) { ok = false; bad.push('overlap ' + orbits[a].i + '/' + orbits[b].i); } }
  const pred = 3 + 6 * (phi(h) / 2 - 1);
  if (seedSeen.size !== pred) { ok = false; bad.push('union=' + seedSeen.size + ' pred=' + pred); }
  if (!ok) { allOk = false; fails.push('h=' + h + ': ' + bad.join('; ')); }
  console.log('h=' + h + (h % 2 === 0 ? ' even' : ' ODD ') + ' orbits=' + orbits.length + ' union=' + seedSeen.size + ' pred=' + pred + ' ' + (ok ? 'ALL_OK' : 'FAIL ' + bad.join('; ')));
}
console.log('ALL h=5..40 exact: ' + (allOk ? 'ALL_OK' : 'FAIL'));
console.log('fails: ' + JSON.stringify(fails));
