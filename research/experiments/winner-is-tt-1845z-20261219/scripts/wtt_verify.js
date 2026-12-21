#!/usr/bin/env node
// wtt_verify.js — winner-is-TT unconditional proof (V-EXCL resolution):
//                  exact machine verification kit
// fast lane s11, 1845Z session, claim 2026-12-19-1845z-winner-is-tt-claim
//
// THEORY UNDER TEST (hand-proved in proof.md; this kit machine-verifies the
// exact integer-level consequences):
//
// [Lemma SPEC] (psi-spectrum, integer form) With M = (A^2+B^2)^k and
//   X_r = |x_r|, h_r = |H_r| (so X_r^2 + h_r^2 = M^2 for every rung r >= 1
//   and H_0 = M), rung r is POSITIVE iff 2*X_r^2 > M^2 (x-dominant; the
//   boundary 2*X_r^2 = M^2 never occurs). In X-order: f = X-h is strictly
//   increasing over ALL rungs; among POSITIVE rungs g = X+h and h are
//   strictly decreasing in X; among NEGATIVE rungs h is strictly decreasing
//   in X and h_n > X_n always.
// [Partner predictions] The H-config rung set {R : exists c != R with
//   f_c <= f_R and g_c <= g_R} equals: {R positive : exists negative c with
//   g_c <= g_R} union {R negative : exists c != R with f_c <= f_R}.
//   The V-config rung set {R : #{c != R : f_c >= f_R and g_c <= g_R} >= 2}
//   equals: {R positive : #{c != R : f_c >= f_R} >= 2} union
//           {R negative : #{c positive : f_c >= -f_R} >= 2}.
// [Lemma TOP3] P >= 3 ⟹ minV = 2*h_{p3} (p3 = 3rd-top positive rung in X)
//   and the 5-set {(X1,h1),(X1,-h1),(X2,h2),(X2,-h2),(X3,-h3)} has
//   D = max(g3 - f2, g2 - f3) < 2*h3 = minV, hence D < minV.
// [Lemma 2P] P = 2 and N >= 2 ⟹ minTT_H = 2*X_{n2} (n2 = 2nd-deepest
//   negative), no positive rung has a V-config, and if a V-config exists
//   then minV = 2*h_{n*} > minTT_H (n* = V-config negative with max X);
//   also D <= minTT_H (the H-type equality subset at n2 bounds D).
// [Lemma K3V] k = 3: P <= 2 always; a V-config exists iff
//   t in (1+sqrt2, 2+sqrt3) (exact: (A-B)^2 > 2*B^2 and A > 2*B and
//   (A-2B)^2 < 3*B^2), and then neg = {1}, pos = {2,3}, and NO rung has an
//   H-config (V-only).
// [Theorem WTT] With K2677 (PC1/EQ/RED, corollary k2) and K2646 (theorem
//   C3: k=3 failure iff t in (alpha,beta) with beta = sqrt(1+2*sqrt3/3) <
//   3/2 < 1+sqrt2): every failure of every k-ladder spot (rational t > 1,
//   all k >= 2) has an H-type D-winner, hence W = D = minTT and the TT
//   cluster is a simultaneous W/D winner. winner-is-TT unconditionally.
//
// Model machinery (cipow/rung_coords/model_points/WD_core/tt_ties/
// structure_spans/mags/vconfigs) is a semantics-preserving JS translation,
// VERBATIM in logic, of
// research/experiments/paircorner-1815z-20261219/scripts/paircorner_verify.py
// (itself verbatim from the K2672/K2666 kits, there validated against full
// C(n,5) enumeration and published anchors). The crosscheck mode
// re-validates this JS translation against full C(n,5) enumeration here.
// All arithmetic is exact BigInt; no floats in decision paths.
// Deterministic: fixed iteration order, index-tiebroken comparators.
//
// Modes: crosscheck | grid | vonly | failures | anchors
//   grid      k=2..24 x t=2..40 integers (897 spots), full structure checks
//   vonly     k=3 Farey sweep B<=40, 1 < t < 10 (V-only region predicate)
//   failures  the 518 census failures (K2672): recompute + RED certificates
//             + structure classification
//   crosscheck WD_core vs full C(n,5) enumeration + Pythagoras sanity
//   anchors   published W/D anchors
// Optional chunking for `failures`: run("failures", i, nch) processes the
// sparse spots of chunk i only (k=2 family always full); default = all.

