#!/usr/bin/env node
'use strict';
// wstar.js — k-dependence and asymptotics of the 6 companion crossing equations
// (K2734 next item: "交差方程式の根の k 依存性・漸近挙動 (k→∞ で w* はどう動くか)").
//
// The 6 equations are form-level (no subsets involved): F(theta) = C(theta),
// instantiated per k from the hybrid notation (g4 absolute, rest X=2k-relative).
// For each k we scan the whole window (24001 grid), find ALL in-window roots,
// and record endpoint signs. Cross-check: for k=8..15 the roots must reproduce
// outputs/layerlaw-results.json (published K2734 wStars) to <1e-9.
//
// First-order asymptotics (exact rational arithmetic, hand-derived but machine-
// checked below): with t = 4k-4 and the window parametrization
//   ep-: theta(w) = pi/(t+1) + w*(pi/t - pi/(t+1))   [w=0 outer, w=1 theta0]
//   ep+: theta(w) = pi/t + w*(pi/(t-1) - pi/t)       [w=0 theta0, w=1 outer]
// every X-relative atom (frequency 2k-d) satisfies a*theta = pi/2 + eps_d(w),
//   ep-: eps_d(w) = pi*(3-2d+w)/(2t) + O(t^-2)
//   ep+: eps_d(w) = pi*(4-2d+w)/(2t) + O(t^-2)
// and  f = sin(a*theta - pi/4) = sqrt(2)/2*(1 + eps) + O(eps^2)
//       g = sin(a*theta + pi/4) = sqrt(2)/2*(1 - eps) + O(eps^2)
// while g4 = sin(4*theta + pi/4) = sqrt(2)/2*(1 + 4*pi/t) + O(t^-2)   (both windows)
// So F - C = sqrt(2)/2 * pi/(2t) * P(w) + O(t^-2), with P a rational-coefficient
// linear polynomial computed exactly per equation. P determines the k->infty
// behavior: root of P in [0,1] -> w* converges to it; P(0)=0 or P(1)=0 ->
// borderline (w* approaches the boundary, second order decides); P != 0 on
// [0,1] -> the crossing exits the window at a finite k (exit side = sign
// structure, exit k found numerically).
//
// The eps_d(w) derivation is verified numerically at the end of the output
// (epsCheck: max |atom - firstOrderExpansion| over the window for sample k).
//
// Output: outputs/wstar-results.json. Deterministic.
const fs = require('fs');
const path = require('path');
const PI = Math.PI;

// ---- equations: F - C as term list [sign, letter, d] with d = X - freq, or 'abs4' for g4 ----
const EQS = [
  { id: 'epm-2gXm2-L1', window: 'ep-', form: '+2g{X-2}', layer: 'L1',
    terms: [[1, 'g', 2], [1, 'g', 2], [-1, 'f', 2], [-1, 'f', 0]] },
  { id: 'epm-gXm4gX-L1', window: 'ep-', form: '+g{X-4}+g{X}', layer: 'L1(24)',
    terms: [[1, 'g', 4], [1, 'g', 0], [-1, 'g', 'abs4'], [-1, 'f', 4]] },
  { id: 'epm-gXm4gX-L2', window: 'ep-', form: '+g{X-4}+g{X}', layer: 'L2(40)',
    terms: [[1, 'g', 4], [1, 'g', 0], [-1, 'g', 6], [-1, 'f', 4]] },
  { id: 'epp-2fXm2-L1', window: 'ep+', form: '+2f{X-2}', layer: 'L1',
    terms: [[1, 'f', 2], [1, 'f', 2], [-1, 'g', 4], [-1, 'g', 2]] },
  { id: 'epp-fXm4fX-L1', window: 'ep+', form: '+f{X-4}+f{X}', layer: 'L1(24)',
    terms: [[1, 'f', 4], [1, 'f', 0], [-1, 'g', 6], [-1, 'g', 0]] },
  { id: 'epp-fXm4fX-L2', window: 'ep+', form: '+f{X-4}+f{X}', layer: 'L2(40)',
    terms: [[1, 'f', 4], [1, 'f', 0], [-1, 'g', 'abs4'], [-1, 'g', 0]] },
];

