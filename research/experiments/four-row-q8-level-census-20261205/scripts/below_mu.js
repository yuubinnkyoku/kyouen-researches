// below_mu.js — geometry-direct enumeration of the below-mu level cells for
// the q=8 census on 4 x m boards, m = 8,9,10.
//
// These are the levels Sigma = 4m - |E| below the minimal level mu(m) of a
// maximal safe configuration.  They are zero by definition of mu; the point of
// this script is to confirm them machine-checkably from the geometry alone
// (from-scratch catalog + definition-direct safety/maximality), removing the
// reliance on the K1657 dfs and the hand proofs for these cells.
//
// Elementary injection bound (single-deficient-row restriction):
//   A "full" row has exactly m-7 empty cells (7 stones) — its empties are
//   row-blocked and need no serving circle.  A deficient row has kDef >= m-6
//   empties; each of its empties x requires a serving circle C with
//   |C cap E| = 1, and such a circle serves exactly ONE empty (its unique
//   empty is x), so the kDef empties need kDef DISTINCT circles.  With only
//   m-3 circles in total, kDef <= m-3.  Hence
//       |E| = kDef + 3(m-7) <= (m-3) + 3(m-7) = 4m - 24,
//   and for a fixed |E| > 3(m-7) the deficient-row profile is unique:
//   one deficient row with kDef = |E| - 3(m-7) empties.  Profiles with two
//   or more deficient rows violate the bound (sum of their empties would
//   exceed m-3) and are additionally killed by the per-cell candidate filter
//   (two empties can never share a candidate circle, since a circle with
//   |C cap E| = 1 contains exactly one of them).
//
// Cells covered (all expected 0):
//   m=8 : |E| = 8  (kDef=5)  [extra cross-check; already raw-enumerated 0]
//   m=9 : |E| = 11 (kDef=5), |E| = 12 (kDef=6)
//   m=10: |E| = 14 (kDef=5), |E| = 15 (kDef=6), |E| = 16 (kDef=7)
//
// Method: kill-prune DFS exactly as in census_q8.js censusM10E13, generalized
// to (m, kDef, kFull=m-7):
//   * enumerate deficient-row empty sets E_d (d = 0..3);
//   * candidate filter: each x in E_d needs a catalog circle C with
//     C cap E_d = {x} (else C has another deficient-row empty and cannot
//     serve x);
//   * DFS over the 3 remaining rows' full empty sets (C(m, m-7) each),
//     killing candidates when a full-row empty lands on their circle;
//   * leaf: every deficient empty must still have a live candidate
//     (maximality) and every catalog circle must contain an empty
//     (safety: no circle with 8 stones).
//
// Output: output/below_mu_zeros.json; stdout summary.

"use strict";
const fs = require("fs");

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// ---------------- from-scratch catalog (identical to census_q8.js) ----------------
function buildCatalog(m) {
  const pts = [];
  for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) pts.push([y, x]);
  const n = pts.length;
  const map = new Map();
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++)
      for (let k = j + 1; k < n; k++) {
        const [y1, x1] = pts[i], [y2, x2] = pts[j], [y3, x3] = pts[k];
        const a11 = x2 - x1, a12 = y2 - y1, a21 = x3 - x1, a22 = y3 - y1;
        const det = a11 * a22 - a12 * a21;
        if (det === 0) continue;
        const B1 = -(x2 * x2 - x1 * x1 + y2 * y2 - y1 * y1);
        const B2 = -(x3 * x3 - x1 * x1 + y3 * y3 - y1 * y1);
        const un = B1 * a22 - B2 * a12;
        const vn = a11 * B2 - a21 * B1;
        const dn = det;
        const wn = -dn * (x1 * x1 + y1 * y1) - un * x1 - vn * y1;
        let g = gcd(gcd(Math.abs(un), Math.abs(vn)), Math.abs(wn));
        g = gcd(g, Math.abs(dn));
        if (g === 0) g = 1;
        let U = un / g, V = vn / g, W = wn / g, D = dn / g;
        if (D < 0) { U = -U; V = -V; W = -W; D = -D; }
        map.set(D + "," + U + "," + V + "," + W, 0);
      }
  const circles = [];
  for (const key of map.keys()) {
    const [D, U, V, W] = key.split(",").map(Number);
    const set = [];
    for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++)
      if (D * (x * x + y * y) + U * x + V * y + W === 0) set.push(y * m + x);
    if (set.length >= 8) circles.push(set);
  }
  circles.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  return circles;
}

