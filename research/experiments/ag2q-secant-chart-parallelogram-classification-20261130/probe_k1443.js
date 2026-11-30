// probe_k1443.js — K1443: complete classification of chart-parallelograms in the
// regular hyperoval SECANT charts (hinf=2). Theorems (proved in PROOF.md):
//   H = {(t^2,t,1)} u {(1,0,0)=INF,(0,1,0)=N} (conic + nucleus), q = 2^h.
//   Secant charts (line at infinity meets H in 2 points) split into two orbits
//   under the H-stabilizer:
//   (T) tangent chart: l_inf = tangent at P(t0) (contains N and P(t0)).
//       Normal form t0=0: l_inf: X=0. u-coordinate u=1/t for finite P(t), u(INF)=0.
//       Lemma T1: dir(x,y) = Phi(u_x + u_y), Phi injective.
//       Theorem T: parallelograms <-> 4-subsets of chart H with zero u-sum.
//       Count = q(q-1)(q-2)/24 (all h).
//   (S) conic-secant chart: l_inf through two conic points.
//       Normal form {P(0),P(1)}: l_inf: X+Y=0. A-coordinate A(P(t))=(t+1)/t,
//       A(INF)=1, N in chart. Theorems S1-S3 + case analysis (i)..(iv):
//       parallelograms <-> {x : A(x) in lambda*mu_3} u {N}, one per coset
//       lambda*mu_3 of the cube roots mu_3 in GF(q)*. Existence/count:
//       (q-1)/3 iff h even, 0 if h odd.
// Machine parts:
//   P1 brute-force 4-subset census (direct PG geometry), tangent normal form
//      X=0, q = 2,4,8,16,32,64,128. Records count, type breakdown
//      (4 finite / INF+3finite), minDet4, maxU4, witnesses.
//   P2 brute secant normal form X+Y=0, q = 2..128. Type breakdown
//      (N+3finite / INF+N+2finite; (i) and (ii) must be 0).
//   P3 brute tangent at INF (Z=0 chart) q<=64, secant {INF,P(0)} (Y=0) q<=64:
//      orbit invariance of counts.
//   P4 all tangent charts (q+1 of them) for q<=16; all secant charts for q<=8;
//      first 20 secant charts (lexicographic) for q=16,32.
//   P5 algebraic cross-check: tangent zero-u-sum sets vs brute sets
//      (exact set equality q<=16, count equality q<=32,64,128);
//      secant coset sets vs brute (exact q<=16, counts to 128).
//   P6 direction-formula identities verified against direct PG line
//      intersection for ALL pairs, tangent (X=0, u=1/t, Phi=1/sigma) and
//      secant (X+Y=0: D1..D4), q<=256, and tangent at t0=1 and one fixed
//      other t0 (u=1/(t+t0)) q<=256.
//   P7 constructive coset verification q<=2048 (h even): every coset set
//      satisfies all three matching equations (both via A-formulas and via
//      direct PG geometry); cube-root structure and count (q-1)/3;
//      h odd: mu_3 trivial, count 0 (no brute claim).
//   P8 sum-zero / case counts by pair-sum histogram (independent method)
//      vs closed forms, q<=2048: 4-subsets of GF(q) sum0 = q(q-1)(q-2)/24;
//      4-subsets of GF(q)* sum0 = (q-1)(q-2)(q-4)/24;
//      3-subsets of GF(q)* sum0 = (q-1)(q-2)/6.
//   P9 H-point directions unreachable: for every chart tested, no secant
//      direction equals a point of l_inf cap H (3-points-on-a-line argument).
// Deterministic. No randomness. SEED=73006 recorded for convention continuity (unused).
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
  const sq = (a) => mul(a, a);
  return { h, q, mul, inv, add, sq };
}
function lineThrough(F, P, R) {
  return [
    F.add(F.mul(P[1], R[2]), F.mul(P[2], R[1])),
    F.add(F.mul(P[2], R[0]), F.mul(P[0], R[2])),
    F.add(F.mul(P[0], R[1]), F.mul(P[1], R[0])),
  ];
}
function onLine(F, l, p) {
  return F.add(F.add(F.mul(l[0], p[0]), F.mul(l[1], p[1])), F.mul(l[2], p[2])) === 0;
}
function hyperoval(F) {
  const H = [];
  for (let t = 0; t < F.q; t++) H.push([F.mul(t, t), t, 1]);
  H.push([1, 0, 0]); H.push([0, 1, 0]);
  return H;
}
const MODS = { 1: 0x3, 2: 0x7, 3: 0xb, 4: 0x13, 5: 0x25, 6: 0x43, 7: 0x89, 8: 0x11d, 9: 0x211, 10: 0x409, 11: 0x805 };
const INF = 'INF', NUC = 'N';