function cipow(z, n) {
  let x = 1n, y = 0n;
  for (let i = 0; i < n; i++) {
    const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0];
    x = nx; y = ny;
  }
  return [x, y];
}

function rung_coords(k, A, B) {
  const am = [BigInt(A), -BigInt(B)], ap = [BigInt(A), BigInt(B)];
  const out = [];
  for (let r = 0; r <= k; r++) {
    if (r === 0) out.push([cipow([BigInt(A * A + B * B), 0n], k)[0], 0n]);
    else {
      const w1 = cipow(am, k + r), w2 = cipow(ap, k - r);
      out.push([w1[0] * w2[0] - w1[1] * w2[1], w1[0] * w2[1] + w1[1] * w2[0]]);
    }
  }
  return out;
}

function model_points(k, A, B) {
  const rc = rung_coords(k, A, B);
  const pts = [[0n, rc[0][0]], [0n, -rc[0][0]]];
  for (let r = 1; r <= k; r++) {
    const xr = rc[r][1], Hr = rc[r][0];
    for (const [sx, sy] of [[1, 1], [1, -1], [-1, 1], [-1, -1]])
      pts.push([BigInt(sx) * xr, BigInt(sy) * Hr]);
  }
  return pts;
}

function WD_core(X, Y) {
  const n = X.length;
  const U = X.map((x, i) => x - Y[i]), V = X.map((x, i) => x + Y[i]);
  function half(A, Bv) {
    const ia = [...Array(n).keys()].sort((a, b) => A[a] < A[b] ? -1 : A[a] > A[b] ? 1 : a - b);
    const ib = [...Array(n).keys()].sort((a, b) => Bv[a] < Bv[b] ? -1 : Bv[a] > Bv[b] ? 1 : a - b);
    let R = null, rp = null;
    for (let a1 = 0; a1 < n - 1; a1++) {
      const pa = ia[a1];
      for (let b1 = a1 + 1; b1 < n; b1++) {
        const pb = ia[b1];
        const span = A[pb] - A[pa];
        if (R !== null && span >= R) break;
        const lo = A[pa], hi = A[pb];
        const band = [];
        for (const p of ib) { if (A[p] >= lo && A[p] <= hi) band.push(p); }
        if (band.length < 5) continue;
        let bb = null;
        for (let w = 0; w + 4 < band.length; w++) {
          const vv = Bv[band[w + 4]] - Bv[band[w]];
          if (bb === null || vv < bb) { bb = vv; if (bb <= span) break; }
        }
        const cand = (bb !== null && bb <= span) ? span : bb;
        if (R === null || cand < R) { R = cand; rp = [pa, pb]; }
      }
    }
    return [R, rp];
  }
  const [W, wp] = half(X, Y);
  const [D, dp] = half(U, V);
  return [W, D, wp, dp];
}

function WD_full_subsets(X, Y) {
  const n = X.length;
  const U = X.map((x, i) => x - Y[i]), V = X.map((x, i) => x + Y[i]);
  let W = null, D = null;
  for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
    for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
      for (let e = d + 1; e < n; e++) {
        const s = [a, b, c, d, e];
        let xlo = X[a], xhi = xlo, ylo = Y[a], yhi = ylo;
        let ulo = U[a], uhi = ulo, vlo = V[a], vhi = vlo;
        for (const i of s) {
          const xi = X[i], yi = Y[i], ui = U[i], vi = V[i];
          if (xi < xlo) xlo = xi; else if (xi > xhi) xhi = xi;
          if (yi < ylo) ylo = yi; else if (yi > yhi) yhi = yi;
          if (ui < ulo) ulo = ui; else if (ui > uhi) uhi = ui;
          if (vi < vlo) vlo = vi; else if (vi > vhi) vhi = vi;
        }
        const w = (xhi - xlo > yhi - ylo) ? xhi - xlo : yhi - ylo;
        const dd = (uhi - ulo > vhi - vlo) ? uhi - ulo : vhi - vlo;
        if (W === null || w < W) W = w;
        if (D === null || dd < D) D = dd;
      }
  return [W, D];
}

