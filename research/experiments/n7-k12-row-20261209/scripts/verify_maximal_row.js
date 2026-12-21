'use strict';
// Generalized independent verification for a completed search2.js maximal row.
// Usage: node verify_maximal_row.js N K resultJson catalogJson [expectedJson]
//
// Checks (independent of search2.js internals; only the packed witness list is read):
//  (1) every witness is SAFE (no rich curve holds >=4 stones) and MAXIMAL
//      (every empty point lies on a rich curve holding exactly 3 stones)
//  (2) witnesses are pairwise D4-inequivalent (one representative per orbit)
//  (3) orbit-size histogram and total configuration count
//  (4) optional expected-aggregates comparison (JSON with any of:
//      orbits, total_configurations, orbit_size_histogram, stabilizer_order_histogram,
//      triples_histogram, directions_histogram, sides_histogram, corners_histogram,
//      named_witnesses {name: [points]}). Feature histograms are computed over ALL
//      configurations (D4 expansion of the representatives), matching Round70's
//      definitions: triples = collinear 3-subsets of stones (primitive direction),
//      directions = distinct primitive directions of those triples,
//      sides = number of board edges touched, corners = corner stones count.
const fs = require('fs');
const args = process.argv.slice(2);
const n = parseInt(args[0]), k = parseInt(args[1]);
const resultPath = args[2], catalogPath = args[3], expectedPath = args[4];
const curves = JSON.parse(fs.readFileSync(catalogPath, 'utf8')).rich.map(c => c.pts);
const d = JSON.parse(fs.readFileSync(resultPath, 'utf8'));
const wits = d.witnesses;
if (wits.some(w => w.length !== k)) throw new Error('witness size mismatch');

// D4 maps
const maps = (() => {
  const fs8 = [(x, y) => [x, y], (x, y) => [n - 1 - x, y], (x, y) => [x, n - 1 - y], (x, y) => [n - 1 - x, n - 1 - y],
    (x, y) => [y, x], (x, y) => [n - 1 - y, x], (x, y) => [y, n - 1 - x], (x, y) => [n - 1 - y, n - 1 - x]];
  return fs8.map(f => { const a = new Array(n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const [u, v] = f(x, y); a[x + n * y] = u + n * v; } return a; });
})();
const img = (w, m) => [...w].map(p => m[p]).sort((a, b) => a - b);
const j = a => JSON.stringify(a);
const canon = w => maps.map(m => j(img(w, m))).sort()[0];

// (1) safety + maximality
let unsafe = 0, nonmax = 0;
for (const w of wits) {
  const S = new Set(w);
  for (const c of curves) { let cnt = 0; for (const p of c) if (S.has(p)) cnt++; if (cnt >= 4) { unsafe++; break; } }
  outer: for (let p = 0; p < n * n; p++) {
    if (S.has(p)) continue;
    for (const c of curves) {
      if (!c.includes(p)) continue;
      let cnt = 0; for (const q of c) if (S.has(q)) cnt++;
      if (cnt === 3) continue outer;
    }
    nonmax++; break;
  }
}
console.log(`witnesses=${wits.length} unsafe=${unsafe} nonmaximal=${nonmax}`);

// (2)+(3) orbit distinctness, sizes, expansion to all configurations
const seen = new Set(); let dup = 0;
const sizeHist = {};
const allConfigs = [];
for (const w of wits) {
  const c = canon(w); if (seen.has(c)) dup++; seen.add(c);
  const imgs = new Set(maps.map(m => j(img(w, m))));
  sizeHist[imgs.size] = (sizeHist[imgs.size] || 0) + 1;
  for (const s of imgs) allConfigs.push(JSON.parse(s));
}
const total = allConfigs.length;
console.log(`distinct_orbits=${seen.size} duplicates=${dup} orbit_size_histogram=${j(sizeHist)} total_configurations=${total}`);

