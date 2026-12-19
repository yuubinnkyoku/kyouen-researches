#!/usr/bin/env node
// sharp_core.js — SHARP-core explorer/verifier: D = D(T) at family spots
// fast lane s11, 1930z session, claim 2026-12-19-1930z-sharp-core-claim
//
// Family spot: t = A/B > 1 rational, phi = atan(B/A), s = round(pi/(2*phi)) even >= 6,
//   k = s/2+1. TOP3 construction value D(T) = max(g3-f2, g2-f3) (K2678).
// Target theorem: global D = D(T) at every family spot (=> SHARP: inf minV/D = 1).
//
// Modes:
//   family [tmax [kmax]]  — all integer t in [4, tmax] with s even: exact D vs D(T)
//   rational [Bmax [Amax [kmax]]] — Farey-style rational t with s even: exact check
//   enum t k               — full C(n,5) enumeration (exact) for spot (k, t)
//   nearmin t k [thr]      — all 5-sets with box < thr*minV (exact windowed enum),
//                            classify structure (T sign-variants vs others)
//   zones t k              — value-multiset zone report (u-values, pairs, arms)
//   sweep-repro            — reproduce K2679 sweep (even t <= 80) D=D(T) 39/39
const path = require("path");
const M = require(path.resolve(__dirname, "model.js"));

function sOf(A, B) { // s = round(pi/(2*atan(B/A))), float (definition-level only)
  const phi = Math.atan(B / A);
  const x = Math.PI / (2 * phi);
  return { s: Math.round(x), x, phi, eps: Math.abs(x - Math.round(x)) };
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
  return { k, A, B, X, Hh, f, g, M: Mv, pos, neg, p1, p2, p3, minV, DTval, W, D, P: pos.length, N: neg.length, pts };
}

function modeFamily(tmax = 120, kmax = 130) {
  const rows = [];
  for (let t = 4; t <= tmax; t++) {
    const { s, eps } = sOf(t, 1);
    if (s % 2 !== 0 || s < 6) continue;
    const k = s / 2 + 1;
    if (k > kmax) continue;
    const S = exactSpot(k, t, 1);
    rows.push({
      t, s, k, n: S.pts.length, P: S.P, N: S.N, p1: S.p1, p2: S.p2, p3: S.p3,
      family: S.p1 === s / 2 && Math.min(S.p2, S.p3) === s / 2 - 1 && Math.max(S.p2, S.p3) === s / 2 + 1,
      D_eq_DT: S.D === S.DTval, fail: S.W === S.D,
      margin: S.minV === null ? null : Number(S.minV - S.D) / Number(S.D),
      eps
    });
  }
  const ok = rows.filter(r => r.family);
  console.log(JSON.stringify({
    n: rows.length, allFamily: rows.every(r => r.family), allD_eq_DT: rows.every(r => r.D_eq_DT),
    allTTfail: rows.every(r => r.fail), best: ok.slice().sort((a, b) => a.margin - b.margin)[0] ?? null, rows
  }, null, 1));
}

function modeRational(Bmax = 6, Amax = 60, kmax = 60) {
  const rows = [];
  const seen = new Set();
  for (let B = 1; B <= Bmax; B++) for (let A = 2; A <= Amax; A++) {
    let a = A, b = B;
    while (b > 1) { const dd = gcd(a, b); if (dd === 1) break; a /= dd; b /= dd; }
    if (b !== B && seen.has(a + "/" + b)) continue;
    seen.add(a + "/" + b);
    if (a / b <= 1) continue;
    const { s } = sOf(a, b);
    if (s % 2 !== 0 || s < 6) continue;
    const k = s / 2 + 1;
    if (k > kmax) continue;
    const S = exactSpot(k, a, b);
    rows.push({
      t: a + "/" + b, s, k, P: S.P, family: S.p1 === s / 2 && Math.min(S.p2, S.p3) === s / 2 - 1 && Math.max(S.p2, S.p3) === s / 2 + 1,
      D_eq_DT: S.D === S.DTval, fail: S.W === S.D,
      margin: Number(S.minV - S.D) / Number(S.D)
    });
  }
  console.log(JSON.stringify({
    n: rows.length, allFamily: rows.every(r => r.family), allD_eq_DT: rows.every(r => r.D_eq_DT),
    allTTfail: rows.every(r => r.fail), viol: rows.filter(r => !r.D_eq_DT || !r.family), rows: rows.slice(0, 400)
  }, null, 1));
}
function gcd(x, y) { while (y) { const t = x % y; x = y; y = t; } return x; }