function mags(rc) {
  const X = [], Hh = [], f = [], g = [];
  for (const [Hr, xr] of rc) {
    const ax = xr < 0n ? -xr : xr, ah = Hr < 0n ? -Hr : Hr;
    X.push(ax); Hh.push(ah); f.push(ax - ah); g.push(ax + ah);
  }
  return [X, Hh, f, g];
}

function tt_ties(k, A, B) {
  const rc = rung_coords(k, A, B);
  const [X, Hh] = mags(rc);
  const H0 = rc[0][0];
  const ties = [];
  for (let a = 1; a <= k; a++) for (let b = a + 1; b <= k; b++) {
    let rp, R, xp, hp, xR, hR;
    if (X[a] <= X[b]) { rp = a; R = b; xp = X[a]; hp = Hh[a]; xR = X[b]; hR = Hh[b]; }
    else { rp = b; R = a; xp = X[b]; hp = Hh[b]; xR = X[a]; hR = Hh[a]; }
    if (xR + hR >= xp + hp && 2n * xR + (hR < hp ? hR : hp) >= H0)
      ties.push([rp, R, 2n * xR]);
  }
  return ties;
}

function spans_WD(S) {
  const X = S.map(p => p[0]), Y = S.map(p => p[1]);
  const U = X.map((x, i) => x - Y[i]), V = X.map((x, i) => x + Y[i]);
  const mx = a => a.reduce((u, v) => v > u ? v : u);
  const mn = a => a.reduce((u, v) => v < u ? v : u);
  const xs = mx(X) - mn(X), ys = mx(Y) - mn(Y);
  const us = mx(U) - mn(U), vs = mx(V) - mn(V);
  return [(xs > ys ? xs : ys), (us > vs ? us : vs)];
}

function structure_spans(k, A, B, a, b) {
  const rc = rung_coords(k, A, B);
  const [X, Hh] = mags(rc);
  const H0 = rc[0][0];
  const xa = rc[a][1], ha = Hh[a], xb = rc[b][1], hb = Hh[b];
  const pts = [[0n, H0], [xa, ha], [-xa, ha], [xb, hb], [-xb, hb]];
  const Xp = pts.map(p => p[0]), Yp = pts.map(p => p[1]);
  const U = Xp.map((x, i) => x - Yp[i]), V = Xp.map((x, i) => x + Yp[i]);
  const mx = a => a.reduce((u, v) => v > u ? v : u);
  const mn = a => a.reduce((u, v) => v < u ? v : u);
  return [mx(Xp) - mn(Xp), mx(Yp) - mn(Yp), mx(U) - mn(U), mx(V) - mn(V)];
}

function vconfigs(k, rc) {
  const [X, Hh, f, g] = mags(rc);
  const out = [];
  for (let R = 1; R <= k; R++) {
    const partners = [];
    for (let c = 1; c <= k; c++)
      if (c !== R && f[c] >= f[R] && g[c] <= g[R]) partners.push(c);
    if (partners.length >= 2) out.push([R, partners, 2n * Hh[R]]);
  }
  return out;
}

// ---------------- spectrum classification + per-spot checks ----------------

function gcd(x, y) { while (y) { const t = x % y; x = y; y = t; } return x; }

