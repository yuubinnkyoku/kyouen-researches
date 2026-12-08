'use strict';
// Structural census of the 7x7 k=8 maximal-safe orbit representatives (K1907 data).
// Independent of search2.js: reads only the published witness list + catalog geometry.
// Census items:
//  (1) D4 stabilizer type of each of the 3,722 orbit representatives
//      (cross-check: orbit sizes must sum to the published total 29,752)
//  (2) center-point (index 24) membership census
//  (3) three-collinear-stone census over ALL grid lines with >=3 points
//      (lines enumerated independently by primitive-direction pair sweep)
const fs = require('fs');
const N = 7, NP = N * N, CENTER = 24;
const dataPath = process.argv[2] || 'output/maximal_n7_k8.json';
const d = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const W = d.witnesses;
if (d.orbits !== W.length) throw new Error('orbit count mismatch');

// ---- D4 maps on index p = y*N + x ----
const idx = (x, y) => y * N + x;
const maps = {
  id: p => p,
  rot90: p => idx(((p / N) | 0), N - 1 - (p % N)),
  rot180: p => idx(N - 1 - (p % N), N - 1 - ((p / N) | 0)),
  rot270: p => idx(N - 1 - ((p / N) | 0), p % N),
  reflH: p => idx(N - 1 - (p % N), (p / N) | 0),
  reflV: p => idx(p % N, N - 1 - ((p / N) | 0)),
  diag: p => idx((p / N) | 0, p % N),
  antidiag: p => idx(N - 1 - ((p / N) | 0), N - 1 - (p % N)),
};
const names = Object.keys(maps);
const key = w => w.slice().sort((a, b) => a - b).join(',');

// ---- all grid lines with >= 3 points (independent enumeration) ----
// A line = maximal set of grid points on a common affine line. Enumerate by
// (base point, primitive direction) with canonical dedup.
const lines = [];
const seenLine = new Set();
for (let a = 0; a < NP; a++) {
  for (let b = a + 1; b < NP; b++) {
    let dx = (b % N) - (a % N), dy = ((b / N) | 0) - ((a / N) | 0);
    const g = (function gcd(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { [x, y] = [y, x % y]; } return x; })(dx, dy);
    dx /= g; dy /= g;
    // walk back from a to the line's first grid point
    let sx = a % N, sy = (a / N) | 0;
    while (sx - dx >= 0 && sx - dx < N && sy - dy >= 0 && sy - dy < N) { sx -= dx; sy -= dy; }
    // walk forward collecting
    const pts = [];
    let x = sx, y = sy;
    while (x >= 0 && x < N && y >= 0 && y < N) { pts.push(idx(x, y)); x += dx; y += dy; }
    if (pts.length < 3) continue;
    const k = pts.join(',');
    if (!seenLine.has(k)) { seenLine.add(k); lines.push(pts); }
  }
}
// triples of collinear stones: precompute all 3-subsets on each line
const trip = [];
for (const pts of lines) {
  if (pts.length < 3) continue;
  for (let i = 0; i < pts.length; i++)
    for (let j = i + 1; j < pts.length; j++)
      for (let k2 = j + 1; k2 < pts.length; k2++)
        trip.push([pts[i], pts[j], pts[k2]]);
}
// NOTE: use Set membership, NOT 32-bit bitmasks: NP=49 > 32 and JS `1<<p`
// wraps modulo 32, which silently corrupts point membership for p>=32.
const tripSets = trip.map(t => new Set(t));
const tripArr = trip;

// ---- census ----
const stabCensus = {};
let centerCount = 0, orbitSizeSum = 0;
const collHist = new Map();
let collZero = 0, collMin = 1e9, collMax = -1;
const collZeroReps = [];
const symDetails = [];
for (const w of W) {
  const k0 = key(w);
  const stab = names.filter(f => key(w.map(p => maps[f](p))) === k0);
  const st = stab.slice().sort().join('+');
  stabCensus[st] = (stabCensus[st] || 0) + 1;
  if (stab.length > 1) {
    const wSet0 = new Set(w);
    const tc = tripArr.filter(t => t.every(q => wSet0.has(q))).length;
    symDetails.push({ stab: st, rep: w, center: w.includes(CENTER), collinear_triples: tc });
  }
  orbitSizeSum += 8 / stab.length;
  if (w.includes(CENTER)) centerCount++;
  const wSet = new Set(w);
  let c = 0;
  for (const t of tripArr) if (t.every(p => wSet.has(p))) c++;
  collHist.set(c, (collHist.get(c) || 0) + 1);
  if (c < collMin) collMin = c;
  if (c > collMax) collMax = c;
  if (c === 0) { collZero++; collZeroReps.push(w); }
}
const histObj = {};
for (const [k, v] of [...collHist].sort((a, b) => a[0] - b[0])) histObj[k] = v;
const out = {
  N, K: 8, source: 'maximal_n7_k8.json (K1907 published orbit representatives)',
  representatives: W.length,
  stabilizer_census: stabCensus,
  orbit_size_sum_check: orbitSizeSum,
  published_total_configurations: d.total_configurations,
  center_member_orbits: centerCount,
  symmetric_orbit_details: symDetails,
  lines_ge3pts: lines.length,
  collinear_triples_total: trip.length,
  collinear_triple_count_histogram: histObj,
  collinear_zero_orbits: collZero,
  collinear_min: collMin, collinear_max: collMax,
  collinear_zero_orbit_representatives: collZeroReps,
};
console.log(JSON.stringify(out, null, 1));
