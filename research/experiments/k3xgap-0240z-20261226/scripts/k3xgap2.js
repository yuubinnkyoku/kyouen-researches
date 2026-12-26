// extract Dx value distribution from the shape census (reuse k3xgap.js core)
'use strict';
const MMAX = parseInt(process.env.MMAX || '1000000', 10);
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
const dxDist = new Map(), dxSmall = new Map();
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
      dxDist.set(Dx, (dxDist.get(Dx) || 0) + 1);
      if (Dx <= 6) { const k2 = JSON.stringify([z, Dx, Dy, D]); dxSmall.set(k2, (dxSmall.get(k2) || 0) + 1); }
    }
  }
}
console.log('classes:', classes);
const dxs = [...dxDist.entries()].sort((x, y) => x[0] - y[0]);
console.log('Dx values <= 12:', JSON.stringify(dxs.filter(e => e[0] <= 12)));
console.log('min Dx:', dxs[0][0], '| Dx in {1,2,4} counts:', dxDist.get(1) || 0, dxDist.get(2) || 0, dxDist.get(4) || 0);
console.log('shapes with Dx<=6:', JSON.stringify([...dxSmall.entries()].sort((x,y)=>JSON.parse(x[0])[3]-JSON.parse(y[0])[3]).slice(0,30)));
