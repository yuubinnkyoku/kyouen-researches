// k3endpt.js — survey the remaining bad-config shapes after XGAP-BAD (K3322):
//  B1 (z=4, Dx=0, Dy 1..4), B2 (z=2, Dx=0, Dy 1..3), B3 (z=-2, Dx=0, Dy=1), B3 (z=-2, Dx=3, Dy=1).
// For each k=3 class record how close each shape gets: min realized Dy for Dx=0 per z in {4,2,-2,-4},
// and any occurrence of (z,Dx,Dy) = (-2,3,1) or (-4,3,0)-like shapes.
'use strict';
const MMAX = parseInt(process.env.MMAX || '10000000', 10);
const LIM = Math.max(Math.floor(MMAX / 25), 1000);
const sieve = new Uint8Array(LIM + 1); sieve.fill(1); sieve[0] = sieve[1] = 0;
for (let i = 2; i * i <= LIM; i++) if (sieve[i]) for (let j = i * i; j <= LIM; j += i) sieve[j] = 0;
const isPrime = (n) => n <= LIM && sieve[n] === 1;
const tmp = [];
{
  const amax = Math.ceil(Math.sqrt(LIM));
  for (let b = 1; b <= amax; b++) { const b2 = b * b;
    for (let a = b + 1; ; a++) { const s = a * a + b2; if (s > LIM) break;
      if (s % 12 === 1 && isPrime(s)) tmp.push([s, a, b]); } }
  tmp.sort((x, y) => x[0] - y[0]);
}
const qList = tmp.map(t => t[0]), aList = tmp.map(t => t[1]), bList = tmp.map(t => t[2]);
function repOfP(p) { for (let b = 1; b * b * 2 < p; b++) { const r = p - b * b; const a = Math.round(Math.sqrt(r)); if (a * a === r && a > b) return [a, b]; } return null; }
function classPoints(comps, A0) {
  const pts = [];
  for (const [A, B] of comps) {
    let R0, S0; if (B % 3 === 0) { R0 = A; S0 = B; } else { R0 = B; S0 = A; }
    const target = (3 - A0) % 3;
    const R = ((R0 % 3) + 3) % 3 === target ? R0 : -R0;
    pts.push([R, S0]);
  }
  return pts;
}
let classes = 0;
const dyMinAt0 = new Map();  // z -> min Dy among Dx=0 shapes
const shape31 = [];          // (z=-2, Dx=3, Dy=1) occurrences
const nearMiss = [];         // D in [6, 20) with Dx=0 or (Dx=3, z=-2)
const pmax = Math.floor(Math.sqrt(MMAX));
for (let p = 5; p <= pmax; p++) {
  if (p % 12 !== 5 || !isPrime(p)) continue;
  const [al, be] = repOfP(p);
  const qcap = Math.floor(MMAX / (p * p));
  const a2b2 = al * al - be * be, tw = 2 * al * be;
  for (let qi = 0; qi < qList.length; qi++) {
    const q = qList[qi]; if (q > qcap) break; if (q === p) continue;
    const a = aList[qi], b = bList[qi];
    const z1r = a2b2 * a - tw * b, z1i = -(tw * a + a2b2 * b);
    const z2r = p * a, z2i = -p * b;
    const z3r = a2b2 * a + tw * b, z3i = tw * a - a2b2 * b;
    const comps = [[Math.abs(z1r), Math.abs(z1i)], [z2r, Math.abs(z2i)], [Math.abs(z3r), Math.abs(z3i)]];
    const r = [], S = []; let ok = true;
    for (let j = 0; j < 3; j++) {
      const [c1, c2] = comps[j];
      if (c1 % 3 === 0 && c2 % 3 !== 0) { S.push(c1); r.push(c2); }
      else if (c2 % 3 === 0 && c1 % 3 !== 0) { S.push(c2); r.push(c1); }
      else { ok = false; break; }
    }
    if (!ok) continue;
    const M = p * p * q;
    for (const A0 of [1, 2]) {
      const pts = classPoints(comps, A0);
      const xy = pts.map(([R, S0]) => [(R + A0) / 3, S0 / 3]);
      const xs = xy.map(pt => pt[0]), ys = xy.map(pt => pt[1]);
      classes++;
      const X = Math.max(...xs) - Math.min(...xs);
      const ysort = ys.slice().sort((x, y) => y - x);
      const T = ysort[0] + ysort[1];
      const bb = xs.map((x, i) => x + ys[i]), aa = xs.map((x, i) => x - ys[i]);
      let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
      let qi2 = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi2]) qi2 = i;
      const Dx = X - (xs[pi] - xs[qi2]);
      const Dy = T - (ys[pi] + ys[qi2]);
      const z = aa[pi] - bb[qi2];
      const D = 2 * Math.max(Dy, Dx + z) - z;
      if (Dx === 0 && (z === 4 || z === 2 || z === -2 || z === -4)) {
        const k = z;
        if (!dyMinAt0.has(k) || Dy < dyMinAt0.get(k)) dyMinAt0.set(k, Dy);
      }
      if (z === -2 && Dx === 3 && Dy === 1) shape31.push({ M, p, q, A0, z, Dx, Dy, D });
      if (D < 20 && (Dx === 0 || (z === -2 && Dx === 3))) {
        nearMiss.push({ M, A0, z, Dx, Dy, D });
      }
    }
  }
}
console.log(JSON.stringify({ MMAX, classes, dyMinAt0: Object.fromEntries(dyMinAt0), shape31count: shape31.length, shape31sample: shape31.slice(0, 5) }));
nearMiss.sort((x, y) => x.D - y.D);
console.log('near-miss (D<20, Dx=0 or (z=-2,Dx=3)):', JSON.stringify(nearMiss.slice(0, 25)));
