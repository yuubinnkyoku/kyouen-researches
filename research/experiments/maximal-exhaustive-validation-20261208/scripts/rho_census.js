'use strict';
// Fault-tolerance (rho) and blocking census over complete maximal-safe row catalogues.
//
// Definitions (K0328/K0297/K0298):
//   S: maximal safe set on the N x N standard q=4 board (every rich curve holds <=3 stones;
//      every empty point lies on a rich curve holding exactly 3 stones).
//   Empty point p is blocked by each rich curve C with p in C and |C cap S| = 3;
//   the blocking triple is C cap S (a 3-subset of S). A 4-point set lies on at most one
//   rich curve, so blocking curves and blocking triples are in bijection: b_S(p) counts both.
//   tau(p) = minimum number of stones whose removal hits every blocking triple of p
//            (brute force over subsets of S by increasing size).
//   rho(S) = min over empty p of tau(p)   (K0328's fault tolerance).
//   minb(S) = min over empty p of b_S(p)  (K0297's singly-covered quantity).
// rho and minb are D4-invariant, so they are computed once per orbit representative and
// weighted by the orbit size for configuration-level histograms. Safety and maximality are
// re-verified for every representative, and the D4 orbit size is re-derived and checked
// against the row file's histogram.
//
// Usage: node rho_census.js N K catalog.json rowfile.json outfile.json
const fs = require('fs');

const N = parseInt(process.argv[2]);
const K = parseInt(process.argv[3]);
const CATALOG = process.argv[4];
const ROWFILE = process.argv[5];
const OUT = process.argv[6];

const NP = N * N;
const cat = JSON.parse(fs.readFileSync(CATALOG, 'utf8'));
const rich = cat.rich;
const NC = rich.length;
const cpts = rich.map((c) => Int32Array.from(c.pts));
const curvesOf = Array.from({ length: NP }, () => []);
for (let i = 0; i < NC; i++) for (const p of cpts[i]) curvesOf[p].push(i);

// D4 maps on point index p = x + N*y
function d4maps() {
  const fs8 = [
    (x, y) => [x, y],
    (x, y) => [N - 1 - x, y],
    (x, y) => [x, N - 1 - y],
    (x, y) => [N - 1 - x, N - 1 - y],
    (x, y) => [y, x],
    (x, y) => [N - 1 - y, x],
    (x, y) => [y, N - 1 - x],
    (x, y) => [N - 1 - y, N - 1 - x],
  ];
  return fs8.map((f) => {
    const m = new Int32Array(NP);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const nx = f(x, y)[0], ny = f(x, y)[1];
      m[x + N * y] = nx + N * ny;
    }
    return Array.from(m);
  });
}
const MAPS = d4maps();

const row = JSON.parse(fs.readFileSync(ROWFILE, 'utf8'));
const witnesses = row.witnesses;
if (row.N !== N || row.K !== K) throw new Error('row file N/K mismatch');

// orbit size of a witness set
function orbitSize(w) {
  const seen = new Set();
  for (const m of MAPS) {
    const img = Array.from(w).map((p) => m[p]).sort((a, b) => a - b);
    seen.add(img.join(','));
  }
  return seen.size;
}

// hitting-set brute force: minimum subset of stones hitting every triple
function minHitting(triples, stoneList) {
  if (triples.length === 0) return 0;
  const n = stoneList.length;
  for (const s of stoneList) if (triples.every((t) => t.includes(s))) return 1;
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++) {
      const a = stoneList[i], b = stoneList[j];
      if (triples.every((t) => t.includes(a) || t.includes(b))) return 2;
    }
  for (let k = 3; k <= n; k++) {
    const idx = Array.from({ length: k }, (_, i) => i);
    for (;;) {
      const set = new Set(idx.map((i) => stoneList[i]));
      if (triples.every((t) => t.some((s) => set.has(s)))) return k;
      let i = k - 1;
      while (i >= 0 && idx[i] === n - k + i) i--;
      if (i < 0) break;
      idx[i]++;
      for (let j2 = i + 1; j2 < k; j2++) idx[j2] = idx[j2 - 1] + 1;
    }
  }
  throw new Error('unreachable');
}

const orbitRecords = [];
const rhoOrbitHist = {};
const rhoConfigHist = {};
const minbOrbitHist = {};
const minbConfigHist = {};
const orbitSizeHist = {};
const tauOverPoints = {};
const bOverPoints = {};
let unsafeCount = 0, nonMaxCount = 0, orbitSizeMismatch = 0, dupTriples = 0;
const rhoGe2 = [];