function spot_checks(k, A, B) {
  // returns {issues: [...], data: {...}}; all checks exact BigInt
  const issues = [];
  const rc = rung_coords(k, A, B);
  const [X, Hh, f, g] = mags(rc);
  const H0 = rc[0][0];
  const M = BigInt(A * A + B * B) ** BigInt(k);
  const M2 = M * M;
  if (H0 !== M) issues.push("H0_neq_M");
  const pos = [], neg = [];
  for (let r = 1; r <= k; r++) {
    if (X[r] * X[r] + Hh[r] * Hh[r] !== M2) issues.push("pythag_r" + r);
    const l = 2n * X[r] * X[r];
    if (l > M2) pos.push(r); else if (l < M2) neg.push(r);
    else issues.push("boundary_r" + r);
  }
  const P = pos.length, N = neg.length;
  // X distinct across rungs; f strictly increasing in X-order (all rungs)
  const order = [...Array(k).keys()].map(i => i + 1)
    .sort((a, b) => X[a] < X[b] ? -1 : X[a] > X[b] ? 1 : a - b);
  for (let i = 0; i + 1 < k; i++) {
    const a = order[i], b = order[i + 1];
    if (X[a] === X[b]) issues.push("X_tie");
    if (!(f[a] < f[b])) issues.push("f_mono");
  }
  // within positives (X-ascending): g and h strictly decreasing
  const posAsc = pos.slice().sort((a, b) => X[a] < X[b] ? -1 : X[a] > X[b] ? 1 : a - b);
  for (let i = 0; i + 1 < posAsc.length; i++) {
    const a = posAsc[i], b = posAsc[i + 1];
    if (!(g[a] > g[b])) issues.push("pos_g_dec");
    if (!(Hh[a] > Hh[b])) issues.push("pos_h_dec");
  }
  // within negatives (X-ascending): h strictly decreasing; h > X
  const negAsc = neg.slice().sort((a, b) => X[a] < X[b] ? -1 : X[a] > X[b] ? 1 : a - b);
  for (let i = 0; i + 1 < negAsc.length; i++) {
    const a = negAsc[i], b = negAsc[i + 1];
    if (!(Hh[a] > Hh[b])) issues.push("neg_h_dec");
  }
  for (const n of neg) if (!(Hh[n] > X[n])) issues.push("neg_h_gt_X");
  // k=3: P <= 2 always
  if (k === 3 && P > 2) issues.push("k3_P_gt2");
  // H-config rungs (definition) vs prediction
  const Hcfg = [];
  for (let R = 1; R <= k; R++) {
    let ok = false;
    for (let c = 1; c <= k; c++)
      if (c !== R && f[c] <= f[R] && g[c] <= g[R]) { ok = true; break; }
    if (ok) Hcfg.push(R);
  }
  const Hpred = [];
  for (let R = 1; R <= k; R++) {
    let ok;
    if (pos.includes(R)) {
      ok = neg.some(c => g[c] <= g[R]);
    } else {
      ok = [...Array(k).keys()].some(i => { const c = i + 1; return c !== R && f[c] <= f[R]; });
    }
    if (ok) Hpred.push(R);
  }
  if (JSON.stringify(Hcfg) !== JSON.stringify(Hpred)) issues.push("Hpred_mismatch");
  // V-config rungs (definition) vs prediction
  const vcs = vconfigs(k, rc);
  const Vrungs = vcs.map(v => v[0]);
  const Vpred = [];
  for (let R = 1; R <= k; R++) {
    let cnt;
    if (pos.includes(R)) {
      cnt = [...Array(k).keys()].filter(i => { const c = i + 1; return c !== R && f[c] >= f[R]; }).length;
    } else {
      cnt = pos.filter(c => f[c] >= -f[R]).length;
    }
    if (cnt >= 2) Vpred.push(R);
  }
  if (JSON.stringify(Vrungs) !== JSON.stringify(Vpred)) issues.push("Vpred_mismatch");
  // ties / minTT / minTT_H / minV
  const ties = tt_ties(k, A, B);
  let minTT = null;
  for (const t of ties) if (minTT === null || t[2] < minTT) minTT = t[2];
  let minTT_H = null;
  for (const R of Hcfg) { const v = 2n * X[R]; if (minTT_H === null || v < minTT_H) minTT_H = v; }
  if ((minTT === null) !== (minTT_H === null)) issues.push("minTT_null_mismatch");
  if (minTT !== null && minTT !== minTT_H) issues.push("minTT_neq_minTT_H");
  let minV = null;
  for (const v of vcs) if (minV === null || v[2] < minV) minV = v[2];
  // case analysis
  let cs = "P" + P + "N" + N;
  const posDesc = pos.slice().sort((a, b) => X[a] > X[b] ? -1 : X[a] < X[b] ? 1 : a - b);
  const p1 = posDesc[0], p2 = posDesc[1], p3 = posDesc[2];
  const n_deep = negAsc[0], n2 = negAsc[1];
  let top3 = null, vex = null;
  if (P >= 3) {
    cs = "P3";
    if (minV === null || minV !== 2n * Hh[p3]) issues.push("minV_neq_2h_p3");
    if (!Vrungs.includes(p3)) issues.push("no_vcfg_p3");
    const T = [[X[p1], Hh[p1]], [X[p1], -Hh[p1]], [X[p2], Hh[p2]],
               [X[p2], -Hh[p2]], [X[p3], -Hh[p3]]];
    const [WT, DT] = spans_WD(T);
    const fm = g[p3] - f[p2] > g[p2] - f[p3] ? g[p3] - f[p2] : g[p2] - f[p3];
    if (DT !== fm) issues.push("top3_formula");
    if (!(DT < 2n * Hh[p3])) issues.push("top3_not_lt_minV");
    top3 = { p: [p1, p2, p3], D_T: String(DT), W_T: String(WT), formula: String(fm) };
    // D <= D(T) needs the global D; checked by caller via data
  } else if (P === 2) {
    if (N >= 2) {
      cs = "P2N2";
      if (minTT_H === null || minTT_H !== 2n * X[n2]) issues.push("minTT_H_neq_2X_n2");
      for (const R of Vrungs) if (pos.includes(R)) issues.push("P2_pos_vcfg");
      if (minV !== null) {
        let nstar = null;
        for (const R of Vrungs) if (nstar === null || X[R] > X[nstar]) nstar = R;
        if (minV !== 2n * Hh[nstar]) issues.push("minV_neq_2h_nstar");
        if (!(minV > minTT_H)) issues.push("minV_le_minTT_H");
      }
    } else if (N === 1) {
      cs = "P2N1";
      if (k !== 3) issues.push("P2N1_k_neq_3");
      if (vcs.length > 0) {
        cs = "Vonly";
        if (Hcfg.length !== 0) issues.push("vonly_has_Hcfg");
        if (!((A - B) * (A - B) > 2 * B * B && A > 2 * B &&
              (A - 2 * B) * (A - 2 * B) < 3 * B * B)) issues.push("vonly_region");
        if (neg[0] !== 1 || pos[0] !== 2 || pos[1] !== 3) issues.push("vonly_rung_pattern");
        // V-EXCL construction (V-only region): T2 = pair@p1 + pair@p2 +
        // (X_n, -h_n) has D = max(g_n - f_p2, g_p2 + |f_n|) < 2*h_n = minV.
        const nn = neg[0], q1 = posDesc[0], q2 = posDesc[1];
        const T2 = [[X[q1], Hh[q1]], [X[q1], -Hh[q1]], [X[q2], Hh[q2]],
                    [X[q2], -Hh[q2]], [X[nn], -Hh[nn]]];
        const [W2, D2] = spans_WD(T2);
        const fm2 = (g[nn] - f[q2] > g[q2] - f[nn]) ? (g[nn] - f[q2]) : (g[q2] - f[nn]);
        if (D2 !== fm2) issues.push("vex_formula");
        if (!(D2 < 2n * Hh[nn])) issues.push("vex_not_lt_minV");
        vex = { n: nn, p: [q1, q2], D_T2: String(D2), W_T2: String(W2), formula: String(fm2) };
      }
    } else {
      cs = "k2";
      if (k !== 2) issues.push("P2N0_k_neq_2");
      if (vcs.length !== 0) issues.push("k2_vcfg");
    }
  } else {
    cs = "P1";
    if (vcs.length !== 0) issues.push("P1_vcfg");
  }
  // global W/D
  const pts = model_points(k, A, B);
  const [W, D, wp, dp] = WD_core(pts.map(p => p[0]), pts.map(p => p[1]));
  const fail = (W === D);
  if (top3 !== null && D > BigInt(top3.D_T)) issues.push("D_gt_top3");
  if (vex !== null && D > BigInt(vex.D_T2)) issues.push("D_gt_vexT2");
  if (cs === "P2N2" && minTT_H !== null && D > minTT_H) issues.push("D_gt_minTT_H");
  // failure structure
  let red_ok = null;
  if (fail) {
    if (minTT === null || minTT !== W) issues.push("fail_minTT_neq_W");
    const win_ties = ties.filter(t => t[2] === W);
    if (win_ties.length === 0) issues.push("fail_no_win_tie");
    if (minV !== null && !(minV > W)) issues.push("fail_minV_le_W");
    red_ok = true;
    for (const [a, b] of win_ties.map(t => [t[0], t[1]])) {
      const [xs, ys, us, vs] = structure_spans(k, A, B, a, b);
      const W_S = xs > ys ? xs : ys, D_S = us > vs ? us : vs;
      if (W_S !== W || D_S !== D) { red_ok = false; issues.push("red_cert"); }
    }
  }
  return {
    issues: issues,
    data: {
      k: k, A: A, B: B, P: P, N: N, case: cs,
      W: String(W), D: String(D), fail: fail,
      n_ties: ties.length, n_vcfg: vcs.length, n_Hcfg: Hcfg.length,
      minTT: minTT === null ? null : String(minTT),
      minV: minV === null ? null : String(minV),
      minV_gt_D: minV === null ? null : (minV > D),
      red_ok: red_ok, top3: top3, vex: vex
    }
  };
}

