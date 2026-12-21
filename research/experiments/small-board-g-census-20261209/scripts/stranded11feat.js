#!/usr/bin/env node
'use strict';
// Geometric characterization of the 428 stranded maximal-11 configs (n=7).
// D4 orbits, stabilizers, bounding boxes, blocking structure for every empty point.

const fs = require('fs');
const N = 7, P = N * N;

// D4 transformations as point permutations
const tf = [];
{
  const mk = (f) => { const a = new Int32Array(P); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) a[y * N + x] = f(x, y) * N + f2 ? 0 : 0; return a; };
  // simpler: build directly
  const defs = [
    (x, y) => [x, y],                      // e
    (x, y) => [y, N - 1 - x],              // rot90 cw? (x,y)->(y,6-x)
    (x, y) => [N - 1 - x, N - 1 - y],      // rot180
    (x, y) => [N - 1 - y, x],              // rot270
    (x, y) => [N - 1 - x, y],              // refl vert
    (x, y) => [x, N - 1 - y],              // refl horiz
    (x, y) => [y, x],                      // refl diag
    (x, y) => [N - 1 - y, N - 1 - x],      // refl anti-diag
  ];
  const names = ['e', 'r90', 'r180', 'r270', 'fv', 'fh', 'fd', 'fa'];
  for (let t = 0; t < 8; t++) {
    const a = new Int32Array(P);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const [nx, ny] = defs[t](x, y);
      a[y * N + x] = ny * N + nx;
    }
    tf.push({ name: names[t], a });
  }
}
// sanity: all bijections
for (const { name, a } of tf) {
  const seen = new Set();
  for (let i = 0; i < P; i++) { if (seen.has(a[i])) throw new Error('not bijection ' + name); seen.add(a[i]); }
}

// BAD table (same construction as g10.js, independent code path re-verified by badtest)
function det3(a, b, c, d, e, f, g, h, i) { return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g); }
const px = new Int32Array(P), py = new Int32Array(P), s2 = new Int32Array(P);
for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x; px[i] = x; py[i] = y; s2[i] = x * x + y * y; }
function concyclic4(a, b, c, d) {
  const A = det3(px[a], py[a], 1, px[b], py[b], 1, px[c], py[c], 1);
  const B = -det3(s2[a], py[a], 1, s2[b], py[b], 1, s2[c], py[c], 1);
  const C = det3(s2[a], px[a], 1, s2[b], px[b], 1, s2[c], px[c], 1);
  const D = -det3(s2[a], px[a], py[a], s2[b], px[b], py[b], s2[c], px[c], py[c]);
  return A * s2[d] + B * px[d] + C * py[d] + D === 0;
}

const data = JSON.parse(fs.readFileSync('/home/user/work/g10/n7/stranded11.json', 'utf8'));
const list = data.list;
console.log('stranded count:', list.length);

const keyOf = (pts) => pts.slice().sort((a, b) => a - b).join(',');
const apply = (pts, perm) => pts.map((p) => perm[p]).sort((a, b) => a - b);

// D4 orbits
const seen = new Map(); // key -> orbit info
const configs = [];
for (const { pts } of list) {
  const key = keyOf(pts);
  if (seen.has(key)) { seen.get(key).dupes++; continue; }
  const orbit = new Set(); const stab = [];
  for (const { name, a } of tf) {
    const t = apply(pts, a);
    orbit.add(keyOf(t));
    if (keyOf(t) === key) stab.push(name);
  }
  const info = { pts, orbitKeys: [...orbit], orbitSize: orbit.size, stab, dupes: 1 };
  for (const ok of orbit) seen.set(ok, info);
  configs.push(info);
}
console.log('distinct configs:', configs.length, '(should equal 428 if no duplicates)');
const orbitHist = {};
for (const c of configs) orbitHist[c.orbitSize] = (orbitHist[c.orbitSize] || 0) + 1;
console.log('orbit-size histogram (per distinct config):', JSON.stringify(orbitHist));
const stabHist = {};
for (const c of configs) { const k = c.stab.slice().sort().join('+') || 'none'; stabHist[k] = (stabHist[k] || 0) + 1; }
console.log('stabilizer histogram:', JSON.stringify(stabHist, null, 0));

// verify orbit closure consistency: every orbit member counted once
{
  let total = 0; const orbs = new Set();
  for (const c of configs) { orbs.add(c.orbitKeys[0]); total += c.orbitSize; }
  console.log('sum of orbit sizes:', total, 'distinct orbits:', orbs.size);
}

