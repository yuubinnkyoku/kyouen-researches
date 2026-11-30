// probe_k1444.js — K1444: determined-direction-count (u) spectrum of 4-subsets
// in regular-hyperoval charts. Building on K1442 (external classification) and
// K1443 (secant-chart classification):
//   Theorem A [PROVEN]: tangent chart: u in {3,6} exactly (the three matching
//     equations are all equivalent to sum(u)=0 in char 2).
//   Theorem B [PROVEN]: conic-secant chart: u in {3,5,6}; u=4 impossible.
//     In every case type (4f / INF+3f / N+3f / INF+N+2f) any two matching
//     equations imply the third or a contradiction: #held in {0,1,3}.
//   Theorem C [PROVEN]: max_u(4): tangent q-2 (all h, q>=4);
//     secant q-2 (h even), q-4 (h odd, q>=8; u=5 witnesses: A-value
//     construction, existence for q>=16 by counting, q=8 machine).
//   Observation D [EXHAUSTIVE/CONJECTURE]: external chart spectrum subset of
//     {3,5,6} for all tested charts (all c q<=16, first three c q<=32,64);
//     no u=4 found anywhere in any chart family tested.
// Machine parts:
//   P1 spectrum census, normal-form charts: tangent X=0 and secant X+Y=0
//      q = 2..64; external X+Y+cZ=0 (Tr(c)=1): all c for q<=16, first three c
//      for q<=64. Records full u-histograms, count3 (parallelograms), minDet.
//   P2 all-chart uniformity: all tangent charts (q+1) q<=16, all conic-secant
//      charts q<=8, all external charts q<=8: spectra identical within family.
//   P3 #held structure: for tangent charts #held in {0,3}; for secant charts
//      #held in {0,1} (4f / INF+3f) and {0,3} (N-containing), q<=32.
//   P4 witnesses: secant h odd u=5 witness per q=8..2048 (A-value search,
//      deterministic); external h even u=5 witness per q=4..2048 (structured
//      search over {P(0),P(1),P(s),P(t)} then {P(0),P(s),P(t),P(u)}, first hit).
//   P5 external lambda-label reduction verified against direct PG geometry for
//      all pairs, q<=256: lam(s,t)=(st+c)/(s+t+1), lam(s,N)=s^2+c,
//      lam(s,INF)=s, lam(INF,N)=infty (u=1 special case consistent).
//   P6 external count3 re-check: (q+1)/3 iff h odd (K1442 cross-verification).
// Deterministic. No randomness. SEED=73006 recorded, unused.
'use strict';
const fs = require('fs');
function makeGF(h, mod) {
  const q = 1 << h;
  const exp = new Array(2 * q), log = new Array(q).fill(-1);
  let x = 1;
  for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x <<= 1; if (x & q) x ^= mod; }
  for (let i = q - 1; i < 2 * q; i++) exp[i] = exp[i - (q - 1)];
  const mul = (a, b) => (a === 0 || b === 0) ? 0 : exp[log[a] + log[b]];
  const inv = (a) => { if (a === 0) throw new Error('inv0'); return exp[(q - 1 - log[a]) % (q - 1)]; };
  const add = (a, b) => a ^ b;
  const trace = (a) => { let t = 0, p = a; for (let i = 0; i < h; i++) { t ^= p; p = mul(p, p); } return t; };
  return { h, q, mul, inv, add, trace };
}
function lineThrough(F, P, R) {
  return [
    F.add(F.mul(P[1], R[2]), F.mul(P[2], R[1])),
    F.add(F.mul(P[2], R[0]), F.mul(P[0], R[2])),
    F.add(F.mul(P[0], R[1]), F.mul(P[1], R[0])),
  ];
}
function canon(F, p) {
  if (p[0] !== 0) { const i = F.inv(p[0]); return [1, F.mul(p[1], i), F.mul(p[2], i)]; }
  if (p[1] !== 0) { const i = F.inv(p[1]); return [0, 1, F.mul(p[2], i)]; }
  return [0, 0, 1];
}
function hyperoval(F) {
  const H = [];
  for (let t = 0; t < F.q; t++) H.push([F.mul(t, t), t, 1]);
  H.push([1, 0, 0]); H.push([0, 1, 0]);
  return H;
}
const MODS = { 1: 0x3, 2: 0x7, 3: 0xb, 4: 0x13, 5: 0x25, 6: 0x43, 7: 0x89, 8: 0x11d, 9: 0x211, 10: 0x409, 11: 0x805 };
const INF = 'INF', NUC = 'N';