// ---------------- modes ----------------

function mode_crosscheck() {
  const out = { mode: "crosscheck", pairs: [], pythag_spots: 0, all_ok: true };
  const spots = [];
  for (let k = 2; k <= 7; k++) for (let t = 2; t <= 6; t++) spots.push([k, t, 1]);
  for (let t = 2; t <= 4; t++) spots.push([8, t, 1]);
  for (const [k, A, B] of [[2, 5, 2], [2, 7, 3], [3, 5, 2], [3, 7, 3], [3, 10, 7],
                           [4, 5, 2], [4, 8, 3], [4, 7, 3], [5, 7, 3], [6, 5, 2],
                           [6, 7, 3], [8, 5, 2]])
    spots.push([k, A, B]);
  for (const [k, A, B] of spots) {
    const pts = model_points(k, A, B);
    const X = pts.map(p => p[0]), Y = pts.map(p => p[1]);
    const [Wc, Dc] = WD_core(X, Y);
    const [Wf, Df] = WD_full_subsets(X, Y);
    const ok = (Wc === Wf && Dc === Df);
    out.pairs.push({ k: k, t: (B === 1 ? String(A) : A + "/" + B),
      W_ep: String(Wc), D_ep: String(Dc), W_full: String(Wf), D_full: String(Df), ok: ok });
    if (!ok) out.all_ok = false;
  }
  // Pythagoras / H0=M sanity over k=2..12 x t=2..40
  for (let k = 2; k <= 12; k++) for (let t = 2; t <= 40; t++) {
    const rc = rung_coords(k, t, 1);
    const [X, Hh] = mags(rc);
    const M = BigInt(t * t + 1) ** BigInt(k);
    if (rc[0][0] !== M) { out.all_ok = false; out.pythag_spots = -1; }
    for (let r = 1; r <= k; r++)
      if (X[r] * X[r] + Hh[r] * Hh[r] !== M * M) { out.all_ok = false; out.pythag_spots = -1; }
    out.pythag_spots++;
  }
  return out;
}

