#!/usr/bin/env node
// probe_critical2.js — corrected brute force: circles through SW=(0,0) and
// NE=(m,m) with center (a/q, m - a/q) over the FULL range a in (0, mq),
// gcd(a,q)=1, q<=48, m even 4..40. For each circle with >=5 lattice points
// containing (0,0),(m,m):
//   - compute q0 = reduced denominator of the center (odd >=3 = class-relevant,
//     <=2 = excluded from L4 hypotheses)
//   - check the hard case: >=5 points inside [0,m]^2 (=> span-optimal subset
//     with square bbox + corner pair, since span of such subsets = m)
//   - check L4 on the full lattice point set
'use strict';
const V = require('./verify_doubling.js');
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

function circlePoints(m, a, q) {
  const pts = [];
  const B = 3 * m + 2;
  for (let x = -B; x <= B; x++) {
    const A2 = q, B2 = -2 * (m * q - a), C2 = q * x * x - 2 * a * x;
    const disc = B2 * B2 - 4 * A2 * C2;
    if (disc < 0) continue;
    const s = Math.sqrt(disc);
    if (!Number.isInteger(s)) continue;
    for (const y of [(-B2 + s) / (2 * A2), (-B2 - s) / (2 * A2)]) if (Number.isInteger(y)) pts.push([x, y]);
  }
  return [...new Set(pts.map(p => p[0] + ':' + p[1]))].map(k => k.split(':').map(Number)).sort((p, r) => p[0] - r[0] || p[1] - r[1]);
}
function reducedDenom(a, q) { // denominator of a/q reduced
  const g = gcd(a, q); return q / g;
}

let circles = 0, withBoth = 0;
const hardByQ0 = {}, l4violByQ0 = {};
const examples = [];
for (let m = 4; m <= 40; m += 2) {
  for (let q = 1; q <= 48; q++) {
    for (let a = 1; a < m * q; a++) {
      if (gcd(a, q) !== 1) continue;
      const pts = circlePoints(m, a, q);
      if (pts.length < 5) continue;
      if (!pts.some(p => p[0] === 0 && p[1] === 0) || !pts.some(p => p[0] === m && p[1] === m)) continue;
      circles++;
      // reduced denominator of center (a/q, m - a/q): both components a/q and
      // (mq-a)/q share denominator q/gcd... compute q0 as lcm-safe: q0 = q / gcd(a,q,mq-a)? 
      // center = (a/q, (mq-a)/q): common denominator q; reduced per-component denominators
      // q0 is the lcm of the two reduced denominators
      const d1 = reducedDenom(a, q), d2 = reducedDenom(m * q - a, q);
      const q0 = d1 * d2 / gcd(d1, d2);
      withBoth++;
      const inBox = pts.filter(p => p[0] >= 0 && p[0] <= m && p[1] >= 0 && p[1] <= m);
      const n5 = V.ncut5(pts), nd = V.ndiagMin(pts);
      const key = q0 <= 2 ? 'q0<=2' : (q0 % 2 === 1 ? 'q0 odd >=3' : 'q0 even >=4');
      if (inBox.length >= 5) {
        hardByQ0[key] = (hardByQ0[key] || 0) + 1;
        if (examples.length < 12) examples.push({ type: 'HARD', m, a, q, q0, n5, inBoxSize: inBox.length, size: pts.length });
      }
      if (nd > 2 * n5 - 4) {
        l4violByQ0[key] = (l4violByQ0[key] || 0) + 1;
        if (examples.length < 12) examples.push({ type: 'L4VIOL', m, a, q, q0, n5, nd, size: pts.length });
      }
    }
  }
}
console.log('circles through (0,0)&(m,m) with >=5 lattice pts:', withBoth);
console.log('hard-case realizations by center denominator:', JSON.stringify(hardByQ0));
console.log('L4 violations by center denominator:', JSON.stringify(l4violByQ0));
for (const e of examples) console.log(JSON.stringify(e));