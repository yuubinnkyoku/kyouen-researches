// probe_q16_t2boundary.js — K1438: T2 (u=|H∩ℓ∞|) の境界 t=q/2+1 の q=16 実験 + 構成的 T5 witness。
// 予想 (prereg): t ≥ 10 (=q/2+2) では u==hinf 常時、t=9/8 では違反 (u>hinf) が正の率で出る。
// T5 [PROVEN-constructive]: 任意の偶数 q, hinf=0 の hyperoval H, d ∈ ℓ∞\H に対し
// d を通る H-secant (q/2+1 本のアフィン線) から 1 点ずつ選んだ S は |S|=q/2+1 で
// d が未決定 → u(S) ≥ 1 > 0 = hinf。T2 の q/2+2 は最適。
'use strict';
const fs = require('fs');
const path = require('path');

// ---------- GF(16) ----------
const Q = 16, H = 4, MOD = 0x13; // x^4 + x + 1
const exp = new Uint8Array(2 * Q); const log = new Uint8Array(Q);
{
  let x = 1;
  for (let i = 0; i < Q - 1; i++) { exp[i] = x; log[x] = i; x = x << 1; if (x & (1 << H)) x ^= MOD; }
  for (let i = Q - 1; i < 2 * Q; i++) exp[i] = exp[i - (Q - 1)];
}
function gmul(a, b) { if (a === 0 || b === 0) return 0; return exp[log[a] + log[b]]; }
function gdiv(a, b) { if (a === 0) return 0; return exp[log[a] + (Q - 1) - log[b]]; }
function det3(a, b, c) {
  return gmul(a[0], gmul(b[1], c[2])) ^ gmul(a[0], gmul(b[2], c[1]))
       ^ gmul(b[0], gmul(c[1], a[2])) ^ gmul(b[0], gmul(c[2], a[1]))
       ^ gmul(c[0], gmul(a[1], b[2])) ^ gmul(c[0], gmul(a[2], b[1]));
}

// ---------- PG points: affine id = y*16+x (0..255), 256+m slope-infinity (0..15), 272 vertical ----------
const NPG = 273;
function homOf(id) {
  if (id < 256) return [id & 15, id >>> 4, 1];
  if (id <= 271) return [1, id - 256, 0];
  return [0, 1, 0];
}
const HOM = new Array(NPG); for (let i = 0; i < NPG; i++) HOM[i] = homOf(i);

const linePts = new Array(273); // line id: 0..255: y=m*x+b (m*16+b); 256..271: x=c; 272: infinity
for (let m = 0; m < 16; m++) for (let b = 0; b < 16; b++) {
  const pts = [];
  for (let x = 0; x < 16; x++) { const y = gmul(m, x) ^ b; pts.push(y * 16 + x); }
  pts.push(256 + m);
  linePts[m * 16 + b] = pts;
}
for (let c = 0; c < 16; c++) {
  const pts = []; for (let y = 0; y < 16; y++) pts.push(y * 16 + c); pts.push(272);
  linePts[256 + c] = pts;
}
{ const pts = []; for (let m = 0; m < 16; m++) pts.push(256 + m); pts.push(272); linePts[272] = pts; }
for (let li = 0; li < 273; li++) if (linePts[li].length !== 17) throw new Error('line size');

// ---------- PRNG ----------
function mkprng(seed) {
  let s = seed >>> 0; if (s === 0) s = 0x9e3779b9;
  return function () {
    s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0;
    return s;
  };
}
function shuffledOrder(n, prng) {
  const a = new Int32Array(n); for (let i = 0; i < n; i++) a[i] = i;
  for (let i = n - 1; i > 0; i--) { const j = prng() % (i + 1); const t = a[i]; a[i] = a[j]; a[j] = t; }
  return a;
}

// ---------- affine utilities ----------
function isCapAff(ids) {
  const n = ids.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const x1 = ids[i] & 15, y1 = ids[i] >>> 4, x2 = ids[j] & 15, y2 = ids[j] >>> 4;
    const sl = (x1 === x2) ? -1 : gdiv(y2 ^ y1, x2 ^ x1);
    for (let k = j + 1; k < n; k++) {
      const x3 = ids[k] & 15, y3 = ids[k] >>> 4;
      const sl3 = (x1 === x3) ? -1 : gdiv(y3 ^ y1, x3 ^ x1);
      if (sl === sl3) return false;
    }
  }
  return true;
}
function uOf(ids) { // undetermined directions out of q+1 = 17
  const seen = new Uint8Array(17); let cov = 0;
  for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) {
    const x1 = ids[i] & 15, y1 = ids[i] >>> 4, x2 = ids[j] & 15, y2 = ids[j] >>> 4;
    if (x1 === x2) { if (!seen[16]) { seen[16] = 1; cov++; } }
    else { const sl = gdiv(y2 ^ y1, x2 ^ x1); if (!seen[sl]) { seen[sl] = 1; cov++; } }
  }
  return 17 - cov;
}
function pgArcCheck(A) {
  const inA = new Uint8Array(NPG); for (const p of A) inA[p] = 1;
  for (let i = 0; i < A.length; i++) for (let j = i + 1; j < A.length; j++) {
    const p = HOM[A[i]], q = HOM[A[j]];
    for (let k = j + 1; k < A.length; k++) if (det3(p, q, HOM[A[k]]) === 0) return false;
  }
  return true;
}
function infCount(A) { let c = 0; for (const p of A) if (p >= 256) c++; return c; }