function mode_grid(klo, khi) {
  const out = { mode: "grid", k_range: [klo, khi], t_range: [2, 40], n_spots: 0,
    all_ok: true, n_fail: 0, failures: [], near_miss: [], k3_vonly: [],
    case_counts: {}, minV_gt_D_spots: 0, spots_with_vcfg: 0, issue_samples: [] };
  for (let k = klo; k <= khi; k++) for (let t = 2; t <= 40; t++) {
    const r = spot_checks(k, t, 1);
    const d = r.data;
    out.n_spots++;
    out.case_counts[d.case] = (out.case_counts[d.case] || 0) + 1;
    if (d.n_vcfg > 0) {
      out.spots_with_vcfg++;
      if (d.minV_gt_D) out.minV_gt_D_spots++;
      else { out.all_ok = false; out.issue_samples.push({ k: k, t: t, why: "minV_le_D" }); }
    }
    if (d.fail) {
      out.n_fail++;
      out.failures.push({ k: k, t: t, W: d.W, D: d.D, minTT: d.minTT,
        minV: d.minV, tt_winner: (d.minTT === d.W), red_ok: d.red_ok, case: d.case });
      if (!(d.minTT === d.W) || d.red_ok !== true) out.all_ok = false;
    }
    if (d.n_vcfg > 0 && d.minV !== null && d.D !== "0") {
      const ratio = Number(BigInt(d.minV)) / Number(BigInt(d.D));
      if (ratio < 1.01) out.near_miss.push({ k: k, t: t, minV: d.minV, D: d.D,
        ratio_approx: ratio, case: d.case });
    }
    if (d.case === "Vonly") out.k3_vonly.push({ k: k, t: t, W: d.W, D: d.D,
      minV: d.minV, fail: d.fail });
    if (r.issues.length > 0) {
      out.all_ok = false;
      out.issue_samples.push({ k: k, t: t, why: r.issues });
    }
  }
  return out;
}