function atomTrig(K, idx, theta) {
  if (idx === 2 * K) return Math.SQRT1_2;
  const r = (idx >> 1) + 1; const a = 2 * r;
  return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4) : Math.sin(a * theta + PI / 4);
}
function termIdx(K, letter, d) {
  const freq = d === 'abs4' ? 4 : 2 * K - d;
  return letter === 'f' ? freq - 2 : freq - 1;
}
function diffVal(K, eq, th) {
  let s = 0;
  for (const [sg, letter, d] of eq.terms) s += sg * atomTrig(K, termIdx(K, letter, d), th);
  return s;
}
function windowOf(K, wn) {
  const t = 4 * K - 4;
  const th0 = PI / t;
  const thOuter = wn === 'ep-' ? PI / (4 * K - 3) : PI / (4 * K - 5);
  return { thLo: Math.min(th0, thOuter), thHi: Math.max(th0, thOuter) };
}

// ---- first-order polynomial P(w) (exact rationals as [p, q] = p/q) ----
// contribution per term (sign sg, letter, d):
//   X-relative: ep-: base = 3-2d+w  -> term contributes sg * (letter==='f' ? +1 : -1) * (3-2d+w)
//               ep+: base = 4-2d+w
//   abs4 (g4): contributes sg * 8   (since 4*pi/t = (pi/(2t))*8)
function firstOrderP(eq) {
  // P(w) = c0 + c1*w  as exact integers (common denominator 1)
  let c0 = 0, c1 = 0;
  for (const [sg, letter, d] of eq.terms) {
    if (d === 'abs4') { c0 += sg * 8; continue; }
    const base0 = (eq.window === 'ep-' ? 3 : 4) - 2 * d; // constant part of base
    // base = base0 + w ; f contributes +base, g contributes -base
    const m = (letter === 'f' ? 1 : -1) * sg;
    c0 += m * base0; c1 += m * 1;
  }
  return { c0, c1 };
}

// ---- numeric verification of the eps_d first-order expansion ----
function epsCheck(K, wn) {
  // max |atom - sqrt2/2*(1 +or- eps_d(w))| over window grid, for d in 0..8 and g4
  const { thLo, thHi } = windowOf(K, wn);
  const t = 4 * K - 4;
  let worst = 0;
  for (let g = 0; g <= 200; g++) {
    const w = g / 200;
    const th = thLo + w * (thHi - thLo);
    for (let d = 0; d <= 8; d += 2) {
      for (const letter of ['f', 'g']) {
        const av = atomTrig(K, termIdx(K, letter, d), th);
        const eps = PI * ((wn === 'ep-' ? 3 : 4) - 2 * d + w) / (2 * t);
        const app = Math.SQRT1_2 * (1 + (letter === 'f' ? eps : -eps));
        worst = Math.max(worst, Math.abs(av - app));
      }
    }
    // g4
    const g4 = atomTrig(K, termIdx(K, 'g', 'abs4'), th);
    worst = Math.max(worst, Math.abs(g4 - Math.SQRT1_2 * (1 + 4 * PI / t)));
  }
  return worst; // should be O(1/t^2)
}

// ---- main scan ----
const KMIN = parseInt(process.env.WSTAR_KMIN || '8', 10);
const KMAX = parseInt(process.env.WSTAR_KMAX || '80', 10);
const NG = 24000;

const equations = EQS.map(eq => {
  const P = firstOrderP(eq);
  return { ...eq, P, w1: P.c1 !== 0 ? -P.c0 / P.c1 : null };
});

const results = equations.map(eq => {
  const traj = [];
  for (let K = KMIN; K <= KMAX; K++) {
    const { thLo, thHi } = windowOf(K, eq.window);
    const D = th => diffVal(K, eq, th);
    const s0 = D(thLo), s1 = D(thHi);
    const roots = [];
    let prev = null;
    for (let g = 0; g <= NG; g++) {
      const th = thLo + (thHi - thLo) * g / NG;
      const v = D(th);
      if (Math.abs(v) > 1e-13) {
        if (prev !== null && ((prev.v > 0 && v <= 0) || (prev.v <= 0 && v > 0))) {
          let a = prev.th, b = th;
          for (let i = 0; i < 120; i++) { const m = (a + b) / 2; if (D(a) * D(m) <= 0) b = m; else a = m; }
          const root = (a + b) / 2;
          roots.push((root - thLo) / (thHi - thLo));
        }
        prev = { th, v };
      }
    }
    traj.push({ k: K, roots, s0, s1 });
  }
  // exit analysis: first k (>= KMIN) with no in-window root, and whether the
  // root was present at k-1 (exit event) vs never present
  let firstMissing = null, everPresent = false;
  for (const r of traj) { if (r.roots.length) everPresent = true; }
  for (const r of traj) { if (!r.roots.length) { firstMissing = r.k; break; } }
  // last k with a root
  let lastPresent = null;
  for (const r of traj) if (r.roots.length) lastPresent = r.k;
  return { id: eq.id, window: eq.window, form: eq.form, layer: eq.layer,
    P: eq.P, w1: eq.w1, traj, everPresent, firstMissing, lastPresent };
});