// geometric features
function features(pts) {
  const S = new Set(pts);
  let minx = 99, maxx = -1, miny = 99, maxy = -1, border = 0, corners = 0, center = 0;
  for (const p of pts) {
    const x = px[p], y = py[p];
    minx = Math.min(minx, x); maxx = Math.max(maxx, x);
    miny = Math.min(miny, y); maxy = Math.max(maxy, y);
    if (x === 0 || x === N - 1 || y === 0 || y === N - 1) border++;
    if ((x === 0 || x === N - 1) && (y === 0 || y === N - 1)) corners++;
    if (x === 3 && y === 3) center++;
  }
  // blocking structure for every empty point
  const blockers = [];
  for (let q = 0; q < P; q++) {
    if (S.has(q)) continue;
    let cnt = 0;
    // count 4-subsets of S (as triples + q) that are concyclic/collinear
    for (let i = 0; i < 11; i++) for (let j = i + 1; j < 11; j++) for (let l = j + 1; l < 11; l++) {
      if (concyclic4(pts[i], pts[j], pts[l], q)) cnt++;
    }
    blockers.push({ q, cnt });
  }
  blockers.sort((a, b) => a.cnt - b.cnt || a.q - b.q);
  const cnts = blockers.map((b) => b.cnt);
  // pairwise squared distance multiset
  const dhist = {};
  for (let i = 0; i < 11; i++) for (let j = i + 1; j < 11; j++) {
    const d = (px[pts[i]] - px[pts[j]]) ** 2 + (py[pts[i]] - py[pts[j]]) ** 2;
    dhist[d] = (dhist[d] || 0) + 1;
  }
  return {
    bbox: [minx, miny, maxx, maxy], bw: maxx - minx, bh: maxy - miny,
    border, corners, center, minBlock: cnts[0], blockSum: cnts.reduce((a, b) => a + b, 0),
    blockMultiset: cnts.join(','), dhistKey: Object.keys(dhist).map((k) => k + ':' + dhist[k]).sort((a, b) => parseInt(a) - parseInt(b)).join(' '),
  };
}
const feats = configs.map((c) => ({ ...c, f: features(c.pts) }));

// aggregate feature histograms
function hist(arr) { const h = {}; for (const v of arr) h[v] = (h[v] || 0) + 1; return h; }
console.log('bbox size (w x h) hist:', JSON.stringify(hist(feats.map((c) => c.f.bw + 'x' + c.f.bh))));
console.log('border count hist:', JSON.stringify(hist(feats.map((c) => c.f.border))));
console.log('corners hist:', JSON.stringify(hist(feats.map((c) => c.f.corners))));
console.log('center occupied hist:', JSON.stringify(hist(feats.map((c) => c.f.center))));
console.log('minBlock hist:', JSON.stringify(hist(feats.map((c) => c.f.minBlock))));
console.log('blockSum hist:', JSON.stringify(hist(feats.map((c) => c.f.blockSum))));
// per-orbit-size breakdown of key features
for (const os of [1, 2, 4, 8]) {
  const sub = feats.filter((c) => c.orbitSize === os);
  if (!sub.length) continue;
  console.log(`orbitSize=${os}: n=${sub.length}`, JSON.stringify({
    bbox: hist(sub.map((c) => c.f.bw + 'x' + c.f.bh)),
    border: hist(sub.map((c) => c.f.border)),
    corners: hist(sub.map((c) => c.f.corners)),
    center: hist(sub.map((c) => c.f.center)),
    minBlock: hist(sub.map((c) => c.f.minBlock)),
  }));
}
// distance multiset classes
console.log('dhist classes:', JSON.stringify(hist(feats.map((c) => c.f.dhistKey))).slice(0, 2000));
// blockMultiset classes
console.log('blockMultiset classes:', JSON.stringify(hist(feats.map((c) => c.f.blockMultiset))).slice(0, 2000));

// print a few representatives as ASCII boards
function board(pts) {
  const S = new Set(pts);
  const rows = [];
  for (let y = 0; y < N; y++) {
    let r = '';
    for (let x = 0; x < N; x++) r += S.has(y * N + x) ? '#' : '.';
    rows.push(r);
  }
  return rows.join('/');
}
const shown = new Set();
let shownCount = 0;
for (const c of feats) {
  if (shown.has(c.orbitKeys[0])) continue;
  shown.add(c.orbitKeys[0]); shownCount++;
  if (shownCount > 12) break;
  console.log(`orbit ${c.orbitKeys[0]} size=${c.orbitSize} stab=${c.stab.join('+') || '-'} bbox=${c.f.bbox} border=${c.f.border} corners=${c.f.corners} center=${c.f.center} minBlock=${c.f.minBlock} blockSum=${c.f.blockSum}`);
  console.log('  ' + board(c.pts));
}
fs.writeFileSync('/home/user/work/g10/n7/stranded11-features.json', JSON.stringify(feats.map((c) => ({
  pts: c.pts, orbitKeys: c.orbitKeys, orbitSize: c.orbitSize, stab: c.stab, f: c.f,
}))));
console.log('written stranded11-features.json');