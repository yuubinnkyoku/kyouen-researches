#!/usr/bin/env node
/**
 * excl3_refute_indep.js - INDEPENDENT implementation (spec-only rewrite).
 *
 * Spec (from K1833 conjecture 3 / this experiment's README):
 *   P: finite set of integer points, m = |P| >= 5.
 *   Window: half-open axis-parallel rectangle [a,b) x [c,d)
 *     (bounds real; equivalently cuts between x-classes / y-classes).
 *   count(window) = |P intersect window|.
 *   Conjecture 3 claimed: count m-1 realizable ==> count m-3 realizable.
 *   Equivalent block form: count k realizable <=> some contiguous block of the
 *   x-class/y-class grid (0/1 matrix, since a cell holds at most one point)
 *   contains exactly k ones.  (kept set = block; excluded = 4 strips.)
 *
 * This implementation is written only from the above spec: it builds the
 * class grid, enumerates all blocks, and directly checks the witnesses with
 * an ADDITIONAL brute-force window scan over integer bounds as a second
 * in-implementation cross-check. Fail-closed: any mismatch throws.
 */
"use strict";

function classGrid(points) {
  const xs = [...new Set(points.map(p => p[0]))].sort((a, b) => a - b);
  const ys = [...new Set(points.map(p => p[1]))].sort((a, b) => a - b);
  const xi = new Map(xs.map((v, i) => [v, i + 1]));
  const yi = new Map(ys.map((v, i) => [v, i + 1]));
  const r = xs.length, s = ys.length;
  const cells = new Set(points.map(p => xi.get(p[0]) + "," + yi.get(p[1])));
  if (cells.size !== points.length) throw new Error("duplicate point");
  // prefix sums pre[i][k], i in 0..r, k in 0..s
  const pre = [];
  for (let i = 0; i <= r; i++) pre.push(new Array(s + 1).fill(0));
  for (let i = 1; i <= r; i++)
    for (let k = 1; k <= s; k++)
      pre[i][k] = pre[i - 1][k] + pre[i][k - 1] - pre[i - 1][k - 1] +
        (cells.has(i + "," + k) ? 1 : 0);
  return { r, s, xs, ys, xi, yi, cells, pre };
}

function blockCount(g, i1, i2, k1, k2) {
  return g.pre[i2][k2] - g.pre[i1 - 1][k2] - g.pre[i2][k1 - 1] + g.pre[i1 - 1][k1 - 1];
}

function countSpectrum(points) {
  const g = classGrid(points);
  const spec = new Set([0]);
  for (let i1 = 1; i1 <= g.r; i1++)
    for (let i2 = i1; i2 <= g.r; i2++)
      for (let k1 = 1; k1 <= g.s; k1++)
        for (let k2 = k1; k2 <= g.s; k2++)
          spec.add(blockCount(g, i1, i2, k1, k2));
  return spec;
}

function directScan(points) {
  // brute force over integer window bounds; independent of the class-grid code
  const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
  const lo = Math.min(...xs, ...ys) - 1;
  const hi = Math.max(...xs, ...ys) + 2;
  const seen = new Set();
  for (let a = lo; a <= hi; a++)
    for (let b = a + 1; b <= hi; b++)
      for (let c = lo; c <= hi; c++)
        for (let d = c + 1; d <= hi; d++) {
          let cnt = 0;
          for (const p of points) if (a <= p[0] && p[0] < b && c <= p[1] && p[1] < d) cnt++;
          seen.add(cnt);
        }
  return seen;
}

function uniqueExtremes(points) {
  const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
  const minX = Math.min(...xs), maxX = Math.max(...xs);
  const minY = Math.min(...ys), maxY = Math.max(...ys);
  const out = [];
  if (xs.filter(v => v === minX).length === 1) out.push("minx");
  if (xs.filter(v => v === maxX).length === 1) out.push("maxx");
  if (ys.filter(v => v === minY).length === 1) out.push("miny");
  if (ys.filter(v => v === maxY).length === 1) out.push("maxy");
  return out;
}

const WITNESSES = {
  W10: [[0, 0], [1, 0], [2, 0], [2, 9], [3, 9], [4, 9], [5, 0], [5, 9], [5, 4], [5, 5]],
  W10B: [[0, 0], [1, 0], [1, 9], [1, 4], [2, 9], [3, 9], [4, 0], [4, 9], [4, 5], [5, 0]],
  W10C: [[0, 0], [1, 0], [1, 1], [1, 9], [2, 9], [3, 9], [5, 1], [5, 9], [5, 3], [5, 4]],
  W17: [[0, 5], ...Array.from({ length: 4 }, (_, x) =>
    Array.from({ length: 4 }, (_, y) => [x + 1, y + 1])).flat()],
  CROSS: [[0, 1], [1, 0], [1, 1], [1, 2], [2, 1]],
};

function fam(k, l) {
  const pts = [[0, l + 1]];
  for (let x = 1; x <= k; x++) for (let y = 1; y <= l; y++) pts.push([x, y]);
  return pts;
}
WITNESSES.FAM_4x4 = fam(4, 4);
WITNESSES.FAM_5x6 = fam(5, 6);

const out = {};
for (const [name, pts] of Object.entries(WITNESSES)) {
  const m = pts.length;
  const spec = countSpectrum(pts);
  const hasM1 = spec.has(m - 1), hasM2 = spec.has(m - 2), hasM3 = spec.has(m - 3);
  const ce = m >= 5 && hasM1 && !hasM3;
  let scanAgrees = null;
  if (m <= 12) {
    const scan = directScan(pts);
    scanAgrees = scan.size === spec.size && [...scan].every(v => spec.has(v));
    if (!scanAgrees) throw new Error(name + ": scan/block mismatch");
  }
  out[name] = { m, is_counterexample: ce, unique_extremes: uniqueExtremes(pts),
    has_m1: hasM1, has_m2: hasM2, has_m3: hasM3,
    spectrum: [...spec].sort((a, b) => a - b), scan_agrees: scanAgrees };
  console.log(name, "m=" + m, "CE=" + ce, "m-1:" + hasM1, "m-2:" + hasM2, "m-3:" + hasM3, "scanAgrees:" + scanAgrees);
}

// Negative controls: cross must NOT be a counterexample; W10 must BE one.
if (out.CROSS.is_counterexample) throw new Error("cross misclassified");
for (const w of ["W10", "W10B", "W10C", "W17", "FAM_4x4", "FAM_5x6"])
  if (!out[w].is_counterexample) throw new Error(w + " should be a counterexample");

require("fs").writeFileSync("excl3_refute_indep_out.json", JSON.stringify(out, null, 1));
console.log("wrote excl3_refute_indep_out.json");
