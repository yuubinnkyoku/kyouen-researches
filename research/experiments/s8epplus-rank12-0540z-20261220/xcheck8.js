// xcheck8.js — r12cert.js の全条件の独立 float 検証 (s=8, ep+ 窓 (π/16, π/15])
// 手法: 22 点の (u,v) 座標から box を直接計算し、13 gap 条件 + 12 区別不等式
//       + 主張 (box < boxq0 ⟹ box ∈ 11値) + h' < 0 を全集合でチェック。
// grid 2^17 点 + 150 spot (B≤40, A≤400)。viol=0 で PASS。
// これは認証ではない (float) — r12cert.js の BigInt 区間認証に対する独立 sanity check。
'use strict';
const NPTS = 22;
const SETS = [];
for (let a = 0; a < 18; a++) for (let b = a + 1; b < 19; b++)
  for (let c = b + 1; c < 20; c++) for (let d = c + 1; d < 21; d++)
    for (let e = d + 1; e < 22; e++) SETS.push([a, b, c, d, e]);
const PU = new Float64Array(NPTS), PV = new Float64Array(NPTS);
function setPoints(phi) {
  const f = [], g = [];
  for (let j = 0; j < 5; j++) {
    const a = 2 * (j + 1) * phi;
    f[j] = Math.sin(a) - Math.cos(a); g[j] = Math.sin(a) + Math.cos(a);
  }
  PU[0] = -1; PV[0] = 1; PU[1] = 1; PV[1] = -1;
  for (let r = 1; r <= 5; r++) {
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
  const f10 = s(10) - c(10), g10 = s(10) + c(10);
  return {
    D: g6 - g10, minV: f10 - g10, F4: f8 - f4, far: g6 - f4, near: f10 - f4,
    mv2: g4 - f4, apex2: f4 + g4, cross: g8 - f2, crossF: f8 - f2,
    cf2: f6 + 1, X: g2 + g10, boxq0: f10 + g10,
  };
}
// 13 gap 条件: (∃R: box≥R) ∨ (∃L: box≤L)
const CONDS = [
  ['A0', ['D'], []],
  ['A1', ['minV'], ['D']],
  ['A2', ['F4'], ['minV']],
  ['A3', ['far'], ['F4']],
  ['A4', ['near'], ['far']],
  ['A5', ['mv2'], ['near']],
  ['S1', ['apex2', 'cross'], ['mv2']],
  ['S2', ['cross', 'crossF'], ['apex2']],
  ['S3', ['apex2', 'crossF'], ['cross']],
  ['S4', ['crossF'], ['apex2', 'cross']],
  ['A9', ['cf2'], ['crossF']],
  ['A10', ['X'], ['cf2']],
  ['A11', ['boxq0'], ['X']],
];
const PAIRS = [
  ['minVgtD', 'minV', 'D'], ['F4gtminV', 'F4', 'minV'], ['fargtF4', 'far', 'F4'],
  ['neargtfar', 'near', 'far'], ['mv2gtnear', 'mv2', 'near'], ['apex2gtmv2', 'apex2', 'mv2'],
  ['crossgtmv2', 'cross', 'mv2'], ['crossFgtapex2', 'crossF', 'apex2'], ['crossFgtcross', 'crossF', 'cross'],
  ['cf2gtcrossF', 'cf2', 'crossF'], ['Xgtcf2', 'X', 'cf2'], ['boxq0gtX', 'boxq0', 'X'],
];
const PHI0 = Math.PI / 16, R = Math.PI / 15;
let viol = 0; const detail = [];
function check(phi, tag) {
  setPoints(phi);
  const bv = bnds(phi);
  for (const [nm, b1, b2] of PAIRS) if (!(bv[b1] > bv[b2])) { viol++; if (detail.length < 40) detail.push([tag, 'dist', nm, phi]); }
  // h' < 0 (数値微分)
  const h1 = bv.cross - bv.apex2;
  const bv2 = bnds(phi + 1e-10);
  const dh = ((bv2.cross - bv2.apex2) - h1) / 1e-10;
  if (dh >= 0) { viol++; if (detail.length < 40) detail.push([tag, "h'", dh, phi]); }
  const eps = 1e-9;
  for (const idx of SETS) {
    let ulo = PU[idx[0]], uhi = PU[idx[0]], vlo = PV[idx[0]], vhi = PV[idx[0]];
    for (let j = 1; j < 5; j++) {
      const u = PU[idx[j]], v = PV[idx[j]];
      if (u < ulo) ulo = u; if (u > uhi) uhi = u;
      if (v < vlo) vlo = v; if (v > vhi) vhi = v;
    }
    const box = (uhi - ulo) > (vhi - vlo) ? (uhi - ulo) : (vhi - vlo);
    for (const [nm, Rs, Ls] of CONDS) {
      let ok = false;
      for (const rn of Rs) if (box >= bv[rn] - eps) { ok = true; break; }
      if (!ok) for (const ln of Ls) if (box <= bv[ln] + eps) { ok = true; break; }
      if (!ok) { viol++; if (detail.length < 40) detail.push([tag, nm, idx.join(','), phi, box]); }
    }
    // 主張: box < boxq0 ⟹ box は 11 値のいずれか (±eps)
    if (box < bv.boxq0 - eps) {
      let m = Infinity;
      for (const nm of ['D', 'minV', 'F4', 'far', 'near', 'mv2', 'apex2', 'cross', 'crossF', 'cf2', 'X'])
        m = Math.min(m, Math.abs(box - bv[nm]));
      if (m > eps) { viol++; if (detail.length < 40) detail.push([tag, 'CLAIM11', idx.join(','), phi, box, m]); }
    }
  }
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const NP = 1 << 17;
for (let i = 1; i <= NP; i++) {
  check(PHI0 + (R - PHI0) * i / NP, 'g');
  if (viol > 100) break;
}
let spotCount = 0;
outer: for (let b = 1; b <= 40; b++) for (let A = b + 1; A <= 400; A++) {
  if (gcd(A, b) !== 1) continue;
  const phi = Math.atan(b / A);
  if (!(phi > PHI0 && phi <= R)) continue;
  if (Math.cos(8 * phi) >= 0) continue;
  spotCount++;
  check(phi, 's(' + A + ',' + b + ')');
  if (viol > 100) break outer;
}
console.log(JSON.stringify({ viol, grid: NP, spotCount, detail: detail.slice(0, 20), PASS: viol === 0 }));