function mode_vonly() {
  const out = { mode: "vonly", k: 3, B_max: 40, t_range: "(1,10)", n_points: 0,
    all_ok: true, region_points: 0, region_vonly_ok: 0, region_fail: 0,
    region_minV_gt_D_ok: 0, outside_vcfg: 0, outside_points: 0, failures: [],
    fail_in_region: [], P_gt2: 0, issue_points: 0, issue_samples: [] };
  for (let B = 1; B <= 40; B++) for (let A = B + 1; A < 10 * B; A++) {
    if (gcd(A, B) !== 1) continue;
    out.n_points++;
    const region = ((A - B) * (A - B) > 2 * B * B && A > 2 * B &&
                    (A - 2 * B) * (A - 2 * B) < 3 * B * B);
    const r = spot_checks(3, A, B);
    const d = r.data;
    if (d.P > 2) out.P_gt2++;
    if (region) {
      out.region_points++;
      if (d.case === "Vonly" && d.fail === false && d.minV_gt_D === true) {
        out.region_vonly_ok++; out.region_minV_gt_D_ok++;
      } else {
        out.all_ok = false;
        out.fail_in_region.push({ A: A, B: B, case: d.case, fail: d.fail,
          minV_gt_D: d.minV_gt_D, issues: r.issues });
      }
      if (d.fail) out.region_fail++;
    } else {
      out.outside_points++;
      if (d.n_vcfg > 0) { out.outside_vcfg++; out.all_ok = false; }
    }
    if (d.fail) out.failures.push({ A: A, B: B, W: d.W, D: d.D, minTT: d.minTT,
      case: d.case, red_ok: d.red_ok, region: region });
    if (r.issues.length > 0) {
      out.all_ok = false; out.issue_points++;
      if (out.issue_samples.length < 20)
        out.issue_samples.push({ A: A, B: B, issues: r.issues });
    }
  }
  return out;
}

