// catalog_audit_indep.js — independent completeness+soundness audit of a forbidden-quad
// catalog for the a×m grid, using circle-bucketing (different algorithm from gen_catalog's
// 4-point det test). Exact arithmetic with BigInt.
// Method: for every non-collinear triple, compute the circumcircle center and radius^2
// exactly (BigInt rationals via cross-multiplication), bucket circles, collect all grid
// points on each circle; every 4-subset of a circle with >=4 points must be in the catalog.
// Lines: bucket all point-pairs by normalized direction, collect collinear sets; every
// 4-subset of a line with >=4 points must be in the catalog.
// Soundness: every catalog quad must be either 4-collinear or concyclic — checked by the
// bucket membership itself (circle/line sets recomputed independently).
// Usage: node catalog_audit_indep.js <a> <m> <catalog.json>
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const N = a * m;
const cat = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const P = [];
for (let y = 0; y < m; y++) for (let x = 0; x < a; x++) P.push([x, y]);

// --- circles from triples ---
// circumcenter of (x1,y1),(x2,y2),(x3,y3):
// D = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
// ux = ((x1^2+y1^2)*(y2-y3) + (x2^2+y2^2)*(y3-y1) + (x3^2+y3^2)*(y1-y2)) / D
// uy = ((x1^2+y1^2)*(x3-x2) + (x2^2+y2^2)*(x1-x3) + (x3^2+y3^2)*(x2-x1)) / D
// point (x,y) on circle iff (D*x - uxN)^2 + (D*y - uyN)^2 == r2N (all integers,
// where uxN = ux*D etc.) — but that per-point check is only valid if we also know
// the circle passes through p1: r2N = (D*x1-uxN)^2 + (D*y1-uyN)^2.
const circles = new Map(); // key: uxN,uyN,D -> Set of point ids
function circleKey(i, j, k) {
  const [x1, y1] = P[i], [x2, y2] = P[j], [x3, y3] = P[k];
  const D = 2n * (BigInt(x1) * BigInt(y2 - y3) + BigInt(x2) * BigInt(y3 - y1) + BigInt(x3) * BigInt(y1 - y2));
  if (D === 0n) return null; // collinear
  const w1 = BigInt(x1 * x1 + y1 * y1), w2 = BigInt(x2 * x2 + y2 * y2), w3 = BigInt(x3 * x3 + y3 * y3);
  const uxN = w1 * BigInt(y2 - y3) + w2 * BigInt(y3 - y1) + w3 * BigInt(y1 - y2);
  const uyN = w1 * BigInt(x3 - x2) + w2 * BigInt(x1 - x3) + w3 * BigInt(x2 - x1);
  // normalize sign: D > 0
  const sgn = D < 0n ? -1n : 1n;
  const DD = D * sgn, uu = uxN * sgn, vv = uyN * sgn;
  // radius^2 numerator from point i (MUST be in the key: concentric circles with
  // equal-area triangles share (uxN,uyN,D) — bug found on 6x12 unit square vs
  // circle center (1.5,0.5) r2=2.5)
  const xi = BigInt(x1), yi = BigInt(y1);
  const r2N = (DD * xi - uu) ** 2n + (DD * yi - vv) ** 2n;
  return [uu, vv, DD, r2N];
}
let triples = 0;
for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
  triples++;
  const ck = circleKey(i, j, k);
  if (!ck) continue;
  const key = ck.join(',');
  let set = circles.get(key);
  if (!set) {
    // compute all points on this circle
    const [uxN, uyN, D] = ck;
    const x1 = BigInt(P[i][0]), y1 = BigInt(P[i][1]);
    const r2N = (D * x1 - uxN) ** 2n + (D * y1 - uyN) ** 2n;
    set = new Set();
    for (let p = 0; p < N; p++) {
      const X = BigInt(P[p][0]), Y = BigInt(P[p][1]);
      if ((D * X - uxN) ** 2n + (D * Y - uyN) ** 2n === r2N) set.add(p);
    }
    circles.set(key, set);
  }
}
// --- lines from pairs ---
const lines = new Map(); // key: normalized (dx,dy,c) line -> Set
function lineKey(i, j) {
  let x1 = P[i][0], y1 = P[i][1], x2 = P[j][0], y2 = P[j][1];
  let dx = x2 - x1, dy = y2 - y1;
  let g = BigInt(1);
  const gx = BigInt(Math.abs(dx)), gy = BigInt(Math.abs(dy));
  const bgcd = (u, v) => (v === 0n ? u : bgcd(v, u % v));
  const gg = bgcd(gx, gy) || 1n;
  dx /= Number(gg); dy /= Number(gg);
  if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
  // line: dy*(x-x1) - dx*(y-y1) = 0 -> dy*x - dx*y = c
  const c = BigInt(dy) * BigInt(x1) - BigInt(dx) * BigInt(y1);
  return `${dx},${dy},${c}`;
}
for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
  const key = lineKey(i, j);
  if (!lines.has(key)) {
    const [dxs, dys, cs] = key.split(',').map(BigInt);
    const set = new Set();
    for (let p = 0; p < N; p++) {
      if (dys * BigInt(P[p][0]) - dxs * BigInt(P[p][1]) === cs) set.add(p);
    }
    lines.set(key, set);
  }
}
// --- expected quads ---
const expected = new Set();
const addFromSets = (sets) => {
  for (const set of sets.values()) {
    const pts = [...set];
    if (pts.length < 4) continue;
    for (let x = 0; x < pts.length; x++) for (let y = x + 1; y < pts.length; y++)
      for (let z = y + 1; z < pts.length; z++) for (let w = z + 1; w < pts.length; w++) {
        const q = [pts[x], pts[y], pts[z], pts[w]].sort((u, v) => u - v);
        expected.add(q.join(','));
      }
  }
};
addFromSets(circles);
addFromSets(lines);
// --- catalog sets ---
const catSet = new Set(cat.map(q => [...q].sort((u, v) => u - v).join(',')));
let missing = 0, extra = 0;
for (const e of expected) if (!catSet.has(e)) missing++;
for (const c of catSet) if (!expected.has(c)) extra++;
const out = {
  a, m, triples, circles_with_points: [...circles.values()].filter(s => s.size >= 4).length,
  lines_with_points: [...lines.values()].filter(s => s.size >= 4).length,
  catalog_size: cat.length, expected_quads: expected.size,
  missing_from_catalog: missing, extra_in_catalog: extra,
  pass: missing === 0 && extra === 0
};
console.log(JSON.stringify(out));