// ---------- hyperoval machinery ----------
const REG_HYPEROVAL = (() => {
  const pts = [];
  for (let t = 0; t < 16; t++) pts.push([t, gmul(t, t), 1]);
  pts.push([0, 1, 0]); pts.push([1, 0, 0]);
  return pts; // 18 homogeneous points
})();
function applyM(M, p) {
  const out = [0, 0, 0];
  for (let i = 0; i < 3; i++) out[i] = gmul(M[i][0], p[0]) ^ gmul(M[i][1], p[1]) ^ gmul(M[i][2], p[2]);
  return out;
}
function canonId(v) {
  const [X, Y, Z] = v;
  if (Z !== 0) return gdiv(Y, Z) * 16 + gdiv(X, Z);
  if (X !== 0) return 256 + gdiv(Y, X);
  return 272;
}
function randomProjectivity(prng) {
  for (;;) {
    const M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) M[i][j] = prng() % 16;
    if (det3(M[0], M[1], M[2]) !== 0) return M;
  }
}
function randomHyperoval(prng) {
  const M = randomProjectivity(prng);
  const ids = REG_HYPEROVAL.map(p => canonId(applyM(M, p)));
  if (new Set(ids).size !== 18) throw new Error('not injective');
  if (!pgArcCheck(ids)) throw new Error('not arc');
  return ids;
}
function hyperovalSection(t, prng) { // random t-subset of affine points, with target hinf if given
  for (;;) {
    const Hh = randomHyperoval(prng);
    const aff = Hh.filter(p => p < 256);
    if (aff.length < t) continue;
    const idx = shuffledOrder(aff.length, prng);
    const S = []; for (let i = 0; i < t; i++) S.push(aff[idx[i]]);
    return { S, H: Hh };
  }
}

// ---------- T5 constructive witness ----------
function t5Witness(prng) {
  for (;;) {
    const Hh = randomHyperoval(prng);
    if (infCount(Hh) !== 0) continue; // hinf = 0 required
    // pick direction d on l_inf not in H (all 17 infinity points: 16 slopes + vertical)
    const d = 256 + (prng() % 17 === 16 ? 16 : prng() % 16); // slope direction or vertical
    const dv = HOM[d];
    // secant lines of H through d: affine lines with direction d containing 2 H points
    const aff = Hh.filter(p => p < 256);
    const groups = new Map(); // line id -> H points on it
    for (const p of aff) {
      const x = p & 15, y = p >>> 4;
      let lid;
      if (d === 272) lid = 256 + x; // vertical: line x=c
      else { const m = d - 256; lid = m * 16 + (y ^ gmul(m, x)); }
      if (!groups.has(lid)) groups.set(lid, []);
      groups.get(lid).push(p);
    }
    const secants = [...groups.entries()].filter(([, v]) => v.length === 2);
    if (secants.length !== 9) throw new Error('expected 9 secants through d, got ' + secants.length);
    // pick one point from each secant
    const S = secants.map(([, v]) => v[prng() % 2]);
    if (new Set(S).size !== 9) throw new Error('dup');
    return { S, H: Hh, d };
  }
}

// ---------- main ----------
const SEED = 73002;
function main() {
  const outfile = process.argv[2] || 'out/probe_q16_t2boundary.json';
  fs.mkdirSync(path.dirname(outfile), { recursive: true });
  const out = { q: 16, gf: 'GF(2)[t]/(t^4+t+1) mod 0x13', seed: SEED,
    conventions: 'affine id=y*16+x; PG 256+m slope-infinity, 272 vertical-infinity; u over 17 directions' };

  // Part A: random hyperoval sections, t in {8,9,10,11}, 2000 each
  const A = [];
  for (const t of [8, 9, 10, 11]) {
    const prng = mkprng(SEED + t);
    let viol = 0; const us = {}; const violRecs = []; const firstRecs = [];
    for (let i = 0; i < 2000; i++) {
      const { S, H: Hh } = hyperovalSection(t, prng);
      if (!isCapAff(S)) throw new Error('not cap');
      const u = uOf(S);
      const hinf = infCount(Hh);
      us[u] = (us[u] || 0) + 1;
      if (u !== hinf) { viol++; if (violRecs.length < 25) violRecs.push({ t, idx: i, u, hinf, S }); }
      if (firstRecs.length < 5) firstRecs.push({ t, idx: i, u, hinf, S });
    }
    A.push({ t, n: 2000, violations: viol, u_hist: us, violation_records: violRecs, first_records: firstRecs });
    console.error('A t=' + t + ' violations=' + viol + '/2000 uHist=' + JSON.stringify(us));
  }
  out.partA = A;

  // Part B: 100 constructive T5 witnesses
  const prng = mkprng(SEED + 99);
  const B = [];
  for (let i = 0; i < 100; i++) {
    const { S, H: Hh, d } = t5Witness(prng);
    if (!isCapAff(S)) throw new Error('T5 S not cap');
    if (S.length !== 9) throw new Error('T5 size');
    const u = uOf(S);
    const hinf = infCount(Hh);
    if (hinf !== 0) throw new Error('T5 hinf');
    if (!pgArcCheck(Hh)) throw new Error('T5 H not arc');
    B.push({ idx: i, u, hinf, d, S, H: Hh });
    if (u < 1) throw new Error('T5 violation: u=' + u + ' (d should be undetermined)');
  }
  const uh = {}; for (const b of B) uh[b.u] = (uh[b.u] || 0) + 1;
  out.partB = { n: 100, min_u: Math.min(...B.map(b => b.u)), u_hist: uh, records: B.slice(0, 25) };
  console.error('B T5 witnesses: 100/100 u>=1, uHist=' + JSON.stringify(uh));

  fs.writeFileSync(outfile, JSON.stringify(out));
  console.error('written ' + outfile);
}
main();