function mode_failures(chunkIdx, nChunks) {
  const k2 = [];
  for (let t = 5; t <= 500; t++) k2.push([2, t]);
  const sparse = [[10, 2], [10, 3], [44, 3], [7, 4], [19, 4], [16, 5], [10, 6],
    [38, 6], [22, 7], [13, 8], [38, 12], [21, 13], [44, 14], [24, 15],
    [50, 16], [60, 19], [32, 20], [35, 22], [43, 27], [46, 29], [54, 34],
    [57, 36]];
  const out = { mode: "failures", chunk: [chunkIdx, nChunks],
    n_input_k2: k2.length, n_input_sparse: sparse.length,
    k2_family: null, sparse_records: [], all_ok: true };
  // k=2 family (n=10, cheap): aggregate
  const k2recs = [];
  for (const [k, t] of k2) {
    const r = spot_checks(k, t, 1);
    if (r.issues.length > 0) { out.all_ok = false; out.sparse_records.push({ k: k, t: t, issues: r.issues }); }
    k2recs.push(r.data);
  }
  const k2fail = k2recs.filter(d => d.fail);
  const k2cases = {}; for (const d of k2recs) k2cases[d.case] = (k2cases[d.case] || 0) + 1;
  out.k2_family = {
    n: k2recs.length, all_fail: k2fail.length === k2recs.length,
    all_tt_winner: k2fail.every(d => d.minTT === d.W),
    all_red_ok: k2fail.every(d => d.red_ok === true),
    any_vcfg: k2recs.some(d => d.n_vcfg > 0),
    case_counts: k2cases,
    samples: [k2recs[0], k2recs[Math.floor(k2recs.length / 2)], k2recs[k2recs.length - 1]]
  };
  if (!(out.k2_family.all_fail && out.k2_family.all_tt_winner &&
        out.k2_family.all_red_ok && !out.k2_family.any_vcfg)) out.all_ok = false;
  // sparse (heavy): chunk
  for (let i = 0; i < sparse.length; i++) {
    if (nChunks > 1 && i % nChunks !== chunkIdx) continue;
    const [k, t] = sparse[i];
    const r = spot_checks(k, t, 1);
    const d = r.data;
    const rec = { k: k, t: t, W: d.W, D: d.D, fail: d.fail, case: d.case,
      P: d.P, N: d.N, n_ties: d.n_ties, n_vcfg: d.n_vcfg,
      minTT: d.minTT, minV: d.minV, minV_gt_D: d.minV_gt_D,
      tt_winner: d.fail ? (d.minTT === d.W) : null, red_ok: d.red_ok,
      top3: d.top3, issues: r.issues };
    out.sparse_records.push(rec);
    if (!d.fail || !(d.minTT === d.W) || d.red_ok !== true || r.issues.length > 0)
      out.all_ok = false;
  }
  return out;
}

function mode_anchors() {
  const out = { mode: "anchors", anchors: [], all_ok: true };
  const anchors = [
    [7, 4, 1, 233186704n, 233186704n, "k7 anchor p=17 t=4 (K2658)"],
    [8, 5, 2, 193943762880n, 193943762880n, "k8 anchor p=29 t=5/2 (K2660)"],
    [9, 16, 3, 2493425324926650616128n, 2493425324926650616128n, "k9 anchor t=16/3 (K2663)"],
    [10, 2, 1, 4031000n, 4031000n, "k10 t=2 (K2666)"],
    [10, 3, 1, 3024863232n, 3024863232n, "k10 t=3 (K2666)"],
    [10, 6, 1, 1616783875873848n, 1616783875873848n, "k10 t=6 (K2666)"],
    [2, 5, 1, 960n, 960n, "k2 t=5 (K2671 family start; TT cluster value)"],
    [3, 10, 7, 4255440n, 4255440n, "k3 t=10/7 claim anchor (C3 window, H-type)"]
  ];
  for (const [k, A, B, Wpub, Dpub, note] of anchors) {
    const pts = model_points(k, A, B);
    const [W, D] = WD_core(pts.map(p => p[0]), pts.map(p => p[1]));
    const ok = (W === Wpub && D === Dpub);
    out.anchors.push({ k: k, t: (B === 1 ? String(A) : A + "/" + B),
      W: String(W), D: String(D), published_W: String(Wpub), published_D: String(Dpub),
      ok: ok, note: note });
    if (!ok) out.all_ok = false;
  }
  return out;
}

function run(mode, a, b) {
  let res;
  if (mode === "crosscheck") res = mode_crosscheck();
  else if (mode === "grid") res = mode_grid(a === undefined ? 2 : a, b === undefined ? 24 : b);
  else if (mode === "vonly") res = mode_vonly();
  else if (mode === "failures") res = mode_failures(a === undefined ? 0 : a, b === undefined ? 1 : b);
  else if (mode === "anchors") res = mode_anchors();
  else throw new Error("usage: wtt_verify.js {crosscheck|grid|vonly|failures|anchors} [args]");
  return JSON.stringify(res, null, 1);
}

if (typeof process !== "undefined" && process.argv && process.argv[2]) {
  console.log(run(process.argv[2],
    process.argv[3] === undefined ? undefined : parseInt(process.argv[3]),
    process.argv[4] === undefined ? undefined : parseInt(process.argv[4])));
}