function bitsToCols(cm) {
  const ids = [];
  let bits = cm;
  while (bits) { const c = 31 - Math.clz32(bits & -bits); ids.push(c); bits &= bits - 1; }
  return ids;
}

function rowCombos(m, k) {
  const out = [];
  const rec = (start, left, cur) => {
    if (left === 0) { out.push(cur); return; }
    for (let c = start; c <= m - left; c++) rec(c + 1, left - 1, cur | (1 << c));
  };
  rec(0, k, 0);
  return out;
}

// ---------------- generalized kill-prune census ----------------
// One deficient row with kDef empties, three full rows with kFull empties.
function killPrune(m, kDef) {
  const kFull = m - 7;
  const cat = buildCatalog(m);
  const C = cat.length;
  const clo = new Array(C), chi = new Array(C);
  for (let i = 0; i < C; i++) {
    let l = 0, h = 0;
    for (const id of cat[i]) { if (id < 2 * m) l |= 1 << id; else h |= 1 << (id - 2 * m); }
    clo[i] = l; chi[i] = h;
  }
  const circRowMask = Array.from({ length: C }, () => [0, 0, 0, 0]);
  for (let i = 0; i < C; i++) for (const id of cat[i]) circRowMask[i][(id / m) | 0] |= 1 << (id % m);
  const cellCircles = Array.from({ length: 4 * m }, () => []);
  for (let i = 0; i < C; i++) for (const id of cat[i]) cellCircles[id].push(i);

  const combosDef = rowCombos(m, kDef);
  const combosFull = rowCombos(m, kFull);
  const combosFullCols = combosFull.map(bitsToCols);

  const byD = [0, 0, 0, 0];
  let total = 0;
  const witnesses = [];
  let filterSurvivors = 0;

  for (let d = 0; d < 4; d++) {
    for (const Ed of combosDef) {
      const cols = bitsToCols(Ed);
      let ok = true;
      const cand = cols.map(col => {
        const x = d * m + col;
        const list = [];
        for (const ci of cellCircles[x]) {
          if ((circRowMask[ci][d] & Ed) === (1 << col)) list.push(ci);
        }
        return list;
      });
      for (const list of cand) if (list.length === 0) { ok = false; break; }
      if (!ok) continue;
      // pairwise-distinctness of serving circles: kDef cells need kDef
      // distinct circles; if kDef > C this Ed cannot survive (pigeonhole).
      if (kDef > C) continue;
      filterSurvivors++;

      const others = [0, 1, 2, 3].filter(r => r !== d);
      let curLo = 0, curHi = 0;
      const curIds = [];
      if (d < 2) curLo = Ed << (d * m); else curHi = Ed << ((d - 2) * m);
      for (const col of cols) curIds.push(d * m + col);

      const dfs = (ri, live) => {
        if (ri === 3) {
          for (let i = 0; i < C; i++) if (!((curLo & clo[i]) | (curHi & chi[i]))) return;
          total++; byD[d]++;
          if (witnesses.length < 100000) {
            const e = curIds.slice().sort((a, b) => a - b);
            witnesses.push(e);
          }
          return;
        }
        const r = others[ri];
        const base = r * m;
        for (let t = 0; t < combosFull.length; t++) {
          const cm = combosFull[t];
          let allLive = true;
          const newLive = [0, 0, 0, 0];
          for (let c = 0; c < kDef; c++) {
            let lv = live[c];
            const list = cand[c];
            for (let b = 0; b < list.length; b++) {
              if (!(lv & (1 << b))) continue;
              if (circRowMask[list[b]][r] & cm) lv &= ~(1 << b);
            }
            if (lv === 0) { allLive = false; break; }
            newLive[c] = lv;
          }
          if (!allLive) continue;
          const prevLo = curLo, prevHi = curHi, prevN = curIds.length;
          if (r < 2) curLo |= cm << (r * m); else curHi |= cm << ((r - 2) * m);
          for (const col of combosFullCols[t]) curIds.push(base + col);
          dfs(ri + 1, newLive);
          curLo = prevLo; curHi = prevHi; curIds.length = prevN;
        }
      };
      dfs(0, cand.map(list => (1 << list.length) - 1));
    }
  }
  return { total, byD, witnesses, filterSurvivors, catalogCircles: C };
}

