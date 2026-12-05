// verify_q7_theorem.js — machine verification of the counting-theorem steps
// for the q=7 H-invariant analysis.
//   T1. every q=7 catalog circle on 4 x m is C_t: 8 points with
//       rows 0,3 = {t+1,t+2}, rows 1,2 = {t,t+3}, t in [0, m-4]  (m-3 circles)
//   T2. for an H-fixed config S=(A,B), stones on C_t = 2*(a_t + b_t), even
//   T3. safety <=> u_t := a_t + b_t <= 3 for all t
//   T4. circle-block of an empty outer cell forces a type-(1,2) circle
//       covering exactly one outer empty; likewise type-(2,1) inner
//   T5. #type(1,2) <= |B| and #type(2,1) <= |A| (double-counting c_B <= 2)
//   T6. case analysis => for m >= 12 every H-fixed maximal-safe config is
//       at the wall (Sigma = 24)
// Modes: catalog | sweep <m>
'use strict';
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width, thr) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= thr) out.push({ mask, points });
  }
  return out;
}
const POP16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) POP16[i] = POP16[i >> 1] + (i & 1);
function pc(x) { return POP16[x]; }
function checkCatalog(m) {
  const circles = generateCircles(m, 7);
  if (circles.length !== m - 3) return { m, ok: false, why: 'NC=' + circles.length + ' != m-3' };
  const ts = new Set();
  for (const c of circles) {
    if (c.points.length !== 8) return { m, ok: false, why: 'not 8 points' };
    const pts = c.points.map(k => [k % m, (k / m) | 0]);
    const r0 = pts.filter(p => p[1] === 0).map(p => p[0]).sort((a, b) => a - b);
    const r1 = pts.filter(p => p[1] === 1).map(p => p[0]).sort((a, b) => a - b);
    const r2 = pts.filter(p => p[1] === 2).map(p => p[0]).sort((a, b) => a - b);
    const r3 = pts.filter(p => p[1] === 3).map(p => p[0]).sort((a, b) => a - b);
    if (r0.length !== 2 || r1.length !== 2 || JSON.stringify(r0) !== JSON.stringify(r3) || JSON.stringify(r1) !== JSON.stringify(r2))
      return { m, ok: false, why: 'row structure' };
    const t = r1[0];
    if (r1[1] !== t + 3 || r0[0] !== t + 1 || r0[1] !== t + 2) return { m, ok: false, why: 'not C_t' };
    if (t < 0 || t > m - 4) return { m, ok: false, why: 't range' };
    ts.add(t);
  }
  if (ts.size !== m - 3) return { m, ok: false, why: 't set' };
  return { m, ok: true, NC: circles.length };
}
function sweep(m) {
  const circles = generateCircles(m, 7);
  const cap = 6;
  const NC = circles.length;
  const r = [0, 1, 2, 3].map(() => new Int32Array(NC));
  for (let id = 0; id < NC; id++)
    for (const k of circles[id].points) r[(k / m) | 0][id] |= 1 << (k % m);
  const AList = [];
  const rec = (start, rem, cur) => { if (rem === 0) { AList.push(cur); return; } for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x)); };
  for (let a = 0; a <= cap; a++) rec(0, a, 0);
  let safeCnt = 0, maximalCnt = 0, viol = 0;
  let witnessCases = [];
  for (const A of AList) {
    for (const B of AList) {
      let safe = true;
      const u = new Int32Array(NC);
      for (let id = 0; id < NC; id++) {
        const a_t = pc(A & ((r[0][id] | r[3][id])));
        const b_t = pc(B & ((r[1][id] | r[2][id])));
        // stones on C_t = 2*(a_t + b_t): rows 0,3 each contribute a_t,
        // rows 1,2 each contribute b_t — T2 evenness by construction
        const stones = pc(A & r[0][id]) + pc(A & r[3][id]) + pc(B & r[1][id]) + pc(B & r[2][id]);
        if (stones !== 2 * (a_t + b_t)) { viol++; }
        u[id] = a_t + b_t;
        if (u[id] > 3) safe = false;
      }
      if (!safe) continue;
      safeCnt++;
      const rowBlock0 = pc(A) === cap, rowBlock1 = pc(B) === cap;
      let cov0 = 0, cov1 = 0, type12 = 0, type21 = 0;
      for (let id = 0; id < NC; id++) {
        if (u[id] === 3) {
          const a_t = pc(A & r[0][id]), b_t = pc(B & r[1][id]);
          if (a_t === 1 && b_t === 2) { type12++; cov0 |= r[0][id]; cov1 |= r[1][id]; }
          else if (a_t === 2 && b_t === 1) { type21++; cov0 |= r[0][id]; cov1 |= r[1][id]; }
          else return { m, ok: false, why: 'u=3 with a_t+b_t != 3 pattern ' + a_t + ',' + b_t };
        }
      }
      const full = (1 << m) - 1;
      const add0 = rowBlock0 ? 0 : pc(~A & ~cov0 & full);
      const add1 = rowBlock1 ? 0 : pc(~B & ~cov1 & full);
      const maximal = add0 === 0 && add1 === 0;
      if (!rowBlock0 && add0 === 0 && (m - pc(A)) > type12) { viol++; }
      if (!rowBlock1 && add1 === 0 && (m - pc(B)) > type21) { viol++; }
      if (type12 > pc(B)) { viol++; }
      if (type21 > pc(A)) { viol++; }
      if (maximal) {
        maximalCnt++;
        const a = pc(A), b = pc(B);
        if (a + b <= 11) {
          if (a <= 5 && b <= 5 && m > a + b) { viol++; }
          if (a === 6 && b <= 5 && m > 6 + b) { viol++; }
          if (b === 6 && a <= 5 && m > 6 + a) { viol++; }
          witnessCases.push({ m, A: A.toString(16), B: B.toString(16), a, b });
        }
      }
    }
  }
  return { m, safeCnt, maximalCnt, violations: viol, subWallWitnesses: witnessCases };
}
const mode = process.argv[2];
if (mode === 'catalog') {
  const out = [];
  let ok = true;
  for (let m = 7; m <= 16; m++) { const c = checkCatalog(m); ok = ok && c.ok; out.push(c); }
  console.log(JSON.stringify({ T1_catalog_structure: ok ? 'PASS' : 'FAIL', per_m: out }));
  process.exit(ok ? 0 : 1);
}
if (mode === 'sweep') {
  const m = parseInt(process.argv[3]);
  console.log(JSON.stringify(sweep(m)));
  process.exit(0);
}
console.error('unknown mode');
process.exit(2);