function modeEnum(A, B, k) {
  const S = exactSpot(k, A, B);
  const pts = S.pts, n = pts.length;
  const [Wf, Df] = M.WD_full_subsets(pts.map(p => p[0]), pts.map(p => p[1]));
  console.log(JSON.stringify({
    t: A + "/" + B, k, n, P: S.P, p1: S.p1, p2: S.p2, p3: S.p3,
    family: S.p1 === k - 1 && Math.min(S.p2, S.p3) === k - 2 && Math.max(S.p2, S.p3) === k,
    W_core: String(S.W), W_full: String(Wf), D_core: String(S.D), D_full: String(Df),
    DT: String(S.DTval), minV: String(S.minV), D_eq_DT: S.D === S.DTval,
    core_eq_full: S.W === Wf && S.D === Df, fail: S.W === S.D
  }, null, 1));
}

function modeNearmin(A, B, k, thrS = "1.0") {
  // enumerate all 5-sets with box < thr * minV using u-window pruning (exact BigInt),
  // each qualifying set exactly once (a = u-min point, b = u-max point forced)
  const S = exactSpot(k, A, B);
  const pts = S.pts, n = pts.length;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  const lim = S.minV * BigInt(Math.round(parseFloat(thrS) * 1000)) / 1000n; // thr*minV rational approx >= true
  const idx = [...Array(n).keys()].sort((a, b) => (U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : a - b));
  // Each qualifying 5-set is counted exactly once: force a = its u-min point and
  // b = its u-max point (u-values are pairwise distinct at rational spots), and
  // choose the remaining 3 points from strictly between. Same scheme as
  // enumerateSmallBox in sharp_core_lemmas.js; a band-subset sweep would
  // overcount each set once per containing band.
  const hits = [];
  for (let i = 0; i < n - 1; i++) {
    const a = idx[i];
    for (let j = i + 1; j < n; j++) {
      const b = idx[j];
      if (U[b] - U[a] > lim) break;
      const m = j - i + 1; // band size
      if (m < 5) continue;
      const mid = [];
      for (let w = i + 1; w <= j - 1; w++) mid.push(idx[w]);
      const mm = mid.length;
      for (let a2 = 0; a2 < mm - 2; a2++) for (let b2 = a2 + 1; b2 < mm - 1; b2++)
        for (let c2 = b2 + 1; c2 < mm; c2++) {
          const s5 = [a, mid[a2], mid[b2], mid[c2], b];
          const box = M.box5(pts, s5);
          if (box < lim) {
            hits.push({ pts: s5, box: String(box), boxEqDT: box === S.DTval, boxEqMinV: box === S.minV });
          }
        }
    }
  }
  // classify
  const cls = {};
  for (const h of hits) {
    const key = h.box + "|" + (h.boxEqDT ? "DT" : h.boxEqMinV ? "minV" : "other");
    cls[key] = (cls[key] || 0) + 1;
  }
  console.log(JSON.stringify({
    t: A + "/" + B, k, n, DT: String(S.DTval), minV: String(S.minV), D: String(S.D),
    lim: String(lim), nhits: hits.length, classify: cls,
    hits: hits.slice(0, 40).map(h => ({ box: h.box, eqDT: h.boxEqDT, eqMinV: h.boxEqMinV, pts: h.pts }))
  }, null, 1));
}

function modeSweepRepro() {
  const rows = [];
  for (let t = 4; t <= 80; t += 2) {
    const { s } = sOf(t, 1);
    const k = Math.floor(s / 2) + 1;
    if (k > 66) { rows.push({ t, s, k, skipped: true }); continue; }
    const S = exactSpot(k, t, 1);
    rows.push({
      t, s, k, family: S.p1 === s / 2 && Math.min(S.p2, S.p3) === s / 2 - 1 && Math.max(S.p2, S.p3) === s / 2 + 1,
      D_eq_DT: S.D === S.DTval, gapExact: Number(S.minV - S.D) / Number(S.D)
    });
  }
  const ok = rows.filter(r => !r.skipped);
  console.log(JSON.stringify({ n: ok.length, allD_eq_DT: ok.every(r => r.D_eq_DT), rows }, null, 1));
}

const mode = process.argv[2] || "family";
if (mode === "family") modeFamily(parseInt(process.argv[3] || "120"), parseInt(process.argv[4] || "130"));
else if (mode === "rational") modeRational(parseInt(process.argv[3] || "6"), parseInt(process.argv[4] || "60"), parseInt(process.argv[5] || "60"));
else if (mode === "enum") modeEnum(parseInt(process.argv[3]), parseInt(process.argv[4]), parseInt(process.argv[5]));
else if (mode === "nearmin") modeNearmin(parseInt(process.argv[3]), parseInt(process.argv[4]), parseInt(process.argv[5]), process.argv[6] || "1.0");
else if (mode === "sweep-repro") modeSweepRepro();
else console.log("usage: sharp_core.js {family|rational|enum|nearmin|sweep-repro} ...");