for (const w of witnesses) {
  const S = new Set(w);
  if (S.size !== K) throw new Error('witness size mismatch');
  const stoneArr = Array.from(w).slice().sort((a, b) => a - b);
  const inS = new Uint8Array(NP);
  for (const p of w) inS[p] = 1;
  const cnt = new Int32Array(NC);
  let unsafe = false;
  for (let i = 0; i < NC; i++) {
    let c = 0;
    for (const p of cpts[i]) c += inS[p];
    cnt[i] = c;
    if (c > 3) { unsafe = true; }
  }
  if (unsafe) unsafeCount++;
  let maximal = true;
  let rho = Infinity, minb = Infinity, maxTau = 0, maxB = 0;
  const tHist = {};
  const bHist = {};
  for (let p = 0; p < NP; p++) {
    if (inS[p]) continue;
    const triples = [];
    const seenT = new Set();
    for (const ci of curvesOf[p]) {
      if (cnt[ci] !== 3) continue;
      const t = [];
      for (const q of cpts[ci]) if (inS[q]) t.push(q);
      if (t.length !== 3) throw new Error('triple construction error');
      const key = t.join(',');
      if (seenT.has(key)) { dupTriples++; continue; }
      seenT.add(key);
      triples.push(t);
    }
    if (triples.length === 0) { maximal = false; continue; }
    const tau = minHitting(triples, stoneArr);
    const b = triples.length;
    tHist[tau] = (tHist[tau] || 0) + 1;
    bHist[b] = (bHist[b] || 0) + 1;
    tauOverPoints[tau] = (tauOverPoints[tau] || 0) + 1;
    bOverPoints[b] = (bOverPoints[b] || 0) + 1;
    if (tau < rho) rho = tau;
    if (b < minb) minb = b;
    if (tau > maxTau) maxTau = tau;
    if (b > maxB) maxB = b;
  }
  if (!maximal) nonMaxCount++;
  const os = orbitSize(w);
  orbitSizeHist[os] = (orbitSizeHist[os] || 0) + 1;
  const rec = { rho, minb, orbitSize: os, tauHist: tHist, bHist, maxTau, maxB };
  orbitRecords.push(rec);
  rhoOrbitHist[rho] = (rhoOrbitHist[rho] || 0) + 1;
  rhoConfigHist[rho] = (rhoConfigHist[rho] || 0) + os;
  minbOrbitHist[minb] = (minbOrbitHist[minb] || 0) + 1;
  minbConfigHist[minb] = (minbConfigHist[minb] || 0) + os;
  if (rho >= 2) rhoGe2.push({ witness: stoneArr, rho, minb, orbitSize: os, maxTau, maxB });
}

const fileHist = row.orbit_size_histogram || {};
const histKeys = Object.keys(fileHist).map(Number).sort((a, b) => a - b);
const myKeys = Object.keys(orbitSizeHist).map(Number).sort((a, b) => a - b);
const histMatch = JSON.stringify(histKeys) === JSON.stringify(myKeys) &&
  histKeys.every((k) => fileHist[k] === orbitSizeHist[k]);
if (!histMatch) orbitSizeMismatch = 1;

const out = {
  N, K,
  orbits: witnesses.length,
  total_configurations: Object.entries(orbitSizeHist).reduce((a, kv) => a + Number(kv[0]) * kv[1], 0),
  orbit_size_histogram: orbitSizeHist,
  orbit_size_histogram_matches_file: histMatch,
  safety_violations: unsafeCount,
  non_maximal_witnesses: nonMaxCount,
  duplicate_triples_seen: dupTriples,
  rho_orbit_histogram: rhoOrbitHist,
  rho_config_histogram: rhoConfigHist,
  minb_orbit_histogram: minbOrbitHist,
  minb_config_histogram: minbConfigHist,
  tau_over_empty_points: tauOverPoints,
  b_over_empty_points: bOverPoints,
  max_rho: orbitRecords.reduce((m, r) => Math.max(m, r.rho), 0),
  max_tau_over_points: orbitRecords.reduce((m, r) => Math.max(m, r.maxTau), 0),
  max_b_over_points: orbitRecords.reduce((m, r) => Math.max(m, r.maxB), 0),
  rho_ge2_orbit_count: rhoGe2.length,
  rho_ge2_examples: rhoGe2.slice(0, 200),
};
fs.writeFileSync(OUT, JSON.stringify(out));
console.log('N=' + N + ' K=' + K + ' orbits=' + out.orbits + ' configs=' + out.total_configurations +
  ' maxRho=' + out.max_rho + ' maxTau=' + out.max_tau_over_points +
  ' rhoOrbits=' + JSON.stringify(rhoOrbitHist) + ' minbOrbits=' + JSON.stringify(minbOrbitHist) +
  ' unsafe=' + unsafeCount + ' nonMax=' + nonMaxCount + ' histMatch=' + histMatch);
