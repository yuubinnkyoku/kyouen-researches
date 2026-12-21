'use strict';
// Structure census of the MAXIMUM-size maximal-safe rows (all maximum safe sets
// are maximal) for n=4 (k=7), n=5 (k=9), n=6 (k=11), from the published
// complete-row data of the maximal-exhaustive-validation experiment.
// Census items per row (over ALL configurations = D4 expansion of the orbit
// representatives, and per orbit representative):
//   - D4 stabilizer type census (with element names)
//   - center-point membership (odd n only)
//   - three-collinear-stone census over all grid lines with >=3 points
//   - sides touched / corner stones (Round70 definitions)
// All geometry is enumerated independently of catalog.js (lines) and the
// catalog (rich curves) is used only to re-verify safety+maximality of every
// representative.
const fs = require('fs');
const rows = [
  { n: 4, k: 7, file: 'output/maximal_n4_k7.json' },
  { n: 5, k: 9, file: 'output/maximal_n5_k9.json' },
  { n: 6, k: 11, file: 'output/maximal_n6_k11.json' },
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
    const g = (function gg(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { [x, y] = [y, x % y]; } return x; })(dx, dy);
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
  const curves = JSON.parse(fs.readFileSync(`output/catalog_n${N}.json`, 'utf8')).rich.map(c => c.pts);
  const maps = d4maps(N);
  const key = w => w.slice().sort((a, b) => a - b).join(',');
  const lines = lines3(N);
  const triples = [];
  for (const L of lines) for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) for (let k2 = j + 1; k2 < L.length; k2++) triples.push([L[i], L[j], L[k2]]);
  // safety+maximality re-verification of every representative
  let unsafe = 0, nonmax = 0;
  const stabCensus = {}; const symTypes = {};
  let centerOrbits = 0;
  const collHistOrbits = {};
  const allConfigs = [];
  let dup = 0; const seenCanon = new Set();
  for (const w of d.witnesses) {
    const S = new Set(w);
    for (const c of curves) { let cnt = 0; for (const p of c) if (S.has(p)) cnt++; if (cnt >= 4) { unsafe++; break; } }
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
    if (N % 2 === 1 && w.includes((N * N - 1) / 2)) centerOrbits++;
    const c3 = triples.filter(t => t.every(p => S.has(p))).length;
    collHistOrbits[c3] = (collHistOrbits[c3] || 0) + 1;
    for (const m of maps) allConfigs.push(w.map(p2 => m[p2]).sort((a, b) => a - b));
  }
  // dedup configs (orbit expansion may repeat if stabilizer nontrivial)
  const cfgSet = new Set(allConfigs.map(key));
  // feature histograms over all distinct configurations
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
    orbits: d.witnesses.length, published_orbits: d.orbits, total_configurations: cfgSet.size,
    published_total: d.total_configurations,
    run_stats: { nodes: d.done.nodes, leaves: d.done.leaves, elapsed_s: d.elapsed_s },
    reverify: { unsafe, nonmax, orbit_duplicates: dup },
    stabilizer_order_census: stabCensus, symmetric_types: symTypes,
    center_member_orbits: centerOrbits,
    lines_ge3: lines.length, collinear_triples_total: triples.length,
    collinear_triple_histogram_orbits: collHistOrbits,
    triples_histogram_configs: tripH, sides_histogram_configs: sideH, corners_histogram_configs: cornerH,
  };
}
console.log(JSON.stringify({ source: 'maximal-exhaustive-validation-20261208 published maximum rows (n4 k7, n5 k9, n6 k11)', rows: out }, null, 1));