// ---------------- driver ----------------
function main() {
  const t0 = Date.now();
  const cells = [
    { m: 8, E: 8, kDef: 5 },
    { m: 9, E: 11, kDef: 5 },
    { m: 9, E: 12, kDef: 6 },
    { m: 10, E: 14, kDef: 5 },
    { m: 10, E: 15, kDef: 6 },
    { m: 10, E: 16, kDef: 7 },
  ];
  const out = {
    meta: {
      script: "below_mu.js",
      purpose: "geometry-direct enumeration of below-mu level cells (expected 0), q=8, 4xm",
      method: "single-deficient-row kill-prune (elementary injection bound); identical leaf semantics to census_q8.js",
      started: new Date().toISOString(),
    },
    cells: {},
    positiveControls: {},
  };
  for (const { m, E, kDef } of cells) {
    const t1 = Date.now();
    const res = killPrune(m, kDef);
    const key = "m=" + m + "|E|=" + E;
    out.cells[key] = {
      m, E, kDef, kFull: m - 7,
      total: res.total,
      byDeficientRow: res.byD,
      catalogCircles: res.catalogCircles,
      filterSurvivors: res.filterSurvivors,
      expected: 0,
      ms: Date.now() - t1,
      witnesses: res.witnesses,
    };
    console.log("m=" + m + " |E|=" + E + " (kDef=" + kDef + "): total=" + res.total +
      " byD=" + JSON.stringify(res.byD) + " filterSurvivors=" + res.filterSurvivors +
      " (" + (Date.now() - t1) + " ms, catalog " + res.catalogCircles + " circles)");
  }
  // Positive controls: the generalized kill-prune must reproduce the known
  // single-deficient-row-profile counts at the mu levels (kDef = 4).
  // Full mu-level counts also include multi-deficient-row profiles
  // ((3,2,1,1)-family 160 for m=8, (3,3,2,2) 20 for m=9), which are outside
  // the single-row scope of killPrune by design.
  const ctrls = [
    { m: 8, kDef: 4, expect: 240, note: "m=8 Sigma=25 (4,1,1,1)-family; published profile split 8/112/112/8" },
    { m: 9, kDef: 4, expect: 1700, note: "m=9 Sigma=26 (4,2,2,2) profile (K1657 family 1700+20)" },
    { m: 10, kDef: 4, expect: 6400, note: "m=10 Sigma=27 (4,3,3,3), the only profile; row split 608/2592/2592/608" },
  ];
  for (const c of ctrls) {
    const t1 = Date.now();
    const res = killPrune(c.m, c.kDef);
    const pass = res.total === c.expect;
    out.positiveControls["m=" + c.m + ",kDef=" + c.kDef] = {
      total: res.total, expected: c.expect, pass, note: c.note,
      byDeficientRow: res.byD, ms: Date.now() - t1,
    };
    console.log("control m=" + c.m + " kDef=" + c.kDef + ": total=" + res.total +
      " expected=" + c.expect + " " + (pass ? "PASS" : "FAIL"));
  }
  out.meta.finished = new Date().toISOString();
  out.meta.totalMs = Date.now() - t0;
  fs.mkdirSync(__dirname + "/../output", { recursive: true });
  fs.writeFileSync(__dirname + "/../output/below_mu_zeros.json", JSON.stringify(out));
  console.log("done in " + (Date.now() - t0) + " ms -> output/below_mu_zeros.json");
}

main();
