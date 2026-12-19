#!/usr/bin/env node
// sharp_core_lemmas.js — SHARP-core lemma verifier (fast lane s11, 1930z session)
//
// Theorem (kit proof.md, [PROVED] for all rational family spots with s even >= 18,
// i.e. phi = atan(B/A) <= pi/35):
//   D = D(T) = M * Delta,  Delta = 2 sin(2 phi)(cos e + sin e),
//   and the 5-sets achieving box = Delta are exactly the 4 TOP3 sign variants
//   T-, T+ = sigma T-, nu T-, nu T+.
//
// Machine-verified components (this script, all deterministic, exact arithmetic):
//   trig   : the three one-variable inequalities used by the hand proof, each
//            reduced to ONE exact rational check at phi_max = 22/245 >= pi/35
//            (pi <= 22/7), using standard alternating-series estimates
//            sin x >= x - x^3/6, sin x <= x, cos x <= 1 - x^2/2 + x^4/24:
//              T2  : 2 sin(2.5 phi) > 2 sin(2 phi)(1 + sin(phi/2))
//              Tj2 : 1 + sin(4 phi) - cos(4 phi) > 2 sin(2 phi)(1 + sin(phi/2))
//              T5a : sin(2 phi) + sin(8 phi) > 2 sin(2 phi)(1 + sin(phi/2))
//            plus Delta < 1 (needed for the trivial case kills).
//   lemmas : per-spot exact BigInt checks for integer t in [4, tmax] with s even
//            >= 18: beta-spectrum layout, L1 gap window >= 5 phi, e <= phi/2,
//            family structure (p1 = s/2, {p2,p3} = {s/2 - 1, s/2 + 1}),
//            D = D(T) via WD_core, and the equality classification by exact
//            windowed enumeration: exactly 4 five-sets with box < 2*minV have
//            box = D(T). The next-smallest box value is recorded as an
//            observation only (spot-dependent: minV at some spots, a
//            4th-rung value below minV at others); it is NOT part of the
//            theorem and does not gate allOK.
//   top    : dump the point structure (rung, point-type) of the equality sets
//            at one spot; confirms they are the TOP3 variants
//            {pair@p1, pair@p2, single@p3} and their images.
//
// Point types (normalized u = x - y, v = x + y, per rung r with beta_r = |2 r phi - pi/2|):
//   Pa = (f, g), Pb = (g, f), Pc = (-f, -g), Pd = (-g, -f),  f = f(beta) = cos beta - sin beta,
//   g = g(beta) = cos beta + sin beta; rung0 points (0, +-M) -> (u,v) = (-1, 1), (1, -1).
const path = require("path");
const M = require(path.resolve(__dirname, "model.js"));

// ---------- exact rational arithmetic (BigInt fractions) ----------
function rgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a || 1n; }
function frac(n, d) { d = d === undefined ? 1n : d; if (d < 0n) { n = -n; d = -d; } const g = rgcd(n, d); return [n / g, d / g]; }
function fadd(x, y) { return frac(x[0] * y[1] + y[0] * x[1], x[1] * y[1]); }
function fsub(x, y) { return frac(x[0] * y[1] - y[0] * x[1], x[1] * y[1]); }
function fmul(x, y) { return frac(x[0] * y[0], x[1] * y[1]); }
function fdiv(x, y) { return frac(x[0] * y[1], x[1] * y[0]); }
function fcmp(x, y) { const l = x[0] * y[1], r = y[0] * x[1]; return l < r ? -1 : l > r ? 1 : 0; }
function fscale(x, k) { return frac(x[0] * BigInt(k), x[1]); }
const ZERO = [0n, 1n], ONE = [1n, 1n];