// (4) feature census over ALL configurations (Round70 definitions)
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; };
const cornersSet = new Set([0, n - 1, n * (n - 1), n * n - 1]);
const triplesH = {}, dirsH = {}, sidesH = {}, cornersH = {}, stabH = {};
for (const cfg of allConfigs) {
  const S = new Set(cfg);
  const xy = cfg.map(p => [p % n, (p / n) | 0]);
  let nc = 0; const dirs = new Set();
  for (let a = 0; a < k; a++) for (let b = a + 1; b < k; b++) for (let c = b + 1; c < k; c++) {
    const [x1, y1] = xy[a], [x2, y2] = xy[b], [x3, y3] = xy[c];
    if ((x2 - x1) * (y3 - y1) !== (x3 - x1) * (y2 - y1)) continue;
    nc++;
    let dx = x2 - x1, dy = y2 - y1; const g = gcd(dx, dy); dx /= g; dy /= g;
    if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
    dirs.add(dx + ',' + dy);
  }
  const sides = (cfg.some(p => p % n === 0) ? 1 : 0) + (cfg.some(p => p % n === n - 1) ? 1 : 0) +
    (cfg.some(p => ((p / n) | 0) === 0) ? 1 : 0) + (cfg.some(p => ((p / n) | 0) === n - 1) ? 1 : 0);
  const corners = cfg.filter(p => cornersSet.has(p)).length;
  const stabOrder = maps.filter(m => j(img(cfg, m)) === j([...cfg].sort((a, b) => a - b))).length;
  bump(triplesH, nc); bump(dirsH, dirs.size); bump(sidesH, sides); bump(cornersH, corners); bump(stabH, stabOrder);
}
function bump(h, v) { h[v] = (h[v] || 0) + 1; }
console.log(`stabilizer_order_histogram=${j(stabH)}`);
console.log(`triples_histogram=${j(triplesH)}`);
console.log(`directions_histogram=${j(dirsH)}`);
console.log(`sides_histogram=${j(sidesH)}`);
console.log(`corners_histogram=${j(cornersH)}`);

// (4b) expected aggregates + named witnesses
let fail = 0;
if (expectedPath && expectedPath !== 'undefined') {
  const exp = JSON.parse(fs.readFileSync(expectedPath, 'utf8'));
  const cmp = (name, got, want) => {
    const g = JSON.stringify(got), w = JSON.stringify(want);
    const ok = g === w; if (!ok) fail++;
    console.log(`${ok ? 'OK  ' : 'FAIL'} ${name}: got=${g} want=${w}`);
  };
  if (exp.orbits !== undefined) cmp('orbits', seen.size, exp.orbits);
  if (exp.total_configurations !== undefined) cmp('total_configurations', total, exp.total_configurations);
  if (exp.orbit_size_histogram !== undefined) cmp('orbit_size_histogram', sizeHist, exp.orbit_size_histogram);
  if (exp.stabilizer_order_histogram !== undefined) cmp('stabilizer_order_histogram', stabH, exp.stabilizer_order_histogram);
  if (exp.triples_histogram !== undefined) cmp('triples_histogram', triplesH, exp.triples_histogram);
  if (exp.directions_histogram !== undefined) cmp('directions_histogram', dirsH, exp.directions_histogram);
  if (exp.sides_histogram !== undefined) cmp('sides_histogram', sidesH, exp.sides_histogram);
  if (exp.corners_histogram !== undefined) cmp('corners_histogram', cornersH, exp.corners_histogram);
  if (exp.named_witnesses) {
    const ourOrbits = new Set(wits.map(canon));
    for (const [name, x] of Object.entries(exp.named_witnesses)) {
      const ok = ourOrbits.has(canon(x)); if (!ok) fail++;
      console.log(`${ok ? 'OK  ' : 'FAIL'} named_witness ${name} in orbit set`);
    }
  }
}
const pass = unsafe === 0 && nonmax === 0 && dup === 0 && fail === 0;
console.log(pass ? 'ALL INDEPENDENT CHECKS PASS' : 'CHECKS FAILED');
process.exit(pass ? 0 : 1);
