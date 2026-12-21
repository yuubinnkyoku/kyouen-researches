// row_asym_analysis.js — structural analysis of the deficient-row position
// asymmetry (rows 0/3 vs rows 1/2) observed in the q=8 4xm census:
//   m=8  kDef=4: byDeficientRow [8, 112, 112, 8]   (ratio 14)
//   m=9  kDef=4: byDeficientRow [101, 749, 749, 101] (ratio 7.41)
//   m=10 kDef=4: byDeficientRow [608, 2592, 2592, 608] (ratio 4.26)
// Question: which geometric quantity of the catalog explains the ratio?
//
// Method (no search, pure catalog combinatorics):
//  * build the from-scratch catalog (identical to below_mu.js);
//  * characterize each circle's per-row column pattern;
//  * for each row position d and cell x in row d, count "singleton servers":
//    catalog circles C with x in C (these are the only circles that can
//    serve x, since a server must contain x);
//  * for each row d, count Ed subsets (kDef cells) that pass the candidate
//    filter (every x has a live server) — the filter-survival count per row;
//  * compare with the observed leaf counts.
"use strict";
const fs = require("fs");

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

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

function analyze(m) {
  const cat = buildCatalog(m);
  const C = cat.length;
  const circRowMask = Array.from({ length: C }, () => [0, 0, 0, 0]);
  for (let i = 0; i < C; i++) for (const id of cat[i]) circRowMask[i][(id / m) | 0] |= 1 << (id % m);
  const cellCircles = Array.from({ length: 4 * m }, () => []);
  for (let i = 0; i < C; i++) for (const id of cat[i]) cellCircles[id].push(i);

  const out = { m, catalogCircles: C, circlePatterns: [], perRow: [] };

  // 1. characterize circle row patterns (columns per row)
  for (let i = 0; i < C; i++) {
    out.circlePatterns.push(circRowMask[i].map((mrow, r) => bitsToCols(mrow)));
  }

  // 2. per-row-position cell server structure
  for (let d = 0; d < 4; d++) {
    const serversPerCell = [];   // for each cell x in row d: list of circles through x
    const pairSupport = [];      // for each pair {x,y} in row d: circles containing both
    for (let col = 0; col < m; col++) {
      const x = d * m + col;
      serversPerCell.push(cellCircles[x].length);
    }
    // circles through row d and their column pairs in row d
    const colPairs = new Map(); // "a-b" -> count of circles with exactly these cols in row d? or containing both
    for (let i = 0; i < C; i++) {
      const cols = bitsToCols(circRowMask[i][d]);
      if (cols.length === 2) {
        const key = cols[0] + "-" + cols[1];
        colPairs.set(key, (colPairs.get(key) || 0) + 1);
      }
    }
    out.perRow.push({
      d,
      serversPerCell,
      colPairsInRow: Array.from(colPairs.entries()).map(([k, v]) => ({ cols: k, circles: v })).sort((a, b) => b.circles - a.circles),
    });
  }

  // 3. filter survival per row for kDef = 4 and 5 (pure filter, no DFS)
  const filterSurv = {};
  for (const kDef of [4, 5]) {
    const combosDef = rowCombos(m, kDef);
    const perRow = [0, 0, 0, 0];
    for (let d = 0; d < 4; d++) {
      for (const Ed of combosDef) {
        let ok = true;
        for (const col of bitsToCols(Ed)) {
          const x = d * m + col;
          let has = false;
          for (const ci of cellCircles[x]) {
            if ((circRowMask[ci][d] & Ed) === (1 << col)) { has = true; break; }
          }
          if (!has) { ok = false; break; }
        }
        if (ok) perRow[d]++;
      }
    }
    filterSurv["kDef" + kDef] = { perRow, total: perRow[0] + perRow[1] + perRow[2] + perRow[3] };
  }
  out.filterSurvival = filterSurv;
  return out;
}

const results = [];
for (const m of [8, 9, 10]) results.push(analyze(m));
fs.writeFileSync("/home/user/q8census/output/row_asym_analysis.json", JSON.stringify({ meta: { script: "row_asym_analysis.js", started: new Date().toISOString() }, results }, null, 1));
for (const r of results) {
  console.log("=== m=" + r.m + " circles=" + r.catalogCircles);
  for (const p of r.circlePatterns) console.log("  circle cols/row: " + JSON.stringify(p));
  for (const pr of r.perRow) {
    console.log("  row d=" + pr.d + " servers/cell: " + JSON.stringify(pr.serversPerCell));
    console.log("    2-col pairs in row: " + JSON.stringify(pr.colPairsInRow));
  }
  console.log("  filterSurvival: " + JSON.stringify(r.filterSurvival));
}