// ---- cross-check against published layerlaw-results.json ----
let xcheck = { n: 0, bad: [] };
const llPath = path.join(__dirname, 'layerlaw-results.json');
if (fs.existsSync(llPath)) {
  const ll = JSON.parse(fs.readFileSync(llPath, 'utf8'));
  for (const u of ll.universality) {
    const [wn, formH, layerRank] = u.key.split('|');
    const eq = results.find(r => r.window === wn && r.form === formH &&
      ((layerRank === 'L1' && (r.layer === 'L1' || r.layer === 'L1(24)')) ||
       (layerRank === 'L2' && (r.layer === 'L2(40)'))));
    if (!eq) continue;
    for (const { k, wStar } of u.wStars) {
      const t = eq.traj.find(r => r.k === k);
      if (!t) continue;
      xcheck.n++;
      const ok = t.roots.some(r => Math.abs(r - wStar) < 1e-9);
      if (!ok) xcheck.bad.push({ id: eq.id, k, published: wStar, mine: t.roots });
    }
  }
}

const epsChecks = {};
for (const K of [8, 15, 22, 40, 80]) {
  epsChecks[K] = { 'ep-': epsCheck(K, 'ep-'), 'ep+': epsCheck(K, 'ep+') };
}

const out = { kmin: KMIN, kmax: KMAX, equations: results, xcheck, epsChecks };
fs.writeFileSync(path.join(__dirname, 'outputs', 'wstar-results.json'), JSON.stringify(out, null, 1));

// console summary
for (const r of results) {
  const first = r.traj.filter(t => t.roots.length).slice(0, 3).map(t => `k${t.k}=${t.roots.map(x => x.toFixed(6)).join('/')}`).join(' ');
  const last = r.traj.filter(t => t.roots.length).slice(-3).map(t => `k${t.k}=${t.roots.map(x => x.toFixed(6)).join('/')}`).join(' ');
  console.log(`${r.id}: P(w)=${r.P.c0}${r.P.c1 >= 0 ? '+' : ''}${r.P.c1}w w1=${r.w1 === null ? 'inf' : r.w1.toFixed(4)} ever=${r.everPresent} lastPresent=k${r.lastPresent} firstMissing=k${r.firstMissing}`);
  console.log(`   first: ${first}`);
  console.log(`   last:  ${last}`);
}
console.log(`xcheck: ${xcheck.n} comparisons, ${xcheck.bad.length} bad`);
console.log('epsCheck (max |atom-firstorder|, expect O(1/t^2) decay):');
for (const K of Object.keys(epsChecks)) console.log(`  k=${K}: ${epsChecks[K]['ep-'].toExponential(3)} / ${epsChecks[K]['ep+'].toExponential(3)}`);
console.log('wrote outputs/wstar-results.json');