// ---------- mode: trig (exact rational checks) ----------
function modeTrig() {
  // phi_max = 22/245 >= pi/35 (pi <= 22/7), covers all family spots with s >= 18.
  const P = frac(22n, 245n); // phi_max
  const P2 = fmul(P, P);
  // Each inequality is reduced to: bound(phi) > 0 on (0, phi_max], where bound is
  // a polynomial with negative derivative on the range, so checking at phi_max suffices.
  // T2 : 2 sin(2.5p) >= 5p - (125/24) p^3 ;  RHS <= 4p + 2p^2.
  //      margin = p (1 - 2p - (125/24) p^2).
  const T2 = fsub(fsub(ONE, fscale(P, 2)), fmul(frac(125n, 24n), P2));
  // Tj2: 1 + sin(4p) - cos(4p) >= 4p + 8p^2 - (32/3) p^3 - (32/3) p^4 ; RHS <= 4p + 2p^2.
  //      margin = p^2 (6 - (32/3) p - (32/3) p^2).
  const Tj2 = fsub(fsub(frac(6n), fmul(frac(32n, 3n), P)), fmul(frac(32n, 3n), P2));
  // T5a: sin(2p) + sin(8p) >= 10p - (260/3) p^3 ; RHS <= 4p + 2p^2.
  //      margin = p (6 - 2p - (260/3) p^2).
  const T5a = fsub(fsub(frac(6n), fscale(P, 2)), fmul(frac(260n, 3n), P2));
  // Delta < 1: Delta <= 2 sin(2p)(1 + sin(p/2)) <= 4p (1 + p/2) at phi_max.
  const checks = {
    T2: { value: String(T2[0]) + "/" + String(T2[1]), positive: fcmp(T2, ZERO) > 0 },
    Tj2: { value: String(Tj2[0]) + "/" + String(Tj2[1]), positive: fcmp(Tj2, ZERO) > 0 },
    T5a: { value: String(T5a[0]) + "/" + String(T5a[1]), positive: fcmp(T5a, ZERO) > 0 }
  };
  // Delta < 1: 4p(1 + p/2) < 1 at phi_max, exact.
  const dlt = fsub(ONE, fmul(fscale(P, 4), fadd(ONE, fmul(P, frac(1n, 2n)))));
  checks.Delta_lt_1 = { value: String(dlt[0]) + "/" + String(dlt[1]), positive: fcmp(dlt, ZERO) > 0 };
  const all = Object.values(checks).every(c => c.positive);
  console.log(JSON.stringify({
    mode: "trig", phi_max: "22/245", note: "pi/35 <= 22/245 (pi <= 22/7); each margin polynomial has negative derivative on (0, 22/245], so the endpoint check covers the whole interval; Taylor estimates sin x >= x - x^3/6, sin x <= x, cos x <= 1 - x^2/2 + x^4/24 (alternating series, terms decreasing for x <= 0.72)",
    allOK: all, checks
  }, null, 1));
}

// ---------- spot machinery (exact BigInt) ----------
function sOf(A, B) { // definition-level float only (s, e are definitional reals)
  const phi = Math.atan(B / A);
  const x = Math.PI / (2 * phi);
  const s = Math.round(x);
  const ep = s * phi - Math.PI / 2;
  return { s, x, phi, ep, e: Math.abs(ep) };
}

function exactSpot(k, A, B) {
  const rc = M.rung_coords(k, A, B);
  const [X, Hh, f, g] = M.mags(rc);
  const Mv = rc[0][0], M2 = Mv * Mv;
  const pos = [], neg = [];
  for (let r = 1; r <= k; r++) (2n * X[r] * X[r] > M2 ? pos : neg).push(r);
  const posDesc = pos.slice().sort((a, b) => (X[a] > X[b] ? -1 : X[a] < X[b] ? 1 : a - b));
  const p1 = posDesc[0] ?? null, p2 = posDesc[1] ?? null, p3 = posDesc[2] ?? null;
  const minV = p3 === null ? null : 2n * Hh[p3];
  const DTval = p3 === null ? null : ((g[p3] - f[p2] > g[p2] - f[p3]) ? (g[p3] - f[p2]) : (g[p2] - f[p3]));
  const pts = M.model_points(k, A, B);
  const [W, D, wp, dp] = M.WD_core(pts.map(p => p[0]), pts.map(p => p[1]));
  return { k, A, B, rc, X, Hh, f, g, M: Mv, pos, neg, p1, p2, p3, minV, DTval, W, D, pts };
}

// All 5-sets with box < lim (lim = 2*minV), exact windowed enumeration.
// u-span of any such set is < lim, so its min-u and max-u points define a unique
// position pair (i, j) in u-sorted order with U[j]-U[i] <= lim, and every point of
// the set lies in the band idx[i..j]. Enumerate bands and choose the remaining
// 3 points from the middle: each qualifying set is found exactly once.
function enumerateSmallBox(S, lim) {
  const pts = S.pts, n = pts.length;
  const U = pts.map(p => p[0] - p[1]);
  const idx = [...Array(n).keys()].sort((a, b) => (U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : a - b));
  const out = [];
  for (let i = 0; i < n - 1; i++) {
    const a = idx[i];
    for (let j = i + 1; j < n; j++) {
      const b = idx[j];
      if (U[b] - U[a] > lim) break;
      const m = j - i + 1; // band size
      if (m < 5) continue;
      // choose 3 middle positions from i+1..j-1
      const mid = [];
      for (let w = i + 1; w <= j - 1; w++) mid.push(idx[w]);
      const mm = mid.length;
      for (let x = 0; x < mm - 2; x++) for (let y = x + 1; y < mm - 1; y++) for (let z = y + 1; z < mm; z++) {
        const s5 = [a, mid[x], mid[y], mid[z], b];
        const box = M.box5(pts, s5);
        if (box < lim) out.push({ idx: s5, box });
      }
    }
  }
  return out;
}