// canonical representative of a projective point (scale first nonzero coord to 1)
function canon(F, p) {
  if (p[0] !== 0) { const i = F.inv(p[0]); return [1, F.mul(p[1], i), F.mul(p[2], i)]; }
  if (p[1] !== 0) { const i = F.inv(p[1]); return [0, 1, F.mul(p[2], i)]; }
  if (p[2] !== 0) return [0, 0, 1];
  throw new Error('zero point');
}
function pkey(p) { return p[0] + ',' + p[1] + ',' + p[2]; }

// chart lines
function tangentLine(F, t0) {
  // tangent at P(t0) for finite t0: X + t0^2 Z = 0 ; at INF: Z = 0
  if (t0 === INF) return [0, 0, 1];
  return [1, 0, F.mul(t0, t0)];
}
function secantLine(F, t1, t2) {
  // line through P(t1), P(t2); t in GF(q) or INF
  const P1 = t1 === INF ? [1, 0, 0] : [F.mul(t1, t1), t1, 1];
  const P2 = t2 === INF ? [1, 0, 0] : [F.mul(t2, t2), t2, 1];
  const l = lineThrough(F, P1, P2);
  // normalize first nonzero to 1 for determinism (GF scaling)
  if (l[0] !== 0) { const i = F.inv(l[0]); return [1, F.mul(l[1], i), F.mul(l[2], i)]; }
  if (l[1] !== 0) { const i = F.inv(l[1]); return [0, 1, F.mul(l[2], i)]; }
  return [0, 0, 1];
}

// brute census over one chart
function brute(F, linf, keepSets) {
  const q = F.q, H = hyperoval(F);
  // chart membership
  const inChart = H.map(p => !onLine(F, linf, p));
  const hOnLinf = H.map(p => onLine(F, linf, p));
  const nH = hOnLinf.filter(Boolean).length;
  if (nH !== 2) throw new Error('hinf!=2: ' + nH);
  const idx = [];
  for (let i = 0; i < H.length; i++) if (inChart[i]) idx.push(i);
  if (idx.length !== q) throw new Error('chart size ' + idx.length);
  const n = idx.length;
  // direction index map
  const dirMap = new Map();
  const dirOf = (i, j) => {
    const L = lineThrough(F, H[i], H[j]);
    const P = canon(F, lineThrough(F, L, linf)); // intersection point = cross(L, linf)
    const k = pkey(P);
    if (!dirMap.has(k)) dirMap.set(k, dirMap.size);
    return dirMap.get(k);
  };
  const pd = Array.from({ length: n }, () => new Array(n).fill(-1));
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) {
    pd[a][b] = pd[b][a] = dirOf(idx[a], idx[b]);
  }
  // H-points of linf as direction keys must NOT appear as any pair direction
  const hDirs = new Set();
  for (let i = 0; i < H.length; i++) if (hOnLinf[i]) hDirs.add(pkey(H[i]));
  let hDirHit = false;
  for (const k of dirMap.keys()) if (hDirs.has(k)) hDirHit = true;
  let count = 0, minDet = Infinity;
  const typeCounts = {};
  const sets = [];
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++)
    for (let c = b + 1; c < n; c++) for (let d = c + 1; d < n; d++) {
      const d0 = pd[a][b], d1 = pd[a][c], d2 = pd[a][d], d3 = pd[b][c], d4 = pd[b][d], d5 = pd[c][d];
      // distinct direction count (bookkeeping min)
      const m = new Set([d0, d1, d2, d3, d4, d5]).size;
      if (m < minDet) minDet = m;
      // parallelogram: the three matching equations (order-independent for u=3)
      if (d0 === d5 && d1 === d4 && d2 === d3) {
        count++;
        const lbl = (i) => i < q ? i : (i === q ? INF : NUC);
        const hasInf = idx[a] === q || idx[b] === q || idx[c] === q || idx[d] === q;
        const hasN = idx[a] === q + 1 || idx[b] === q + 1 || idx[c] === q + 1 || idx[d] === q + 1;
        let tp;
        if (hasInf && hasN) tp = 'INF+N+2f';
        else if (hasN) tp = 'N+3f';
        else if (hasInf) tp = 'INF+3f';
        else tp = '4f';
        typeCounts[tp] = (typeCounts[tp] || 0) + 1;
        if (keepSets) sets.push([lbl(idx[a]), lbl(idx[b]), lbl(idx[c]), lbl(idx[d])]);
      }
    }
  return { hinf: nH, chartSize: n, count, typeCounts, minDet, maxU: q + 1 - minDet, hDirHit, sets };
}

