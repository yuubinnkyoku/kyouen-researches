'use strict';
// xcheck52.js — independent cross-check of prescan52.js on 2 spots per window.
// Different enumeration structure: recursive combination generation + box5() from
// model.js (no incremental min/max), full value-multiset comparison (BigInt).
const { model_points, box5 } = require('./model.js');
const K = 26;
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (y - x));
    names.push('g' + (2 * r)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function enumerate(pts) {
  const n = pts.length;
  const counts = new Map();
  const idx = [];
  function rec(start, depth) {
    if (depth === 5) {
      const b = box5(pts, idx);
      counts.set(b, (counts.get(b) || 0) + 1);
      return;
    }
    for (let i = start; i < n; i++) { idx.push(i); rec(i + 1, depth + 1); idx.pop(); }
  }
  rec(0, 0);
  return counts;
}
function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const cases = [
    { w: "epminus", A: 575, B: 18, boxq0: { i: 1, j: 51, si: 1, sj: 1 }, min: { i: 50, j: 46, si: 1, sj: -1 } },
    { w: "epminus", A: 191, B: 6, boxq0: { i: 1, j: 51, si: 1, sj: 1 }, min: { i: 50, j: 46, si: 1, sj: -1 } },
    { w: "epplus", A: 633, B: 20, boxq0: { i: 50, j: 51, si: 1, sj: 1 }, min: { i: 47, j: 51, si: 1, sj: -1 } },
    { w: "epplus", A: 95, B: 3, boxq0: { i: 50, j: 51, si: 1, sj: 1 }, min: { i: 47, j: 51, si: 1, sj: -1 } },
  ];
  const win = {
    epminus: [cot(pi / 100), cot(pi / 101)],
    epplus: [cot(pi / 99), cot(pi / 100)],
  };
  const out = { script: 'xcheck52.js', cases: [], allOK: true };
  for (const c of cases) {
    const t = c.A / c.B;
    const inWin = t > win[c.w][0] && t < win[c.w][1];
    const pts = model_points(K, c.A, c.B);
    const at = atoms(c.A, c.B);
    const boxq0 = at.vals[c.boxq0.i] * BigInt(c.boxq0.si) + at.vals[c.boxq0.j] * BigInt(c.boxq0.sj);
    const minFormula = at.vals[c.min.i] * BigInt(c.min.si) + at.vals[c.min.j] * BigInt(c.min.sj);
    const counts = enumerate(pts);
    let q0count = 0, below = 0, minVal = null, minCount = 0;
    for (const [v, cnt] of counts) {
      if (v === boxq0) q0count = cnt;
      else if (v < boxq0) below++;
      if (minVal === null || v < minVal) { minVal = v; minCount = cnt; }
    }
    const res = {
      window: c.w, A: c.A, B: c.B, t, inWindow: inWin,
      distinctValues: counts.size, q0count, belowDistinct: below, rank: below + 1,
      minVal: minVal.toString(), minCount, minEqFormula: minVal === minFormula,
      totalSubsets: [...counts.values()].reduce((s, x) => s + x, 0),
    };
    res.subsetsOK = res.totalSubsets === 101340876;
    if (!inWin || !res.subsetsOK) out.allOK = false;
    out.cases.push(res);
    console.error(JSON.stringify(res));
  }
  const fs = require('fs');
  const pre = JSON.parse(fs.readFileSync('outputs/prescan52.json', 'utf8'));
  for (const res of out.cases) {
    const w = pre.windows[res.window];
    const p = w.perSpot.find(s => s.A === res.A && s.B === res.B);
    if (!p) { out.allOK = false; res.match = 'spot-not-found'; continue; }
    const ok = p.distinctValues === res.distinctValues && p.q0count === res.q0count &&
      p.belowDistinct === res.belowDistinct && p.rank === res.rank &&
      p.minVal === res.minVal && p.minCount === res.minCount && p.minEqFormula === res.minEqFormula;
    res.match = ok ? 'exact' : 'MISMATCH';
    if (!ok) out.allOK = false;
  }
  console.log(JSON.stringify(out));
}
main();