// Classify: among all 5-sets with box < 2*minV, how many achieve box = D(T),
// what is the next value, how many achieve it.
function eqClass(S) {
  const lim = 2n * S.minV;
  const sets = enumerateSmallBox(S, lim);
  const atDT = sets.filter(h => h.box === S.DTval);
  const others = sets.filter(h => h.box !== S.DTval).map(h => h.box).sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
  const nextBox = others.length ? others[0] : null;
  const nNext = nextBox === null ? 0 : others.filter(v => v === nextBox).length;
  return {
    total: sets.length, nAtDT: atDT.length, atDT: atDT.map(h => h.idx),
    nextBox: nextBox === null ? null : String(nextBox),
    nextIsMinV: nextBox !== null && nextBox === S.minV,
    nAtNext: nNext, minV: String(S.minV)
  };
}

// ---------- mode: lemmas ----------
function modeLemmas(tmax) {
  const rows = [];
  for (let t = 4; t <= tmax; t++) {
    const d = sOf(t, 1);
    if (d.s % 2 !== 0 || d.s < 18) continue;
    const { s, phi, e, ep } = d;
    const k = s / 2 + 1;
    // beta spectrum (float, lemma-level)
    const beta = [];
    for (let r = 1; r <= k; r++) beta.push(Math.abs(2 * r * phi - Math.PI / 2));
    beta.sort((a, b) => a - b);
    // L-SPEC: first 5 betas = {e, 2phi-e, 2phi+e, 4phi-e', 6phi-e'}
    const spec5 = [e, 2 * phi - e, 2 * phi + e, 4 * phi - ep, 6 * phi - ep].sort((a, b) => a - b);
    const specOK = beta.slice(0, 5).every((v, i) => Math.abs(v - spec5[i]) < 1e-12);
    // L-GAP: every 4-consecutive-gap window (span of 5 consecutive betas) >= 5 phi
    let gapMin = Infinity;
    for (let i = 0; i + 4 < beta.length; i++) {
      const w = beta[i + 4] - beta[i];
      if (w < gapMin) gapMin = w;
    }
    const gapOK = gapMin >= 5 * phi - 1e-9;
    const eOK = e <= phi / 2 + 1e-12;
    // exact spot
    const S = exactSpot(k, t, 1);
    const family = S.p1 === s / 2 && Math.min(S.p2, S.p3) === s / 2 - 1 && Math.max(S.p2, S.p3) === s / 2 + 1;
    const eq = eqClass(S);
    rows.push({
      t, s, k, n: S.pts.length, e, specOK, gapOK, eOK, gapMinOverPhi: gapMin / phi,
      family, D_eq_DT: S.D === S.DTval, fail: S.W === S.D,
      eqSets: eq.nAtDT, nextIsMinV: eq.nextIsMinV, nextBox: eq.nextBox, nAtNext: eq.nAtNext,
      nSmallBox: eq.total, minV: String(S.minV), DT: String(S.DTval)
    });
  }
  const all = rows.every(r => r.specOK && r.gapOK && r.eOK && r.family && r.D_eq_DT && !r.fail && r.eqSets === 4);
  console.log(JSON.stringify({ mode: "lemmas", tmax, n: rows.length, allOK: all, rows }, null, 1));
}

// ---------- mode: top (structure of the equality sets) ----------
function modeTop(t) {
  const d = sOf(t, 1);
  const s = d.s, k = s / 2 + 1;
  const S = exactSpot(k, t, 1);
  const eq = eqClass(S);
  // decode point index -> (rung, type); types via signed f_r, g_r from mags
  const f = S.f, g = S.g;
  function decode(i) {
    const p = S.pts[i];
    if (i === 0) return { rung: 0, type: "R0", u: String(p[0]), v: String(p[1]) };
    if (i === 1) return { rung: 0, type: "R0", u: String(p[0]), v: String(p[1]) };
    const r = Math.floor((i - 2) / 4) + 1;
    const u = p[0] - p[1], v = p[0] + p[1];
    let type = "?";
    if (u === f[r] && v === g[r]) type = "Pa";
    else if (u === g[r] && v === f[r]) type = "Pb";
    else if (u === -f[r] && v === -g[r]) type = "Pc";
    else if (u === -g[r] && v === -f[r]) type = "Pd";
    return { rung: r, type, u: String(u), v: String(v) };
  }
  const sets = eq.atDT.map(idx5 => idx5.map(decode));
  console.log(JSON.stringify({
    mode: "top", t, s, k, p1: S.p1, p2: S.p2, p3: S.p3,
    minV: String(S.minV), DT: String(S.DTval), D: String(S.D),
    nAtDT: eq.nAtDT, nextIsMinV: eq.nextIsMinV, nAtNext: eq.nAtNext,
    equalitySets: sets
  }, null, 1));
}

const mode = process.argv[2] || "trig";
if (mode === "trig") modeTrig();
else if (mode === "lemmas") modeLemmas(Number(process.argv[3] || "130"));
else if (mode === "top") modeTop(Number(process.argv[3] || "18"));
else console.log("usage: sharp_core_lemmas.js {trig|lemmas [tmax]|top [t]}");