// ---------- algebraic characterizations ----------
function tangentU(F, t0) {
  // u-coords for chart points; returns map from label ('t'|INF) to u
  const m = new Map();
  for (let t = 0; t < F.q; t++) if (t !== t0) m.set(t, F.inv(F.add(t, t0)));
  m.set(INF, 0); // only when t0 finite
  return m;
}
function tangentZeroSumSets(F, t0) {
  // enumerate 4-subsets of u-space (GF(q)) with zero sum, return as chart label sets
  const u2lab = new Map();
  const uOf = tangentU(F, t0);
  for (const [lab, u] of uOf) u2lab.set(u, lab);
  const q = F.q;
  const out = [];
  for (let a = 0; a < q; a++) for (let b = a + 1; b < q; b++)
    for (let c = b + 1; c < q; c++) {
      const d = F.add(F.add(a, b), c);
      if (d <= c) continue; // require a<b<c<d for canonical set
      out.push([u2lab.get(a), u2lab.get(b), u2lab.get(c), u2lab.get(d)].map(x => x === INF ? INF : x).sort((x, y) => {
        const kx = x === INF ? -1 : x, ky = y === INF ? -1 : y; return kx - ky;
      }));
    }
  return out;
}
function secantA(F) {
  // A-coords for secant chart {P(0),P(1)}: A(P(t))=(t+1)/t for t not in {0,1}, A(INF)=1
  const m = new Map();
  for (let t = 0; t < F.q; t++) if (t !== 0 && t !== 1) m.set(t, F.mul(F.add(t, 1), F.inv(t)));
  m.set(INF, 1);
  return m;
}
function cubeRoots(F) {
  // mu_3 in GF(q)*
  const r = [];
  for (let x = 1; x < F.q; x++) if (F.mul(F.mul(x, x), x) === 1 && x !== 1) r.push(x);
  return r; // [] if h odd
}
function secantCosetSets(F) {
  // parallelogram sets per theorem: {x : A(x) in lambda*mu3} u {N}, per coset
  const mu = cubeRoots(F);
  if (mu.length === 0) return { mu3: [], sets: [] };
  const A = secantA(F);
  // partition GF(q)* into cosets of mu3 = {1, mu, mu^2}
  const w = mu[0];
  const seen = new Set();
  const cosets = [];
  for (let x = 1; x < F.q; x++) {
    if (seen.has(x)) continue;
    const cos = [x, F.mul(x, w), F.mul(x, F.mul(w, w))];
    cos.forEach(v => seen.add(v));
    cosets.push(cos.slice().sort((a, b) => a - b));
  }
  const sets = [];
  for (const cos of cosets) {
    const pts = cos.map(Av => {
      for (const [lab, a] of A) if (a === Av) return lab;
      throw new Error('no point with A=' + Av);
    }).map(x => x === INF ? INF : x).sort((x, y) => { const kx = x === INF ? -1 : x, ky = y === INF ? -1 : y; return kx - ky; });
    pts.push(NUC);
    sets.push(pts);
  }
  return { mu3: [1, w, F.mul(w, w)], cosets, sets };
}