// ---- v2 additions: second-order exact-rational asymptotics ----
// Series (verified by expCheck2 below):
//   ep-: eps_d = pi*E(t)/t with E = (3-2d+w)/2 ; eta_d = pi*Et/t^2 with Et = (w-1)(3/2-d)
//   ep+: E = (4-2d+w)/2 ; Et = (2-d)w
//   f = s2*[1 + pi*E/t + (pi*Et - pi^2*E^2/2)/t^2]
//   g = s2*[1 - pi*E/t - (pi*Et + pi^2*E^2/2)/t^2]
//   g4 = s2*[1 + 4pi/t + (4pi*c4(w) - 8pi^2)/t^2]  with c4 = w-1 (ep-), w (ep+)
// So F-C = s2*[ (pi/t)*A(w) + (1/t^2)*(pi*B(w) + pi^2*C(w)) ] + O(t^-3), and the
// crossing solves  t*A(w) + B(w) + pi*C(w) = 0  (quadratic in w).
function secondOrder(eq) {
  const isEpm = eq.window === 'ep-';
  // polynomial helpers: [c0, c1, c2] = c0 + c1*w + c2*w^2 (exact integers/rationals as fractions)
  // use rational arithmetic with denominator 2 for E; keep everything as [num0,num1,num2] over common denom
  const Z = () => [{ n: 0, d: 1 }, { n: 0, d: 1 }, { n: 0, d: 1 }];
  const A = Z(), B = Z(), C = Z(); // coefficients of w^0,w^1,w^2, as fractions {n, d}
  const zero = { n: 0, d: 1 };
  const mk = (n, d) => { const g = (a, b) => b ? g(b, a % b) : a; const s = n < 0 ? -1 : 1; const gn = g(Math.abs(n), d) || 1; return { n: s * Math.abs(n) / gn, d: d / gn }; };
  const add = (p, q) => mk(p.n * q.d + q.n * p.d, p.d * q.d);
  const mul = (p, q) => mk(p.n * q.n, p.d * q.d);
  const addPoly = (P, Q) => P.map((p, i) => add(p, Q[i]));
  const mulLin = (p, [q0, q1]) => [mul(p, q0), add(mul(p, q1), mul(p, { n: 0, d: 1 })), zero]; // p*(q0+q1*w) -> degree <=2
  for (const [sg, letter, d] of eq.terms) {
    if (d === 'abs4') {
      // +sg*g4: A += sg*4 ; B += sg*4*c4 ; C += sg*(-8)
      const s = { n: sg, d: 1 };
      A[0] = add(A[0], mul(s, { n: 4, d: 1 }));
      const c4 = isEpm ? [{ n: -1, d: 1 }, { n: 1, d: 1 }] : [{ n: 0, d: 1 }, { n: 1, d: 1 }];
      const Bc = mulLin(mul(s, { n: 4, d: 1 }), c4);
      for (let i = 0; i < 3; i++) B[i] = add(B[i], Bc[i]);
      C[0] = add(C[0], mul(s, { n: -8, d: 1 }));
      continue;
    }
    const E0 = (isEpm ? 3 : 4) - 2 * d; // E = (E0 + w)/2
    const Et0 = isEpm ? -(3 / 2 - d) : 2 - d; // Et = (w-1)*(3/2-d) = (3/2-d)w - (3/2-d) [ep-]; (2-d)w [ep+]
    const Et1 = isEpm ? (3 / 2 - d) : (2 - d);
    const s = { n: sg, d: 1 };
    const fsign = letter === 'f' ? 1 : -1; // f: +E, +Et, -E^2/2 ; g: -E, -Et, -E^2/2
    // A += sg*fsign*(E0+w)/2
    const aLin = [{ n: E0, d: 2 }, { n: 1, d: 2 }];
    const Ac = mulLin(mul(s, { n: fsign, d: 1 }), aLin);
    for (let i = 0; i < 3; i++) A[i] = add(A[i], Ac[i]);
    // B += sg*fsign*Et  (Et = Et0 + Et1*w)  [note ep-: Et = (w-1)(3/2-d) => Et0 = -(3/2-d), Et1 = (3/2-d)]
    // ep+: eta_d = pi*w*(5/2-d)/t^2 has NO constant term (v3 fix; the earlier
    // v2 carried a spurious constant (2-d) which corrupted the ep+ B coefficients)
    const Et0r = isEpm ? { n: -(2 * (3 - 2 * d)), d: 4 } : { n: 0, d: 1 }; // -(3/2-d) = (2d-3)/2
    const Et1r = isEpm ? { n: 2 * (3 - 2 * d), d: 4 } : { n: 5 - 2 * d, d: 2 };
    const Bc = mulLin(mul(s, { n: fsign, d: 1 }), [Et0r, Et1r]);
    for (let i = 0; i < 3; i++) B[i] = add(B[i], Bc[i]);
    // C += sg*(-1/2)*E^2  (both f and g)
    // E^2 = ((E0+w)/2)^2 = (E0^2 + 2*E0*w + w^2)/4
    const Cc = [
      mul(mul(s, { n: -1, d: 8 }), { n: E0 * E0, d: 1 }),
      mul(mul(s, { n: -1, d: 4 }), { n: E0, d: 1 }),
      mul(mul(s, { n: -1, d: 8 }), { n: 1, d: 1 }),
    ];
    for (let i = 0; i < 3; i++) C[i] = add(C[i], Cc[i]);
  }
  return { A, B, C };
}
function polyEval(P, w) { return P[0].n / P[0].d + (P[1].n / P[1].d) * w + (P[2].n / P[2].d) * w * w; }
function quadRootNear(t, A, B, C, near) {
  // solve t*A(w) + B(w) + pi*C(w) = 0 (quadratic), pick root closest to `near`
  const pi = Math.PI;
  const a2 = t * A[2].n / A[2].d + pi * C[2].n / C[2].d;
  const a1 = t * A[1].n / A[1].d + B[1].n / B[1].d + pi * C[1].n / C[1].d;
  const a0 = t * A[0].n / A[0].d + B[0].n / B[0].d + pi * C[0].n / C[0].d;
  if (Math.abs(a2) < 1e-15) return -a0 / a1;
  const disc = a1 * a1 - 4 * a2 * a0;
  if (disc < 0) return null;
  const r1 = (-a1 + Math.sqrt(disc)) / (2 * a2), r2 = (-a1 - Math.sqrt(disc)) / (2 * a2);
  if (Math.abs(r1 - near) <= Math.abs(r2 - near)) return r1; else return r2;
}
// numeric check of the second-order atom series
function etaCheck(K, wn) {
  // direct numeric verification of eta: (a*theta - pi/2 - eps)*t^2/pi should equal Et(w)
  const t = 4 * K - 4;
  const { thLo, thHi } = windowOf(K, wn);
  const isEpm = wn === 'ep-';
  let worst = 0;
  for (let g = 0; g <= 100; g++) {
    const w = g / 100;
    const th = thLo + w * (thHi - thLo);
    for (let d = 0; d <= 8; d += 2) {
      const a = 2 * K - d;
      const eps = PI * ((isEpm ? 3 : 4) - 2 * d + w) / (2 * t);
      const eta = (a * th - PI / 2 - eps) * t * t / PI;
      const Et = isEpm ? (w - 1) * (3 / 2 - d) : (5 / 2 - d) * w;
      worst = Math.max(worst, Math.abs(eta - Et));
    }
  }
  return worst;
}
function expCheck2(K, wn) {
  const t = 4 * K - 4;
  const { thLo, thHi } = windowOf(K, wn);
  const isEpm = wn === 'ep-';
  let worst = 0;
  for (let g = 0; g <= 200; g++) {
    const w = g / 200;
    const th = thLo + w * (thHi - thLo);
    for (let d = 0; d <= 8; d += 2) {
      for (const letter of ['f', 'g']) {
        const av = atomTrig(K, termIdx(K, letter, d), th);
        const E = ((isEpm ? 3 : 4) - 2 * d + w) / 2;
        const Et = isEpm ? (w - 1) * (3 / 2 - d) : (5 / 2 - d) * w;
        const app = Math.SQRT1_2 * (letter === 'f'
          ? 1 + Math.PI * E / t + (Math.PI * Et - Math.PI * Math.PI * E * E / 2) / (t * t)
          : 1 - Math.PI * E / t - (Math.PI * Et + Math.PI * Math.PI * E * E / 2) / (t * t));
        worst = Math.max(worst, Math.abs(av - app));
      }
    }
    const g4 = atomTrig(K, termIdx(K, 'g', 'abs4'), th);
    const c4 = isEpm ? w - 1 : w;
    const app4 = Math.SQRT1_2 * (1 + 4 * Math.PI / t + (4 * Math.PI * c4 - 8 * Math.PI * Math.PI) / (t * t));
    worst = Math.max(worst, Math.abs(g4 - app4));
  }
  return worst;
}
// extinction threshold: continuous-k bisection of F-C at the OUTER boundary
function extinctionK(eq) {
  const wB = eq.window === 'ep-' ? 0 : 1;
  const DatK = k => {
    const t = 4 * k - 4;
    const th0 = PI / t;
    const thOuter = eq.window === 'ep-' ? PI / (4 * k - 3) : PI / (4 * k - 5);
    const thLo = Math.min(th0, thOuter), thHi = Math.max(th0, thOuter);
    const th = thLo + wB * (thHi - thLo);
    let s = 0;
    for (const [sg, letter, d] of eq.terms) {
      const freq = d === 'abs4' ? 4 : 2 * k - d;
      const av = letter === 'f' ? Math.sin(freq * th - PI / 4) : Math.sin(freq * th + PI / 4);
      s += sg * av;
    }
    return s;
  };
  // find sign change in k in [8, 30]
  let prev = null, bracket = null;
  for (let k = 8; k <= 30; k += 0.05) {
    const v = DatK(k);
    if (prev !== null && ((prev.v > 0 && v <= 0) || (prev.v <= 0 && v > 0))) { bracket = [prev.k, k]; break; }
    prev = { k, v };
  }
  if (!bracket) return null;
  let [a, b] = bracket;
  for (let i = 0; i < 80; i++) { const m = (a + b) / 2; if (DatK(a) * DatK(m) <= 0) b = m; else a = m; }
  return { kStar: (a + b) / 2, wBoundary: wB };
}

