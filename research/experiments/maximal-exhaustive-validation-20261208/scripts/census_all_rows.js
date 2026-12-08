'use strict';
// Unified structure census across ALL non-empty maximal-safe rows of the
// small boards (n=3..7), extending K1911 (single row 7x7 k=8) and K1913
// (maximum rows n4 k7 / n5 k9 / n6 k11) to the full row spectrum.
// Per row, over orbit representatives AND over all distinct configurations
// (D4 expansion):
//   - safety + maximality re-verification of every representative against the
//     published curve catalog (circles AND lines with >=4 grid points);
//     lines-with->=4-stones must never occur (they are forbidden sets)
//   - D4 stabilizer census (order + element names)
//   - orbit-size recomputation vs published total_configurations
//   - center-point membership (odd n)
//   - three-collinear-stone census over all grid lines with >=3 points
//   - sides touched / corner stones (Round70 definitions)
// Geometry (lines with >=3 points) is enumerated independently of catalog.js.
const fs = require('fs');
const OUTDIR = '/home/user/knowledge/kyouen-research/_s11-20261208/output';
const EXDIR = '/home/user/knowledge/kyouen-research/_s11b-20261208/exdir/output';
const rows = [
  { n: 3, k: 5, file: `${OUTDIR}/maximal_n3_k5.json` },
  { n: 4, k: 5, file: `${OUTDIR}/maximal_n4_k5.json` },
  { n: 4, k: 6, file: `${OUTDIR}/maximal_n4_k6.json` },
  { n: 4, k: 7, file: `${OUTDIR}/maximal_n4_k7.json` },
  { n: 5, k: 5, file: `${OUTDIR}/maximal_n5_k5.json` },
  { n: 5, k: 6, file: `${OUTDIR}/maximal_n5_k6.json` },
  { n: 5, k: 7, file: `${OUTDIR}/maximal_n5_k7.json` },
  { n: 5, k: 8, file: `${OUTDIR}/maximal_n5_k8.json` },
  { n: 5, k: 9, file: `${OUTDIR}/maximal_n5_k9.json` },
  { n: 6, k: 6, file: `${OUTDIR}/maximal_n6_k6.json` },
  { n: 6, k: 7, file: `${OUTDIR}/maximal_n6_k7.json` },
  { n: 6, k: 8, file: `${OUTDIR}/maximal_n6_k8.json` },
  { n: 6, k: 9, file: `${OUTDIR}/maximal_n6_k9.json` },
  { n: 6, k: 10, file: `${OUTDIR}/maximal_n6_k10.json` },
  { n: 6, k: 11, file: `${EXDIR}/maximal_n6_k11.json` },
  { n: 7, k: 7, file: `${OUTDIR}/maximal_n7_k7.json` },
  { n: 7, k: 8, file: `${OUTDIR}/maximal_n7_k8.json` },
];
const fnNames = ['id', 'reflH', 'reflV', 'rot180', 'diag', 'rot90', 'rot270', 'antidiag'];
function d4maps(N) {
  const fs8 = [(x, y) => [x, y], (x, y) => [N - 1 - x, y], (x, y) => [x, N - 1 - y], (x, y) => [N - 1 - x, N - 1 - y],
    (x, y) => [y, x], (x, y) => [N - 1 - y, x], (x, y) => [y, N - 1 - x], (x, y) => [N - 1 - y, N - 1 - x]];
  return fs8.map(f => { const a = new Array(N * N); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const [u, v] = f(x, y); a[x + N * y] = u + N * v; } return a; });
}
function lines3(N) {
  const lines = []; const seen = new Set();
  for (let a = 0; a < N * N; a++) for (let b = a + 1; b < N * N; b++) {
    let dx = (b % N) - (a % N), dy = ((b / N) | 0) - ((a / N) | 0);
    const g = (function gg(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; })(dx, dy);
    dx /= g; dy /= g;
    let sx = a % N, sy = (a / N) | 0;
    while (sx - dx >= 0 && sx - dx < N && sy - dy >= 0 && sy - dy < N) { sx -= dx; sy -= dy; }
    const lp = []; let x = sx, y = sy;
    while (x >= 0 && x < N && y >= 0 && y < N) { lp.push(x + N * y); x += dx; y += dy; }
    if (lp.length < 3) continue;
    const kk = lp.join(',');
    if (!seen.has(kk)) { seen.add(kk); lines.push(lp); }
  }
  return lines;
}
const out = {};
for (const { n: N, k: K, file } of rows) {
  const d = JSON.parse(fs.readFileSync(file, 'utf8'));
  const cat = JSON.parse(fs.readFileSync(`${OUTDIR}/catalog_n${N}.json`, 'utf8'));
  const curves = cat.rich.map(c => c.pts);
  // a catalog curve is a LINE iff all its points are collinear (no coeffs stored)
  const px = p => p % N, py = p => (p / N) | 0;
  const isLine = cat.rich.map(c => { const q = c.pts; if (q.length < 2) return false; const x1 = px(q[0]), y1 = py(q[0]), x2 = px(q[1]), y2 = py(q[1]); for (let i = 2; i < q.length; i++) if ((x2 - x1) * (py(q[i]) - y1) !== (y2 - y1) * (px(q[i]) - x1)) return false; return true; });
  const maps = d4maps(N);
  const key = w => w.slice().sort((a, b) => a - b).join(',');
  const lines = lines3(N);
  const triples = [];
  for (const L of lines) for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) for (let k2 = j + 1; k2 < L.length; k2++) triples.push([L[i], L[j], L[k2]]);
  let unsafe = 0, nonmax = 0, fourCollinear = 0, dup = 0;
  const seenCanon = new Set();
  const stabCensus = {}; const symTypes = {};
  let centerOrbits = 0;
  const collHistOrbits = {};
  const allConfigs = [];
  let orbitSizeSum = 0;
  for (const w of d.witnesses) {
    const S = new Set(w);
    for (let ci = 0; ci < curves.length; ci++) {
      let cnt = 0; for (const p of curves[ci]) if (S.has(p)) cnt++;
      if (cnt >= 4) { unsafe++; if (isLine[ci]) fourCollinear++; }
    }
    outer: for (let p = 0; p < N * N; p++) {
      if (S.has(p)) continue;
      for (const c of curves) {
        if (!c.includes(p)) continue;
        let cnt = 0; for (const q of c) if (S.has(q)) cnt++;
        if (cnt === 3) continue outer;
      }
      nonmax++; break;
    }
    const k0 = key(w);
    const canon = maps.map(m => key(w.map(p2 => m[p2]))).sort()[0];
    if (seenCanon.has(canon)) dup++; seenCanon.add(canon);
    const els = [];
    for (let i = 0; i < 8; i++) if (key(w.map(p2 => maps[i][p2])) === k0) els.push(fnNames[i]);
    stabCensus[els.length] = (stabCensus[els.length] || 0) + 1;
    if (els.length > 1) symTypes[els.join('+')] = (symTypes[els.join('+')] || 0) + 1;
    orbitSizeSum += 8 / els.length;
    if (N % 2 === 1 && w.includes((N * N - 1) / 2)) centerOrbits++;
    const c3 = triples.filter(t => t.every(p => S.has(p))).length;
    collHistOrbits[c3] = (collHistOrbits[c3] || 0) + 1;
    for (const m of maps) allConfigs.push(w.map(p2 => m[p2]).sort((a, b) => a - b));
  }
  const cfgSet = new Set(allConfigs.map(key));
  const tripH = {}, sideH = {}, cornerH = {};
  const cornersSet = new Set([0, N - 1, N * (N - 1), N * N - 1]);
  for (const cstr of cfgSet) {
    const cfg = cstr.split(',').map(Number);
    const S = new Set(cfg);
    const xy = cfg.map(p => [p % N, (p / N) | 0]);
    let nc = 0;
    for (let a = 0; a < K; a++) for (let b = a + 1; b < K; b++) for (let c2 = b + 1; c2 < K; c2++) {
      const [x1, y1] = xy[a], [x2, y2] = xy[b], [x3, y3] = xy[c2];
      if ((x2 - x1) * (y3 - y1) === (x3 - x1) * (y2 - y1)) nc++;
    }
    const sides = (cfg.some(p => p % N === 0) ? 1 : 0) + (cfg.some(p => p % N === N - 1) ? 1 : 0) +
      (cfg.some(p => ((p / N) | 0) === 0) ? 1 : 0) + (cfg.some(p => ((p / N) | 0) === N - 1) ? 1 : 0);
    const corners = cfg.filter(p => cornersSet.has(p)).length;
    tripH[nc] = (tripH[nc] || 0) + 1; sideH[sides] = (sideH[sides] || 0) + 1; cornerH[corners] = (cornerH[corners] || 0) + 1;
  }
  out[`n${N}_k${K}`] = {
    orbits: d.witnesses.length, published_orbits: d.orbits,
    total_configurations: cfgSet.size, published_total: d.total_configurations,
    orbit_size_sum_check: orbitSizeSum,
    reverify: { unsafe, nonmax, four_collinear_on_line_curve: fourCollinear, orbit_duplicates: dup },
    stabilizer_order_census: stabCensus, symmetric_types: symTypes,
    center_member_orbits: centerOrbits,
    lines_ge3: lines.length, collinear_triples_total: triples.length,
    collinear_triple_histogram_orbits: collHistOrbits,
    triples_histogram_configs: tripH, sides_histogram_configs: sideH, corners_histogram_configs: cornerH,
  };
}
console.log(JSON.stringify({
  source: 'published complete rows n3..n7 (maximal-exhaustive-validation-20261208 + K1907/K1913 inputs)',
  rows: out,
}, null, 1));