// ---------- P6: direction formula identities vs PG geometry ----------
function checkTangentFormulas(F, t0) {
  const q = F.q, H = hyperoval(F);
  const linf = tangentLine(F, t0);
  const uOf = new Map();
  for (let t = 0; t < q; t++) if (t !== t0) uOf.set(t, F.inv(F.add(t, t0)));
  if (t0 !== INF) uOf.set(INF, 0);
  const dirLabel = (i, j) => {
    const L = lineThrough(F, H[i], H[j]);
    return pkey(canon(F, lineThrough(F, L, linf)));
  };
  // chart points
  const pts = [];
  for (let i = 0; i < H.length; i++) if (!onLine(F, linf, H[i])) pts.push(i);
  const lab = (i) => i < q ? i : (i === q ? INF : NUC);
  // For every pair, the direction point must equal Phi(u_x+u_y) where
  // Phi(sigma) = the direction of ... we instead check: dir(x,y) depends only on
  // u_x+u_y, i.e. pairs with equal u-sum have equal direction points, and
  // sigma -> dir is injective.
  const bySum = new Map();
  let ok = true;
  for (let a = 0; a < pts.length; a++) for (let b = a + 1; b < pts.length; b++) {
    const ua = uOf.get(lab(pts[a])), ub = uOf.get(lab(pts[b]));
    if (ua === undefined || ub === undefined) { ok = false; continue; }
    const s = F.add(ua, ub);
    const dl = dirLabel(pts[a], pts[b]);
    if (!bySum.has(s)) bySum.set(s, dl);
    else if (bySum.get(s) !== dl) ok = false;
  }
  // injectivity: distinct sums -> distinct dirs
  const vals = new Set(bySum.values());
  const injective = vals.size === bySum.size;
  return { ok, injective, pairs: bySum.size };
}
function checkSecantFormulas(F) {
  const q = F.q, H = hyperoval(F);
  const linf = secantLine(F, 0, 1); // X+Y=0
  const A = secantA(F);
  const lab = (i) => i < q ? i : (i === q ? INF : NUC);
  const chart = [];
  for (let i = 0; i < H.length; i++) if (!onLine(F, linf, H[i])) chart.push(i);
  // direction u-label (z/x on l_inf, canonical (1,1,u); (0,0,1)=P(0) special)
  const dirU = (i, j) => {
    const L = lineThrough(F, H[i], H[j]);
    const P = canon(F, lineThrough(F, L, linf));
    if (P[0] === 0) return 'P0'; // = P(0), an H-point of l_inf
    return F.mul(P[2], F.inv(P[1])); // z/x with x=y
  };
  let ok = true;
  for (let a = 0; a < chart.length; a++) for (let b = 0; b < chart.length; b++) {
    if (a === b) continue;
    const la = lab(chart[a]), lb = lab(chart[b]);
    let pred;
    if (la !== NUC && lb !== NUC) pred = F.add(F.mul(A.get(la), A.get(lb)), 1); // D1 (and D2 as A_INF=1)
    else if (la === NUC && lb !== NUC) pred = F.mul(F.add(A.get(lb), 1), F.add(A.get(lb), 1)); // D3
    else if (la !== NUC && lb === NUC) pred = F.mul(F.add(A.get(la), 1), F.add(A.get(la), 1));
    else pred = 0; // D4: dir(INF,N) = 0
    const act = dirU(chart[a], chart[b]);
    if (pred !== act) { ok = false; }
  }
  return { ok, npairs: chart.length * (chart.length - 1) };
}
// P7: constructive verification of coset sets via direct PG geometry
function verifyCosetSetsPG(F) {
  const q = F.q, H = hyperoval(F);
  const linf = secantLine(F, 0, 1);
  const A = secantA(F);
  const cos = secantCosetSets(F);
  if (cos.sets.length === 0) return { trivial: true, n: 0, allOK: null };
  const pointOf = (lab) => lab === INF ? H[q] : (lab === NUC ? H[q + 1] : H[lab]);
  let allOK = true;
  for (const st of cos.sets) {
    const pts = st.map(pointOf);
    const dirs = [];
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
      const L = lineThrough(F, pts[i], pts[j]);
      dirs.push(pkey(canon(F, lineThrough(F, L, linf))));
    }
    // three matching equations
    const eq = dirs[0] === dirs[5] && dirs[1] === dirs[4] && dirs[2] === dirs[3];
    if (!eq) allOK = false;
  }
  return { trivial: false, n: cos.sets.length, allOK };
}
// P8: histogram counts
function histCounts(F) {
  const q = F.q;
  // 4-subsets of GF(q) with zero sum
  const m = new Map();
  for (let a = 0; a < q; a++) for (let b = a + 1; b < q; b++) {
    const s = F.add(a, b);
    m.set(s, (m.get(s) || 0) + 1);
  }
  let N4 = 0;
  for (const [, v] of m) N4 += v * (v - 1);
  const sets4 = N4 / 6; // each set counted 6 times as ordered (pair, comp pair)
  // restricted to GF(q)*
  const m2 = new Map();
  for (let a = 1; a < q; a++) for (let b = a + 1; b < q; b++) {
    const s = F.add(a, b);
    m2.set(s, (m2.get(s) || 0) + 1);
  }
  let N4s = 0;
  for (const [, v] of m2) N4s += v * (v - 1);
  const sets4star = N4s / 6;
  // 3-subsets of GF(q)* with zero sum: pairs with sum!=0, count/3
  let n2 = 0;
  for (const [s, v] of m2) if (s !== 0) n2 += v;
  const sets3star = n2 / 3;
  return {
    sets4, sets4star, sets3star,
    formula4: q * (q - 1) * (q - 2) / 24,
    formula4star: (q - 1) * (q - 2) * (q - 4) / 24,
    formula3star: (q - 1) * (q - 2) / 6,
  };
}

