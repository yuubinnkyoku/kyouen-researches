// model.js — verbatim model machinery from
// research/experiments/winner-is-tt-1845z-20261219/scripts/wtt_verify.js
// (itself a semantics-preserving translation of paircorner-1815z paircorner_verify.py).
// All arithmetic exact BigInt.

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

// box (max(uspan, vspan)) of an explicit 5-set of model point indices
function box5(pts, idx) {
  const U = [], V = [];
  for (const i of idx) { U.push(pts[i][0] - pts[i][1]); V.push(pts[i][0] + pts[i][1]); }
  let ulo = U[0], uhi = U[0], vlo = V[0], vhi = V[0];
  for (let j = 1; j < 5; j++) {
    if (U[j] < ulo) ulo = U[j]; if (U[j] > uhi) uhi = U[j];
    if (V[j] < vlo) vlo = V[j]; if (V[j] > vhi) vhi = V[j];
  }
  const us = uhi - ulo, vs = vhi - vlo;
  return us > vs ? us : vs;
}

module.exports = { cipow, rung_coords, model_points, WD_core, WD_full_subsets, mags, box5 };
