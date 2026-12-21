// model.js — verbatim from research/experiments/k11-anchor-0830z-20261220/model.js
// (itself verbatim from s12-prescan-0720z / fourth-2355z / q0-general-2150z / winner-is-tt-1845z / paircorner-1815z).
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

module.exports = { cipow, rung_coords, model_points, box5 };