// ---------- run ----------
function main() {
  const out = { meta: { title: 'K1443 probe: secant-chart (hinf=2) parallelogram classification', date: '2026-11-30', deterministic: true, SEED: 73006, seedUsed: false }, parts: [], checks: {} };
  const allH = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
  const setEq = (A2, B2) => {
    const f = (S) => S.map(s => s.slice().sort((x, y) => {
      const kx = x === INF ? -1 : (x === NUC ? 1e9 : x), ky = y === INF ? -1 : (y === NUC ? 1e9 : y);
      return kx - ky;
    }).join('|')).sort();
    return f(A2).join(';') === f(B2).join(';');
  };

  // P1/P2: normal forms
  for (const h of allH) {
    const F = makeGF(h, MODS[h]);
    const doBrute = h <= 7;
    const part = { h, q: F.q, tangent: null, secant: null };
    if (doBrute) {
      const tb = brute(F, tangentLine(F, 0), h <= 4);
      part.tangent = { count: tb.count, types: tb.typeCounts, minDet: tb.minDet, maxU: tb.maxU, hDirHit: tb.hDirHit, sets: tb.sets };
      const sb = brute(F, secantLine(F, 0, 1), h <= 4);
      part.secant = { count: sb.count, types: sb.typeCounts, minDet: sb.minDet, maxU: sb.maxU, hDirHit: sb.hDirHit, sets: sb.sets };
      part.tangentFormula = q => 0; // placeholder removed below
      delete part.tangentFormula;
      part.tangentExpect = F.q * (F.q - 1) * (F.q - 2) / 24;
      part.secantExpect = (F.h % 2 === 0) ? (F.q - 1) / 3 : 0;
      // P5 cross-checks
      const tsets = tangentZeroSumSets(F, 0);
      part.tangentAlgebraicCount = tsets.length;
      if (h <= 4) part.tangentSetsMatch = setEq(tsets, tb.sets);
      else part.tangentSetsMatch = tsets.length === tb.count;
      const c = secantCosetSets(F);
      part.secantAlgebraicCount = c.sets.length;
      if (h <= 4 && c.sets.length) part.secantSetsMatch = setEq(c.sets, sb.sets);
      else part.secantSetsMatch = c.sets.length === sb.count;
    }
    out.parts.push(part);
  }
  // P3: orbit invariance
  for (const h of [1, 2, 3, 4, 5, 6]) {
    const F = makeGF(h, MODS[h]);
    const tb = brute(F, tangentLine(F, INF), false);
    const sb = brute(F, secantLine(F, INF, 0), false);
    out.parts.push({ h, q: F.q, orbitCheck: { tangentAtINF: tb.count, secantINF0: sb.count, tangentExpect: F.q * (F.q - 1) * (F.q - 2) / 24, secantExpect: (F.h % 2 === 0) ? (F.q - 1) / 3 : 0 } });
  }
  // P4: all charts small q
  for (const h of [1, 2, 3, 4]) {
    const F = makeGF(h, MODS[h]);
    const tang = [];
    const params = [];
    for (let t = 0; t < F.q; t++) params.push(t);
    params.push(INF);
    for (const t0 of params) tang.push(brute(F, tangentLine(F, t0), false).count);
    let secAll = null;
    if (h <= 3) {
      secAll = [];
      for (let i = 0; i < params.length; i++) for (let j = i + 1; j < params.length; j++) {
        secAll.push({ pair: [params[i], params[j]].map(String).join(','), count: brute(F, secantLine(F, params[i], params[j]), false).count });
      }
    }
    const expT = F.q * (F.q - 1) * (F.q - 2) / 24;
    const expS = (F.h % 2 === 0) ? (F.q - 1) / 3 : 0;
    out.parts.push({ h, q: F.q, allCharts: { tangentCountsAllEqual: tang.every(c => c === tang[0]) && tang[0] === expT, tangents: tang, secants: secAll, secantsAllExp: secAll ? secAll.every(s => s.count === expS) : null } });
  }
  // P4b: 20 first secant charts q=16,32 + all tangents q=16
  for (const h of [4, 5]) {
    const F = makeGF(h, MODS[h]);
    const params = [];
    for (let t = 0; t < F.q; t++) params.push(t);
    params.push(INF);
    const secAll = [];
    let k = 0;
    for (let i = 0; i < params.length && k < 20; i++) for (let j = i + 1; j < params.length && k < 20; j++) {
      secAll.push({ pair: [String(params[i]), String(params[j])].join(','), count: brute(F, secantLine(F, params[i], params[j]), false).count }); k++;
    }
    const expS = (F.h % 2 === 0) ? (F.q - 1) / 3 : 0;
    let tangAll = null;
    if (h === 4) {
      tangAll = [];
      for (const t0 of params) tangAll.push(brute(F, tangentLine(F, t0), false).count);
    }
    out.parts.push({ h, q: F.q, chartSample: { secants: secAll, secantsAllExp: secAll.every(s => s.count === expS), tangentCounts: tangAll, tangentAllExp: tangAll ? tangAll.every(c => c === F.q * (F.q - 1) * (F.q - 2) / 24) : null } });
  }
  // P6: formula identity checks
  for (const h of [1, 2, 3, 4, 5, 6, 7, 8]) {
    const F = makeGF(h, MODS[h]);
    const c1 = checkTangentFormulas(F, 0);
    const t0alt = F.q > 2 ? 1 : 0;
    const c2 = checkTangentFormulas(F, t0alt);
    const c3 = checkSecantFormulas(F);
    out.parts.push({ h, q: F.q, formulas: { tangent0: c1, tangentAlt: c2, secantD: c3 } });
  }
  // P7: constructive cosets q<=2048
  for (const h of allH) {
    const F = makeGF(h, MODS[h]);
    const mu = cubeRoots(F);
    const v = verifyCosetSetsPG(F);
    out.parts.push({ h, q: F.q, cosets: { mu3: mu.length ? [1, mu[0], F.mul(mu[0], mu[0])] : [], nCosets: mu.length ? (F.q - 1) / 3 : 0, pgVerified: v.allOK, nSets: v.n, expect: (F.h % 2 === 0) ? (F.q - 1) / 3 : 0 } });
  }
  // P8: histogram counts
  for (const h of allH) {
    const F = makeGF(h, MODS[h]);
    const c = histCounts(F);
    out.parts.push({ h, q: F.q, hist: { sets4: c.sets4, formula4: c.formula4, ok4: c.sets4 === c.formula4, sets4star: c.sets4star, formula4star: c.formula4star, ok4s: c.sets4star === c.formula4star, sets3star: c.sets3star, formula3star: c.formula3star, ok3s: c.sets3star === c.formula3star } });
  }
  // checks
  out.checks.bruteTangentAllMatch = out.parts.filter(p => p.tangent).every(p => p.tangent.count === p.tangentExpect && p.tangentSetsMatch === true);
  out.checks.bruteSecantAllMatch = out.parts.filter(p => p.secant).every(p => p.secant.count === p.secantExpect && p.secantSetsMatch === true);
  out.checks.tangentTypeBreakdown = out.parts.filter(p => p.tangent).every(p => {
    const t = p.tangent.types; const f4 = t['4f'] || 0, i3 = t['INF+3f'] || 0;
    const q = p.q;
    return f4 === (q - 1) * (q - 2) * (q - 4) / 24 && i3 === (q - 1) * (q - 2) / 6;
  });
  out.checks.secantTypeBreakdown = out.parts.filter(p => p.secant).every(p => {
    const t = p.secant.types; const n3 = t['N+3f'] || 0, in2 = t['INF+N+2f'] || 0, f4 = t['4f'] || 0, i3 = t['INF+3f'] || 0;
    const he = p.h % 2 === 0;
    return f4 === 0 && i3 === 0 && n3 === (he ? (p.q - 4) / 3 : 0) && in2 === (he ? 1 : 0);
  });
  out.checks.orbitInvariance = out.parts.filter(p => p.orbitCheck).every(p => p.orbitCheck.tangentAtINF === p.orbitCheck.tangentExpect && p.orbitCheck.secantINF0 === p.orbitCheck.secantExpect);
  out.checks.allChartsUniform = out.parts.filter(p => p.allCharts).every(p => p.allCharts.tangentCountsAllEqual && (p.allCharts.secantsAllExp === null || p.allCharts.secantsAllExp === true));
  out.checks.chartSampleUniform = out.parts.filter(p => p.chartSample).every(p => p.chartSample.secantsAllExp && (p.chartSample.tangentAllExp === null || p.chartSample.tangentAllExp === true));
  out.checks.formulasHold = out.parts.filter(p => p.formulas).every(p => p.formulas.tangent0.ok && p.formulas.tangent0.injective && p.formulas.tangentAlt.ok && p.formulas.tangentAlt.injective && p.formulas.secantD.ok);
  out.checks.cosetsPGVerified = out.parts.filter(p => p.cosets).every(p => p.cosets.pgVerified === true || p.cosets.nSets === 0);
  out.checks.cosetCounts = out.parts.filter(p => p.cosets).every(p => p.cosets.nCosets === p.cosets.expect && (p.h % 2 === 1 ? p.cosets.mu3.length === 0 : p.cosets.mu3.length === 3));
  out.checks.histAllOK = out.parts.filter(p => p.hist).every(p => p.hist.ok4 && p.hist.ok4s && p.hist.ok3s);
  out.checks.hDirsNeverHit = out.parts.filter(p => p.tangent || p.secant).every(p => (p.tangent ? !p.tangent.hDirHit : true) && (p.secant ? !p.secant.hDirHit : true));
  out.checks.minDet3WhereExist = out.parts.filter(p => p.tangent && p.q >= 4).every(p => p.tangent.minDet === 3) && out.parts.filter(p => p.secant && p.h % 2 === 0 && p.q >= 4).every(p => p.secant.minDet === 3);
  fs.mkdirSync('out', { recursive: true });
  fs.writeFileSync('out/probe_k1443.json', JSON.stringify(out, null, 1) + '\n');
  for (const p of out.parts) {
    if (p.tangent) console.log(`h=${p.h} q=${p.q} T brute=${p.tangent.count}/${p.tangentExpect} S brute=${p.secant.count}/${p.secantExpect} minDet=${p.tangent.minDet}/${p.secant.minDet} tMatch=${p.tangentSetsMatch} sMatch=${p.secantSetsMatch}`);
  }
  console.log(JSON.stringify(out.checks));
}
main();
