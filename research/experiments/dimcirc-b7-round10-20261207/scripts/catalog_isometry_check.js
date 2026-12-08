// catalog_isometry_check.js -- verify that the forbidden-quad catalog of
// B(2,b,m) is invariant under the box isometries.
//
// Point id = x + 2*(y + b*z)  (a = 2; see box_catalog.js).
// Isometries checked:
//   sig   : (x, y, z) -> (1-x, y, z)        x-flip
//   rho   : (x, y, z) -> (x, b-1-y, z)      y-reflection
//   sigrho: (x, y, z) -> (1-x, b-1-y, z)   composition
//   rhoz  : (x, y, z) -> (x, y, m-1-z)     z-reflection (arrangement-level
//            trivially, kept as an extra structural check)
// A box isometry maps circles/lines to circles/lines, so the image of a
// forbidden quad is forbidden; this script confirms it on the actual
// generated catalog (fail-closed: any mismatch -> exit 1).
//
// Usage: node catalog_isometry_check.js <catalog.json>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('expected a=2');
const N = cat.n_points;

const decode = (p) => [p & 1, ((p >> 1) % b), Math.floor(p / (2 * b))];
const encode = (x, y, z) => x + 2 * (y + b * z);
const maps = {
  sig: (x, y, z) => encode(1 - x, y, z),
  rho: (x, y, z) => encode(x, b - 1 - y, z),
  sigrho: (x, y, z) => encode(1 - x, b - 1 - y, z),
  rhoz: (x, y, z) => encode(x, y, m - 1 - z),
};

// sanity: decode/encode roundtrip over all points
for (let p = 0; p < N; p++) {
  const [x, y, z] = decode(p);
  if (encode(x, y, z) !== p) throw new Error('roundtrip failed at ' + p);
}

const keyOf = (q) => q.slice().sort((u, v) => u - v).join(',');
const orig = new Set(cat.quads.map(keyOf));
if (orig.size !== cat.quads.length) throw new Error('catalog has duplicate quads');

const results = {};
let fail = false;
for (const [name, f] of Object.entries(maps)) {
  // map is a bijection on points?
  const seen = new Uint8Array(N);
  for (let p = 0; p < N; p++) {
    const q = f(...decode(p));
    if (q < 0 || q >= N || seen[q]) { fail = true; results[name] = 'NOT_BIJECTION'; break; }
    seen[q] = 1;
  }
  if (results[name]) continue;
  let missing = 0, extra = 0;
  for (const q of cat.quads) {
    const img = q.map((p) => f(...decode(p)));
    if (!orig.has(img.slice().sort((u, v) => u - v).join(','))) missing++;
  }
  const imgs = new Set(cat.quads.map((q) => q.map((p) => f(...decode(p))).sort((u, v) => u - v).join(',')));
  for (const k of imgs) if (!orig.has(k)) extra++;
  results[name] = { mapped_quads_not_in_catalog: missing, images_not_in_catalog: extra, invariant: missing === 0 && extra === 0 && imgs.size === orig.size };
  if (missing !== 0 || extra !== 0 || imgs.size !== orig.size) fail = true;
}

const report = {
  box: cat.box, n_points: N, catalog_quads: cat.quads.length,
  unique_quad_keys: orig.size, checks: results,
  all_invariant: !fail,
};
console.log(JSON.stringify(report, null, 1));
process.exit(fail ? 1 : 0);