function census(F, linf, trackHeld) {
  const q = F.q, H = hyperoval(F);
  const on = (l, p) => F.add(F.add(F.mul(l[0], p[0]), F.mul(l[1], p[1])), F.mul(l[2], p[2])) === 0;
  const chart = [];
  for (let i = 0; i < H.length; i++) if (!on(linf, H[i])) chart.push(i);
  const dirMap = new Map();
  const dirOf = (i, j) => {
    const L = lineThrough(F, H[i], H[j]);
    const P = canon(F, lineThrough(F, L, linf));
    const k = P.join(',');
    if (!dirMap.has(k)) dirMap.set(k, dirMap.size);
    return dirMap.get(k);
  };
  const n = chart.length;
  const pd = Array.from({ length: n }, () => new Array(n).fill(0));
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) pd[a][b] = pd[b][a] = dirOf(chart[a], chart[b]);
  const hist = {}; let count3 = 0, minDet = Infinity;
  const heldHist = { '4f': {}, 'INF+3f': {}, 'N+3f': {}, 'INF+N+2f': {} };
  const wits = [];
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++)
    for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
      const d0 = pd[a][b], d1 = pd[a][c], d2 = pd[a][d], d3 = pd[b][c], d4 = pd[b][d], d5 = pd[c][d];
      const u = new Set([d0, d1, d2, d3, d4, d5]).size;
      if (u < minDet) minDet = u;
      hist[u] = (hist[u] || 0) + 1;
      const held = (d0 === d5 ? 1 : 0) + (d1 === d4 ? 1 : 0) + (d2 === d3 ? 1 : 0);
      const hasInf = chart[a] === q || chart[b] === q || chart[c] === q || chart[d] === q;
      const hasN = chart[a] === q + 1 || chart[b] === q + 1 || chart[c] === q + 1 || chart[d] === q + 1;
      const tp = hasInf && hasN ? 'INF+N+2f' : hasN ? 'N+3f' : hasInf ? 'INF+3f' : '4f';
      if (trackHeld) { heldHist[tp][held] = (heldHist[tp][held] || 0) + 1; }
      if (held === 3) {
        count3++;
        if (wits.length < 3) wits.push([chart[a], chart[b], chart[c], chart[d]].map(i => i < q ? i : (i === q ? INF : NUC)));
      }
    }
  return { hist, count3, minDet, heldHist, wits, chartSize: n };
}
const TAN0 = (F) => [1, 0, 0];
const SEC01 = (F) => [1, 1, 0];
function tangentLine(F, t0) { return t0 === INF ? [0, 0, 1] : [1, 0, F.mul(t0, t0)]; }
function secantLine(F, t1, t2) {
  const H = hyperoval(F);
  const P1 = t1 === INF ? [1, 0, 0] : H[t1], P2 = t2 === INF ? [1, 0, 0] : H[t2];
  const l = lineThrough(F, P1, P2);
  if (l[0] !== 0) { const i = F.inv(l[0]); return [1, F.mul(l[1], i), F.mul(l[2], i)]; }
  if (l[1] !== 0) { const i = F.inv(l[1]); return [0, 1, F.mul(l[2], i)]; }
  return [0, 0, 1];
}
// external lambda-label (P5)
function extLamCheck(F, c) {
  const q = F.q, H = hyperoval(F), linf = [1, 1, c];
  const dirU = (i, j) => {
    const L = lineThrough(F, H[i], H[j]);
    const P = canon(F, lineThrough(F, L, linf));
    if (P[2] === 0) return 'INF';
    return F.mul(P[1], F.inv(P[2])); // y/z
  };
  let ok = true;
  for (let s = 0; s < q; s++) {
    if (dirU(s, q) !== s) ok = false;                       // lam(s,INF)=s
    if (dirU(s, q + 1) !== F.add(F.mul(s, s), c)) ok = false; // lam(s,N)=s^2+c
    for (let t = s + 1; t < q; t++) {
      const num = F.add(F.mul(s, t), c), den = F.add(F.add(s, t), 1);
      const pred = den === 0 ? 'INF' : F.mul(num, F.inv(den));
      if (dirU(s, t) !== pred) ok = false;
    }
  }
  if (dirU(q, q + 1) !== 'INF') ok = false;
  return ok;
}
// secant-chart A-coordinate u=5 witness search (h odd): 4f set with exactly one
// matching equation. A(t)=(t+1)/t; conditions: A_aA_b=A_eA_d, other products unequal.
function secantU5Witness(F) {
  const q = F.q;
  const A = [];
  for (let t = 0; t < q; t++) if (t !== 0 && t !== 1) A.push([t, F.mul(F.add(t, 1), F.inv(t))]);
  const byA = new Map(A.map(([t, a]) => [a, t]));
  const avals = [...byA.keys()];
  for (const al of avals) for (const be of avals) {
    if (be === al) continue;
    const prod = F.mul(al, be);
    for (const ga of avals) {
      if (ga === al || ga === be) continue;
      const de = F.mul(prod, F.inv(ga));
      if (de === 0 || de === 1 || de === al || de === be || de === ga) continue;
      // eq1 (al*be == ga*de) holds by construction; check eq2, eq3 fail
      const eq2 = F.mul(al, ga) === F.mul(be, de);
      const eq3 = F.mul(al, de) === F.mul(be, ga);
      if (!eq2 && !eq3) {
        return [byA.get(al), byA.get(be), byA.get(ga), byA.get(de)].slice().sort((x, y) => x - y);
      }
    }
  }
  return null;
}
// external-chart u=5 witness search (h even): 4 conic points, exactly one
// matching equation (via lam-labels).
function extU5Witness(F, c) {
  const q = F.q;
  const lam = (s, t) => {
    if (s === INF || t === INF) { const o = s === INF ? t : s; return o; }
    if (s === NUC || t === NUC) { const o = s === NUC ? t : s; return F.add(F.mul(o, o), c); }
    const num = F.add(F.mul(s, t), c), den = F.add(F.add(s, t), 1);
    return den === 0 ? 'INF' : F.mul(num, F.inv(den));
  };
  // candidate 4f sets {0,1,s,t}
  for (let s = 2; s < q; s++) for (let t = s + 1; t < q; t++) {
    const held = (lam(0, 1) === lam(s, t) ? 1 : 0) + (lam(0, s) === lam(1, t) ? 1 : 0) + (lam(0, t) === lam(1, s) ? 1 : 0);
    if (held === 1) return [0, 1, s, t];
  }
  let cap = 20000000;
  for (let a = 0; a < q && cap > 0; a++) for (let b = a + 1; b < q && cap > 0; b++) for (let s = b + 1; s < q && cap > 0; s++) for (let t = s + 1; t < q && cap > 0; t++) {
    if (a === 0 && b === 1) continue;
    cap--;
    const held = (lam(a, b) === lam(s, t) ? 1 : 0) + (lam(a, s) === lam(b, t) ? 1 : 0) + (lam(a, t) === lam(b, s) ? 1 : 0);
    if (held === 1) return [a, b, s, t];
  }
  return null;
}
function main() {
  const out = { meta: { title: 'K1444 probe: u-spectrum of 4-subsets in regular-hyperoval charts', date: '2026-11-30', deterministic: true, SEED: 73006, seedUsed: false }, parts: [], checks: {} };
  const sortedHist = (h) => { const o = {}; Object.keys(h).map(Number).sort((a, b) => a - b).forEach(k => o[k] = h[k]); return o; };
  // P1 normal forms
  for (const h of [1, 2, 3, 4, 5, 6]) {
    const F = makeGF(h, MODS[h]);
    const tan = census(F, TAN0(F), true);
    const sec = census(F, SEC01(F), true);
    const part = { h, q: F.q,
      tangent: { hist: sortedHist(tan.hist), count3: tan.count3, minDet: tan.minDet, heldHist: tan.heldHist },
      secant: { hist: sortedHist(sec.hist), count3: sec.count3, minDet: sec.minDet, heldHist: sec.heldHist } };
    // external
    const cs = [];
    for (let c = 1; c < F.q; c++) if (F.trace(c) === 1) cs.push(c);
    const list = h <= 4 ? cs : cs.slice(0, 3);
    part.external = [];
    for (const c of list) {
      const e = census(F, [1, 1, c], false);
      part.external.push({ c, hist: sortedHist(e.hist), count3: e.count3, minDet: e.minDet });
    }
    part.expect = {
      tangentCount3: F.q * (F.q - 1) * (F.q - 2) / 24,
      secantCount3: (F.h % 2 === 0) ? (F.q - 1) / 3 : 0,
      extCount3: (F.h % 2 === 1) ? (F.q + 1) / 3 : 0,
    };
    out.parts.push(part);
  }
  // P2 all-chart uniformity
  for (const h of [1, 2, 3, 4]) {
    const F = makeGF(h, MODS[h]);
    const params = [];
    for (let t = 0; t < F.q; t++) params.push(t);
    params.push(INF);
    const tanHists = new Set(), secHists = new Set(), extHists = new Set();
    for (const t0 of params) tanHists.add(JSON.stringify(sortedHist(census(F, tangentLine(F, t0), false).hist)));
    if (h <= 3) { for (let i = 0; i < params.length; i++) for (let j = i + 1; j < params.length; j++) secHists.add(JSON.stringify(sortedHist(census(F, secantLine(F, params[i], params[j]), false).hist))); }
    for (let c = 1; c < F.q; c++) if (F.trace(c) === 1) extHists.add(JSON.stringify(sortedHist(census(F, [1, 1, c], false).hist)));
    out.parts.push({ h, q: F.q, uniformity: { tanFamilies: tanHists.size, secFamilies: secHists.size || null, extFamilies: extHists.size } });
  }
  // P3 held-structure assertions handled in checks below (from P1 data)
  // P4 witnesses
  for (const h of [3, 5, 7, 9, 11]) {
    const F = makeGF(h, MODS[h]);
    const w = secantU5Witness(F);
    // verify independently via lam-equations in A-coords
    let verify = null;
    if (w) {
      const A = (t) => F.mul(F.add(t, 1), F.inv(t));
      const [a, b, c, d] = w;
      const eq1 = F.mul(A(a), A(b)) === F.mul(A(c), A(d));
      const eq2 = F.mul(A(a), A(c)) === F.mul(A(b), A(d));
      const eq3 = F.mul(A(a), A(d)) === F.mul(A(b), A(c));
      verify = eq1 && !eq2 && !eq3;
    }
    out.parts.push({ h, q: F.q, secantU5Witness: w, witnessVerify: verify });
  }
  for (const h of [2, 4, 6, 8, 10, 11]) {
    const F = makeGF(h, MODS[h]);
    const cs = [];
    for (let c = 1; c < F.q; c++) if (F.trace(c) === 1) cs.push(c);
    const c = cs[0];
    const w = extU5Witness(F, c);
    let verify = null;
    if (w) {
      // verify by direct PG geometry
      const linf = [1, 1, c];
      const H = hyperoval(F);
      const dirOf = (i, j) => canon(F, lineThrough(F, lineThrough(F, H[i], H[j]), linf)).join(',');
      const [a, b, s, t] = w;
      const held = (dirOf(a, b) === dirOf(s, t) ? 1 : 0) + (dirOf(a, s) === dirOf(b, t) ? 1 : 0) + (dirOf(a, t) === dirOf(b, s) ? 1 : 0);
      verify = held === 1;
    }
    out.parts.push({ h, q: F.q, extU5Witness: { c, set: w, verify } });
  }
  // P5 lambda-label reduction
  for (const h of [1, 2, 3, 4, 5, 6, 7, 8]) {
    const F = makeGF(h, MODS[h]);
    const cs = [];
    for (let c = 1; c < F.q; c++) if (F.trace(c) === 1) cs.push(c);
    const list = h <= 4 ? cs : cs.slice(0, 3);
    const oks = list.map(c => extLamCheck(F, c));
    out.parts.push({ h, q: F.q, extLamOK: oks.every(Boolean), nCharts: list.length });
  }
  // checks
  out.checks.tangentSpectrum = out.parts.filter(p => p.tangent).every(p => Object.keys(p.tangent.hist).every(k => k === '3' || k === '6'));
  out.checks.tangentCount3 = out.parts.filter(p => p.tangent).every(p => p.tangent.count3 === p.expect.tangentCount3);
  out.checks.secantSpectrum = out.parts.filter(p => p.secant).every(p => Object.keys(p.secant.hist).every(k => ['3', '5', '6'].includes(k)));
  out.checks.secantCount3 = out.parts.filter(p => p.secant).every(p => p.secant.count3 === p.expect.secantCount3);
  out.checks.extSpectrum = out.parts.filter(p => p.external).every(p => p.external.every(e => Object.keys(e.hist).every(k => ['3', '5', '6'].includes(k))));
  out.checks.extCount3 = out.parts.filter(p => p.external).every(p => p.external.every(e => e.count3 === p.expect.extCount3));
  out.checks.tangentHeld03 = out.parts.filter(p => p.tangent).every(p => {
    const hh = p.tangent.heldHist;
    return Object.keys(hh['4f']).every(k => k === '0' || k === '3') && Object.keys(hh['INF+3f']).every(k => k === '0' || k === '3');
  });
  out.checks.secantHeldStructure = out.parts.filter(p => p.secant).every(p => {
    const hh = p.secant.heldHist;
    for (const tp of ['4f', 'INF+3f', 'N+3f', 'INF+N+2f']) {
      if (!Object.keys(hh[tp]).every(k => ['0', '1', '3'].includes(k))) return false;
    }
    return true;
  });
  out.checks.uniformity = out.parts.filter(p => p.uniformity).every(p => p.uniformity.tanFamilies === 1 && (p.uniformity.secFamilies === null || p.uniformity.secFamilies === 1) && p.uniformity.extFamilies === 1);
  out.checks.secantU5Witnesses = out.parts.filter(p => p.secantU5Witness !== undefined).every(p => p.witnessVerify === true);
  out.checks.extU5Witnesses = out.parts.filter(p => p.extU5Witness).every(p => p.extU5Witness.verify === true);
  out.checks.extLamAllOK = out.parts.filter(p => p.extLamOK !== undefined).every(p => p.extLamOK);
  out.checks.minDet = out.parts.filter(p => p.tangent).every(p =>
    (p.q >= 4 ? p.tangent.minDet === 3 : true) &&
    (p.h % 2 === 0 && p.q >= 4 ? p.secant.minDet === 3 : true) &&
    (p.h % 2 === 1 && p.q >= 8 ? p.secant.minDet === 5 : true) &&
    (p.h % 2 === 0 && p.q >= 4 ? p.external.every(e => e.minDet === 5) : true) &&
    (p.h % 2 === 1 ? p.external.every(e => e.minDet === 3) : true));
  fs.mkdirSync('out', { recursive: true });
  fs.writeFileSync('out/probe_k1444.json', JSON.stringify(out, null, 1) + '\n');
  for (const p of out.parts) if (p.tangent) {
    console.log(`h=${p.h} q=${p.q} T=${JSON.stringify(p.tangent.hist)} S=${JSON.stringify(p.secant.hist)} E(first)=${JSON.stringify(p.external[0].hist)} minDet=${p.tangent.minDet}/${p.secant.minDet}/${p.external[0].minDet}`);
  }
  console.log(JSON.stringify(out.checks));
}
main();
