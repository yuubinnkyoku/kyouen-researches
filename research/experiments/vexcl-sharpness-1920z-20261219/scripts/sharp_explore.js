#!/usr/bin/env node
// sharp_explore.js — V-EXCL sharpness explorer (minV/D infimum study)
// fast lane s11, 1845z follow-up session 2026-12-19 ~19:2xZ
//
// Question: K2678 proved minV > D unconditionally (V-EXCL). How sharp is it?
//   inf over rational t>1, k>=2 of minV/D = ?   (empirically 1.0004591 at (23,28))
// Mechanism (hand-derived, to be machine-checked here):
//   For t with s = round(pi/(2*phi)), phi = atan(B/A), even s, the psi-spectrum has
//   p1 = s/2 and the DELTA-PAIR {s/2-1, s/2+1} with psi_{2,3} = pi/4 - 2*phi +/- e,
//   e = |delta|/2, delta = 2*s*phi - pi.  Then (TOP3 construction T):
//     minV   = 2*M*sin(2*phi + e)
//     D(T)  = 2*M*sin(2*phi)*(cos e + sin e)      [branch g2 - f3]
//     gap   = minV/D(T) - 1 = sin e*(cos2phi - sin2phi) / (sin2phi*(cos e + sin e))
//           ~ e/(2*phi)  -> relative gap governed by dist(pi/(2*phi), Z).
//   All exact BigInt cross-checks against the published wtt_verify.js model.
//
// Modes:
//   node sharp_explore.js law       — closed-form law vs exact BigInt for family spots
//   node sharp_explore.js sweep     — even-t sweep, exact BigInt ratios + law
//   node sharp_explore.js witness   — D-achieving 5-set extraction for record spots
//   node sharp_explore.js predict m — record series (float law) up to t=2m
//   node sharp_explore.js census   — k=2..24 x t=2..40 P3 census (D vs D(T), margins)
//   node sharp_explore.js bigspot  — t=904,1808: family structure (exact) + D=D(T) (float)
//   node sharp_explore.js regime   — hypothesis test: floor(s/2)+1 <= k <= s-2 => D=D(T)
//   node sharp_explore.js kscan    — t=14, k=12..24 (k-independence & collapse at k=s)
const fs = require("fs");
const path = require("path");
const VERIF = process.env.WTT_VERIFY ||
  path.resolve(__dirname, "../../winner-is-tt-1845z-20261219/scripts/wtt_verify.js");