// ---- assemble v2 ----
const v2 = equations.map(eq => {
  const SO = secondOrder(eq);
  const t = 4 * 80 - 4; // representative t for the boundary-value sign check
  const wB = eq.window === 'ep-' ? 0 : 1;
  const boundary2 = Math.PI * polyEval(SO.B, wB) + Math.PI * Math.PI * polyEval(SO.C, wB); // sign of F-C at boundary, large k
  // predicted root near the boundary for each k (quadratic solve)
  const pred = [];
  for (let K = KMIN; K <= KMAX; K++) {
    const tt = 4 * K - 4;
    const near = wB;
    pred.push({ k: K, wPred: quadRootNear(tt, SO.A, SO.B, SO.C, near) });
  }
  const ext = extinctionK(eq);
  return { id: eq.id, SO, boundary2Sign: Math.sign(boundary2), boundary2, pred, extinction: ext };
});
const eps2 = {};
for (const K of [8, 15, 22, 40, 80]) eps2[K] = { 'ep-': expCheck2(K, 'ep-'), 'ep+': expCheck2(K, 'ep+'), eta: { 'ep-': etaCheck(K, 'ep-'), 'ep+': etaCheck(K, 'ep+') } };
const outV2 = { v2, eps2 };
fs.writeFileSync(path.join(__dirname, 'outputs', 'wstar-v2.json'), JSON.stringify(outV2, null, 1));
console.log('\n==== v2: second-order exact asymptotics ====');
for (const r of v2) {
  const P = (p) => p.map((q, i) => (q.n === 0 ? '' : (q.n / q.d) + (i === 0 ? '' : i === 1 ? '*w' : '*w^2'))).filter(s => s).join(' + ') || '0';
  console.log(`${r.id}: A=${P(r.SO.A)} B=${P(r.SO.B)} C=${P(r.SO.C)}`);
  console.log(`   boundary(w=${r.SO ? (r.id.startsWith('epm') ? 0 : 1) : '?'}) second-order sign=${r.boundary2Sign} (${r.boundary2.toExponential(4)}) extinction k*=${r.extinction ? r.extinction.kStar.toFixed(6) : 'none in [8,30]'}`);
  // compare predicted vs numeric for a few k
  const eqRef = results.find(q => q.id === r.id);
  const sample = [10, 15, 22, 40, 80].map(K => {
    const pr = r.pred.find(p => p.k === K); const tr = eqRef.traj.find(q => q.k === K);
    const num = tr.roots.length ? Math.min(...tr.roots.map(x => Math.abs(x - (r.id.startsWith('epm') ? 0 : 1)) < 0.5 ? x : 9)) : null;
    return `k${K}: num=${tr.roots.length ? tr.roots.join('/') : 'EXTINCT'} pred=${pr.wPred === null ? 'null' : pr.wPred.toFixed(6)}`;
  }).join('  ');
  console.log(`   ${sample}`);
}
console.log('epsCheck2 (max |atom - 2nd order series|, expect O(1/t^3)) and etaCheck (max |eta-Et|, expect O(1/t)):');
for (const K of Object.keys(eps2)) console.log(`  k=${K}: series ${eps2[K]['ep-'].toExponential(3)} / ${eps2[K]['ep+'].toExponential(3)}  eta ${eps2[K].eta['ep-'].toExponential(3)} / ${eps2[K].eta['ep+'].toExponential(3)}`);
console.log('wrote outputs/wstar-v2.json');
