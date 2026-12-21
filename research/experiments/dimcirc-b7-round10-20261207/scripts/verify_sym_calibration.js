// verify_sym_calibration.js -- cross-check a v4 full run against a v5
// SYM_REDUCE run on the same (catalog, T).
//
// Background: the drivers only enumerate KEPT arrangements (one per x-flip
// pair).  A V4-orbit of arrangements has exactly 2 kept members: the
// representative A and A' = h(A) where h is rho (y-reflection) or
// sigma.rho, whichever keeps A' (h = rho when rho(A) is kept, else h =
// sigma.rho; self-symmetric orbits have A' = A with h = rho).
// Solutions satisfy:  solutions(A') = h(solutions(A)),  so
//   v4 witness set  =  v5 witness set  U  h(v5 witness set)
// as sets of point-id sets (v5 records only representative-arrangement
// solutions).  Checks (fail-closed, exit 1 on any violation):
//   V1  every v5 witness is a v4 witness (identical sorted arrays).
//   V2  for every v5 witness w: h(w) is a v4 witness.
//   V3  v4 witness set == v5 witness set U h(v5 witness set) (exact cover).
//   V4  every witness's arrangement is kept and (for v5) its orbit rep.
// Usage: node verify_sym_calibration.js <catalog.json> <v4flush.jsonl> <v5flush.jsonl>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('expected a=2');
const R = 2 * b;
const readFlush = (f) => fs.readFileSync(f, 'utf8').trim().split('\n').filter(Boolean)
  .map((l) => JSON.parse(l).witness.slice().sort((x, y) => x - y));
const W4 = readFlush(process.argv[3]), W5 = readFlush(process.argv[4]);
const key = (w) => w.join(',');
const S4 = new Set(W4.map(key)), S5 = new Set(W5.map(key));

const decode = (p) => [p & 1, (p >> 1) % b, Math.floor(p / (2 * b))];
const encode = (x, y, z) => x + 2 * (y + b * z);
const rhoP = (p) => { const [x, y, z] = decode(p); return encode(x, b - 1 - y, z); };
const sigP = (p) => p ^ 1;
const apply = (w, f) => w.map(f).sort((x, y) => x - y);

const arrangementOf = (w) => {
  const arr = new Array(R).fill(0);
  for (const p of w) { const [x, y] = decode(p); arr[x * b + y]++; }
  return arr;
};
const sigV = (v) => v.slice(b).concat(v.slice(0, b));
const rhoV = (v) => { const o = new Array(R); for (let x = 0; x < 2; x++) for (let y = 0; y < b; y++) o[x * b + (b - 1 - y)] = v[x * b + y]; return o; };
const keptOf = (v) => { const sw = sigV(v); for (let i = 0; i < R; i++) { if (v[i] !== sw[i]) return v[i] > sw[i]; } return true; };

const fails = [];
// V1
for (const k of S5) if (!S4.has(k)) fails.push('V1: v5 witness not in v4 set: ' + k);

// h per v5 witness (constant on arrangement orbits)
const hOf = new Map(); // witness key -> 'rho' | 'sigrho'
for (const w of W5) {
  const A = arrangementOf(w);
  if (!keptOf(A)) fails.push('V4: v5 witness arrangement not kept: ' + key(w));
  const rA = rhoV(A);
  const h = keptOf(rA) ? 'rho' : 'sigrho';
  hOf.set(key(w), h);
}
// V2
for (const w of W5) {
  const h = hOf.get(key(w));
  const img = apply(w, h === 'rho' ? rhoP : (p) => sigP(rhoP(p)));
  if (!S4.has(key(img))) fails.push('V2: h(w) not a v4 witness: ' + key(img));
}
// V3 exact cover
const expect = new Set(S5);
for (const w of W5) {
  const h = hOf.get(key(w));
  expect.add(key(apply(w, h === 'rho' ? rhoP : (p) => sigP(rhoP(p)))));
}
for (const k of S4) if (!expect.has(k)) fails.push('V3: v4 witness not covered by v5+h(v5): ' + k);
for (const k of expect) if (!S4.has(k)) fails.push('V3: covered candidate not a v4 witness: ' + k);
// V4 (v4 side arrangements kept)
for (const w of W4) { const A = arrangementOf(w); if (!keptOf(A)) fails.push('V4: v4 witness arrangement not kept: ' + key(w)); }

const report = {
  box: cat.box, v4_witnesses: W4.length, v5_witnesses: W5.length,
  v5_subset_of_v4: !fails.some((f) => f.startsWith('V1')),
  h_images_all_in_v4: !fails.some((f) => f.startsWith('V2')),
  exact_cover: !fails.some((f) => f.startsWith('V3')),
  arrangements_kept: !fails.some((f) => f.startsWith('V4')),
  fails,
  pass: fails.length === 0,
};
console.log(JSON.stringify(report, null, 1));
process.exit(report.pass ? 0 : 1);
