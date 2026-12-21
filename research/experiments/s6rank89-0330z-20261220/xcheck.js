// prescan3.js — 修正版 gap 条件 A0..A8 + 区別不等式の float 全数チェック
// A0: box ≥ f8f4 ∀S
// A1: box ≤ f8f4 ∨ box ≥ minV      A2: box ≤ minV ∨ box ≥ X
// A3: box ≤ X ∨ box ≥ apex2         A4: box ≤ apex2 ∨ box ≥ near
// A5: box ≤ near ∨ box ≥ sr1        A6: box ≤ sr1 ∨ box ≥ far
// A7: box ≤ far ∨ box ≥ crossF ∨ box ≥ boxq0
// A8: box ≤ crossF ∨ box ≥ boxq0
'use strict';
const NPTS = 18;
const SETS = [];
for (let a = 0; a < 14; a++) for (let b = a + 1; b < 15; b++)
  for (let c = b + 1; c < 16; c++) for (let d = c + 1; d < 17; d++)
    for (let e = d + 1; e < 18; e++) SETS.push([a, b, c, d, e]);
const PU = new Float64Array(NPTS), PV = new Float64Array(NPTS);
function setPoints(phi) {
  const f = [], g = [];
  for (let j = 0; j < 4; j++) {
    const a = 2 * (j + 1) * phi;
    f[j] = Math.sin(a) - Math.cos(a); g[j] = Math.sin(a) + Math.cos(a);
  }
  PU[0] = -1; PV[0] = 1; PU[1] = 1; PV[1] = -1;
  for (let r = 1; r <= 4; r++) {
    const j = r - 1, base = 2 + 4 * (r - 1);
    PU[base] = -g[j]; PV[base] = -f[j];
    PU[base + 1] = -f[j]; PV[base + 1] = -g[j];
    PU[base + 2] = f[j]; PV[base + 2] = g[j];
    PU[base + 3] = g[j]; PV[base + 3] = f[j];
  }
}
function bnds(phi) {
  const s = a => Math.sin(a * phi), c = a => Math.cos(a * phi);
  const f2 = s(2) - c(2), g2 = s(2) + c(2), f4 = s(4) - c(4), g4 = s(4) + c(4);
  const f6 = s(6) - c(6), g6 = s(6) + c(6), f8 = s(8) - c(8), g8 = s(8) + c(8);
  return {
    f8f4: f8 - f4, minV: g4 - f4, X: g6 - f2, apex2: f4 + g4,
    near: f8 - f2, sr1: g2 - f2, far: g4 - f2, crossF: f6 + 1, boxq0: g8 + g2,
  };
}
function main() {
  const L = Math.PI / 13, R0 = Math.PI / 12;
  const nG = 3000;
  const A = ['A0', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8'];
  const viol = new Array(9).fill(0), marg = new Array(9).fill(Infinity), margPhi = new Array(9).fill(0);
  const dist = ['minVgtf8f4', 'XgtminV', 'apex2gtX', 'neargtapex2', 'sr1gtnear', 'fargtsr1', 'crossFgtfar', 'boxq0gtfar', 'crossFminusBoxq0mono'];
  const dmin = new Array(dist.length).fill(Infinity), dphi = new Array(dist.length).fill(0);
  for (let i = 0; i < nG; i++) {
    const phi = L + (R0 - L) * (i + 0.5) / nG;
    setPoints(phi);
    const B = bnds(phi);
    const ds = [
      B.minV - B.f8f4, B.X - B.minV, B.apex2 - B.X, B.near - B.apex2,
      B.sr1 - B.near, B.far - B.sr1, B.crossF - B.far, B.boxq0 - B.far,
      6 * (s => Math.sin(s) + Math.cos(s))(6 * phi) + 8 * (Math.sin(8 * phi) - Math.cos(8 * phi)) + 2 * (Math.sin(2 * phi) - Math.cos(2 * phi)),
    ];
    for (let j = 0; j < ds.length; j++) if (ds[j] < dmin[j]) { dmin[j] = ds[j]; dphi[j] = phi; }
    for (const idx of SETS) {
      let ulo = PU[idx[0]], uhi = PU[idx[0]], vlo = PV[idx[0]], vhi = PV[idx[0]];
      for (let j = 1; j < 5; j++) {
        const k = idx[j];
        if (PU[k] < ulo) ulo = PU[k]; if (PU[k] > uhi) uhi = PU[k];
        if (PV[k] < vlo) vlo = PV[k]; if (PV[k] > vhi) vhi = PV[k];
      }
      const box = Math.max(uhi - ulo, vhi - vlo);
      const m = [
        box - B.f8f4, // A0 (GE only)
        Math.max(B.f8f4 - box, box - B.minV), // A1
        Math.max(B.minV - box, box - B.X),
        Math.max(B.X - box, box - B.apex2),
        Math.max(B.apex2 - box, box - B.near),
        Math.max(B.near - box, box - B.sr1),
        Math.max(B.sr1 - box, box - B.far),
        Math.max(B.far - box, box - B.crossF, box - B.boxq0), // A7
        Math.max(B.crossF - box, box - B.boxq0), // A8
      ];
      for (let ci = 0; ci < 9; ci++) {
        if (m[ci] < 0) viol[ci]++;
        if (m[ci] < marg[ci]) { marg[ci] = m[ci]; margPhi[ci] = phi; }
      }
    }
  }
  console.log(JSON.stringify({
    A: A.map((a, i) => ({ cond: a, viol: viol[i], minMargin: marg[i], phi: margPhi[i] })),
    dist: dist.map((d, i) => ({ name: d, min: dmin[i], phi: dphi[i] })),
  }, null, 1));
}
main();