const vsrc0 = fs.readFileSync(VERIF, "utf8").replace(/^#!.*\n/, "");
const vsrc = vsrc0.slice(0, vsrc0.indexOf("if (typeof process"));
const V = new Function(vsrc + "\n;return {cipow, rung_coords, model_points, mags, tt_ties, vconfigs, spans_WD, WD_core, WD_full_subsets};")();

function distPi(x) { // dist(x, pi*Z)
  const k = Math.round(x / Math.PI);
  return Math.abs(x - k * Math.PI);
}

// exact BigInt spot analysis (reuses verifier model)
function exactSpot(k, A, B) {
  const rc = V.rung_coords(k, A, B);
  const [X, Hh, f, g] = V.mags(rc);
  const M = rc[0][0], M2 = M * M;
  const pos = [], neg = [];
  for (let r = 1; r <= k; r++) (2n * X[r] * X[r] > M2 ? pos : neg).push(r);
  // psi order = X order among positives (X asc = psi asc); top-3 psi = X-desc top3
  const posDesc = pos.slice().sort((a, b) => (X[a] > X[b] ? -1 : X[a] < X[b] ? 1 : a - b));
  const p1 = posDesc[0] ?? null, p2 = posDesc[1] ?? null, p3 = posDesc[2] ?? null;
  const minV = p3 === null ? null : 2n * Hh[p3];
  const DTval = p3 === null ? null : ((g[p3] - f[p2] > g[p2] - f[p3]) ? (g[p3] - f[p2]) : (g[p2] - f[p3]));
  // global W/D via WD_core on model points
  const pts = V.model_points(k, A, B);
  const [W, D, wp, dp] = V.WD_core(pts.map(p => p[0]), pts.map(p => p[1]));
  const vcs = V.vconfigs(k, rc);
  let minVv = null; for (const v of vcs) if (minVv === null || v[2] < minVv) minVv = v[2];
  // exact ratio compare: minV/D vs minV/DTval
  return { k, A, B, X, Hh, f, g, M, pos, neg, p1, p2, p3, minV, minVv, DTval, W, D, P: pos.length, N: neg.length };
}

// closed-form law (float) for family spot t=A/B (integer t), k >= s/2+1
function lawSpot(t) {
  const phi = Math.atan(1 / t);
  const x = Math.PI / (2 * phi);
  const s = Math.round(x);
  const delta = 2 * s * phi - Math.PI;
  const e = Math.abs(delta) / 2;
  const gap = Math.sin(e) * (Math.cos(2 * phi) - Math.sin(2 * phi)) / (Math.sin(2 * phi) * (Math.cos(e) + Math.sin(e)));
  return { t, phi, s, distX: Math.abs(x - s), delta, e, gap, kmin: s / 2 + 1 };
}

function cmpRatio(a, b, c, d) { // a/b vs c/d exact
  const l = a * d, r = c * b;
  return l < r ? -1 : l > r ? 1 : 0;
}

function modeLaw() {
  const rows = [];
  for (const t of [28, 14, 226, 212, 66204]) {
    const L = lawSpot(t);
    rows.push({ t, s: L.s, family: L.s % 2 === 0, delta: L.delta, gapLaw: L.gap });
  }
  // exact BigInt check for reachable spots
  const out = [];
  for (const t of [14, 28, 42, 56, 70]) {
    const L = lawSpot(t);
    const k = Math.round(L.kmin) + 1; // s/2+1 (+1 margin)
    if (k > 60) { out.push({ t, skipped: "k too large" }); continue; }
    const S = exactSpot(k, t, 1);
    // exact gap from BigInt
    const num = S.minV - S.D;
    // ratio - 1 = num/D
    const gapExact = Number(num) / Number(S.D);
    const lawOK = Math.abs(gapExact - L.gap) / L.gap < 0.05;
    out.push({
      t, k, s: L.s, P: S.P, N: S.N, p1: S.p1, p2: S.p2, p3: S.p3,
      minV_eq_2hp3: String(S.minV) === String(2n * S.Hh[S.p3]),
      minVv_eq: S.minVv === null ? null : String(S.minVv) === String(S.minV),
      D_eq_DT: S.D === S.DTval,
      fail: String(S.W) === String(S.D),
      gapExact, gapLaw: L.gap, lawRelErr: (gapExact - L.gap) / L.gap, lawOK
    });
  }
  console.log(JSON.stringify({ lawSpots: rows, exactChecks: out }, null, 1));
}

function modeSweep() {
  const mMax = parseInt(process.argv[3] || "60", 10);
  const rows = [];
  for (let m = 2; m <= mMax; m++) {
    const t = 2 * m;
    const L = lawSpot(t);
    const k = Math.floor(L.s / 2) + 1;
    if (k > 66) { rows.push({ t, s: L.s, k, skipped: true }); continue; }
    const S = exactSpot(k, t, 1);
    const gapExact = Number(S.minV - S.D) / Number(S.D);
    const isFamily = S.p1 === L.s / 2 && Math.min(S.p2, S.p3) === L.s / 2 - 1 && Math.max(S.p2, S.p3) === L.s / 2 + 1;
    rows.push({
      t, k, s: L.s, P: S.P, N: S.N, family: isFamily,
      D_eq_DT: S.D === S.DTval, tt_win_fail: String(S.W) === String(S.D),
      gapExact, gapLaw: L.gap, lawRelErr: (gapExact - L.gap) / L.gap
    });
  }
  const ok = rows.filter(r => !r.odd && !r.skipped);
  const best = ok.slice().sort((a, b) => a.gapExact - b.gapExact)[0];
  console.log(JSON.stringify({ n: ok.length, allFamily: ok.every(r => r.family), allD_eq_DT: ok.every(r => r.D_eq_DT), allTT: ok.every(r => r.tt_win_fail), best, rows }, null, 1));
}

function modeWitness() {
  // extract the D-achieving 5-set for (k=23, t=28) and (k=24, t=28)
  const out = [];
  for (const [k, t] of [[23, 28], [24, 28], [22, 28], [23, 28]]) {
    if (out.length && k === 23 && t === 28) break;
    const S = exactSpot(k, t, 1);
    const pts = V.model_points(k, t, 1);
    const n = pts.length;
    const U = pts.map(p => p[0] - p[1]), Vv = pts.map(p => p[0] + p[1]);
    const D = S.D;
    // find u-pair (a,b) with u-span <= D and in-window v-band such that max(span,vband) === D
    const idx = [...Array(n).keys()].sort((a, b) => (U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : a - b));
    let found = null;
    for (let i = 0; i < n - 1 && !found; i++) {
      const a = idx[i];
      for (let j = i + 1; j < n && !found; j++) {
        const b = idx[j];
        const span = U[b] - U[a];
        if (span > D) break;
        const band = [];
        for (let w = i; w <= j; w++) band.push(idx[w]);
        let vmin = null, vmax = null;
        for (const p of band) { if (vmin === null || Vv[p] < Vv[vmin]) vmin = p; if (vmax === null || Vv[p] > Vv[vmax]) vmax = p; }
        const vband = Vv[vmax] - Vv[vmin];
        if ((span >= vband ? span : vband) === D && band.length >= 5) {
          // pick witness: a, b, vmin, vmax + one more from band
          const set = new Set([a, b, vmin, vmax]);
          for (const p of band) { if (set.size < 5) set.add(p); }
          if (set.size === 5) {
            found = { uPair: [a, b], vPair: [vmin, vmax], points: [...set].map(p => ({ i: p, u: String(U[p]), v: String(Vv[p]), x: String(pts[p][0]), y: String(pts[p][1]) })) };
          }
        }
      }
    }
    out.push({ k, t, D: String(D), DT: String(S.DTval), D_eq_DT: S.D === S.DTval, witness: found });
  }
  console.log(JSON.stringify(out, null, 1));
}

const mode = process.argv[2] || "law";
if (mode === "law") modeLaw();
else if (mode === "sweep") modeSweep();
else if (mode === "witness") modeWitness();
else if (mode === "predict") modePredict();
else if (mode === "census") modeCensus();
else if (mode === "bigspot") modeBigspot();
else if (mode === "kscan") modeKscan();
else if (mode === "regime") modeRegime();
else if (mode === "nearmiss") modeNearmiss();
else if (mode === "witness") modeWitness();
else console.log("usage: sharp_explore.js {law|sweep|witness} [mMax]");
// (appended modes)
function modePredict() {
  const mMax = parseInt(process.argv[3] || "2000000", 10);
  const recs = [];
  let best = null;
  for (let m = 2; m <= mMax; m++) {
    const t = 2 * m;
    const phi = Math.atan(1 / t);
    const x = Math.PI / (2 * phi);
    const s = Math.round(x);
    if (s % 2 !== 0 || s < 6) continue;
    const e = Math.abs(2 * s * phi - Math.PI) / 2;
    const gap = Math.sin(e) * (Math.cos(2 * phi) - Math.sin(2 * phi)) / (Math.sin(2 * phi) * (Math.cos(e) + Math.sin(e)));
    if (best === null || gap < best.gap) { best = { m, t, s, e, gap }; recs.push(best); }
  }
  console.log(JSON.stringify({ mMax, records: recs.slice(0, 30) }, null, 1));
}

function modeCensus() {
  // D vs D(T) over the full grid range k=2..24 x t=2..40 (P3 spots) + margin census by case
  const rows = [], margins = [];
  let nP3 = 0, nDTeq = 0, nOther = 0, counter = [];
  for (let k = 2; k <= 24; k++) for (let t = 2; t <= 40; t++) {
    const S = exactSpot(k, t, 1);
    const gap = S.minV === null ? null : Number(S.minV - S.D) / Number(S.D);
    if (gap !== null) margins.push({ k, t, case: S.P >= 3 ? "P3" : (S.P === 2 ? (S.N >= 2 ? "P2N2" : (S.N === 1 ? "P2N1" : "k2")) : "P1"), gap });
    if (S.P >= 3) {
      nP3++;
      if (S.D === S.DTval) nDTeq++; else counter.push({ k, t, margin: Number(S.minV - S.D) / Number(S.D), D: String(S.D), DT: String(S.DTval) });
    } else nOther++;
  }
  margins.sort((a, b) => a.gap - b.gap);
  const byCase = {};
  for (const m of margins) { (byCase[m.case] = byCase[m.case] || []).push(m.gap); }
  const caseSummary = Object.fromEntries(Object.entries(byCase).map(([c, v]) => [c, { n: v.length, minGap: v[0], medGap: v[Math.floor(v.length / 2)] }]));
  counter.sort((a, b) => a.margin - b.margin);
  console.log(JSON.stringify({ nP3, nDTeq, nCounterexamples: counter.length, counterExamplesSmallest12: counter.slice(0, 12), caseSummary, smallestMargins: margins.slice(0, 12) }, null, 1));
}

function floatSpectrumSpot(t) {
  // float (normalized by M) spectrum + WD_core with Numbers; exact BigInt D(T)/minV for gap
  const phi = Math.atan(1 / t);
  const L = lawSpot(t);
  const s = L.s, k = s / 2 + 1;
  // float model points
  const pts = [[0, 1], [0, -1]];
  for (let r = 1; r <= k; r++) {
    const ang = 2 * r * phi;
    const m = Math.round(ang / Math.PI);
    const eps = Math.abs(ang - m * Math.PI);
    const X = Math.sin(eps), h = Math.cos(eps);
    for (const [sx, sy] of [[1,1],[1,-1],[-1,1],[-1,-1]]) pts.push([sx*X, sy*h]);
  }
  const [W, D] = V.WD_core(pts.map(p=>p[0]), pts.map(p=>p[1]));
  // float D(T) from spectrum
  const e = L.e, d2p = 2 * phi;
  const DTfl = 2 * Math.sin(d2p) * (Math.cos(e) + Math.sin(e));
  const minVfl = 2 * Math.sin(d2p + e);
  // exact BigInt D(T), minV via verifier (cheap: mags only, no WD_core)
  const rc = V.rung_coords(k, t, 1);
  const [X, Hh, f, g] = V.mags(rc);
  const M = rc[0][0], M2 = M * M;
  const posDesc = [];
  for (let r = 1; r <= k; r++) if (2n * X[r] * X[r] > M2) posDesc.push(r);
  posDesc.sort((a, b) => (X[a] > X[b] ? -1 : X[a] < X[b] ? 1 : a - b));
  const p1 = posDesc[0], p2 = posDesc[1], p3 = posDesc[2];
  const DTbig = (g[p3] - f[p2] > g[p2] - f[p3]) ? (g[p3] - f[p2]) : (g[p2] - f[p3]);
  const minVbig = 2n * Hh[p3];
  const SC = 10n ** 40n;
  const gapExact = Number((minVbig - DTbig) * SC / DTbig) / 1e40;
  const family = p1 === s / 2 && Math.min(p2, p3) === s / 2 - 1 && Math.max(p2, p3) === s / 2 + 1;
  return { t, s, k, n: pts.length, family, p1, p2, p3,
    D_float: D, DT_float: DTfl, minV_float: minVfl,
    D_eq_DT_float: Math.abs(D - DTfl) / DTfl < 1e-9,
    W_eq_D_float: Math.abs(W - D) / D < 1e-12,
    gapExact_minV_over_DT: gapExact, gapLaw: L.gap, lawRelErr: (gapExact - L.gap) / L.gap };
}

function modeBigspot() {
  const out = [];
  for (const t of [904, 1808]) out.push(floatSpectrumSpot(t));
  console.log(JSON.stringify(out, null, 1));
}

function modeKscan() {
  const out = [];
  for (let k = 12; k <= 24; k++) {
    const S = exactSpot(k, 14, 1);
    out.push({ k, P: S.P, D_eq_DT: S.D === S.DTval, gap: Number(S.minV - S.D) / Number(S.D) });
  }
  console.log(JSON.stringify({ t: 14, rows: out }, null, 1));
}

function modeRegime() {
  // hypothesis: D = D(T)  iff  floor(s/2)+1 <= k <= s-1  (s = round(pi/(2*atan(1/t))))
  let agree = 0, disagree = 0; const viol = [];
  for (let k = 2; k <= 24; k++) for (let t = 2; t <= 40; t++) {
    const S = exactSpot(k, t, 1);
    if (S.P < 3) continue;
    const phi = Math.atan(1 / t);
    const s = Math.round(Math.PI / (2 * phi));
    const pred = (k >= Math.floor(s / 2) + 1) && (k <= s - 2);
    const actual = S.D === S.DTval;
    if (pred === actual) agree++; else { disagree++; viol.push({ k, t, s, pred, actual }); }
  }
  console.log(JSON.stringify({ agree, disagree, violations: viol }, null, 1));
}



function modeNearmiss() {
  // enumerate all 5-subsets with box <= thr*D(T) (float, pruned); classify by rung/sign structure
  const spots = [[23, 28], [13, 14]];
  const thr = 1.02;
  const out = [];
  for (const [k, t] of spots) {
    const phi = Math.atan(1 / t);
    const L = lawSpot(t);
    const DT = 2 * Math.sin(2 * phi) * (Math.cos(L.e) + Math.sin(L.e));
    const pts = [[0, 1, "r0"], [0, -1, "r0"]];
    for (let r = 1; r <= k; r++) {
      const ang = 2 * r * phi; const m = Math.round(ang / Math.PI);
      const eps = Math.abs(ang - m * Math.PI);
      const X = Math.sin(eps), h = Math.cos(eps);
      pts.push([X, h, "r" + r + "++"], [X, -h, "r" + r + "+-"], [-X, h, "r" + r + "-+"]);
      // note: (-X,-h) also exists; add for completeness
      pts.push([-X, -h, "r" + r + "--"]);
    }
    const n = pts.length;
    const U = pts.map(p => p[0] - p[1]), Vv = pts.map(p => p[0] + p[1]);
    const idx = [...Array(n).keys()].sort((a, b) => (U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : a - b));
    const lim = thr * DT;
    let cnt = 0; const structs = new Map();
    for (let i = 0; i < n - 4; i++) { const a = idx[i];
      for (let j = i + 1; j < n - 3; j++) { const b = idx[j];
        if (U[b] - U[a] > lim) break;
        for (let l = j + 1; l < n - 2; l++) { const c = idx[l];
          if (U[c] - U[a] > lim) break;
          for (let p = l + 1; p < n - 1; p++) { const d = idx[p];
            if (U[d] - U[a] > lim) break;
            for (let q = p + 1; q < n; q++) { const e = idx[q];
              if (U[e] - U[a] > lim) break;
              const s = [a, b, c, d, e];
              let vlo = Vv[a], vhi = vlo;
              for (const ii of s) { if (Vv[ii] < vlo) vlo = Vv[ii]; else if (Vv[ii] > vhi) vhi = Vv[ii]; }
              const dd = Math.max(U[e] - U[a], vhi - vlo);
              if (dd <= lim) {
                cnt++;
                const key = s.map(ii => pts[ii][2]).sort().join(",");
                const rec = structs.get(key) || { n: 0, minDd: Infinity };
                rec.n++; if (dd < rec.minDd) rec.minDd = dd;
                structs.set(key, rec);
              }
            } } } } }
    const top = [...structs.entries()].map(([key, v]) => ({ struct: key, count: v.n, minBox_relDT: v.minDd / DT }))
      .sort((x, y) => x.minBox_relDT - y.minBox_relDT).slice(0, 25);
    out.push({ k, t, n, thr, DT_float: DT, nNearmiss: cnt, nDistinctStructs: structs.size, smallest: top });
  }
  console.log(JSON.stringify(out, null, 1));
}
