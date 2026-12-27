'use strict';
// alleq-dist.js — ALL-EQ (w^a) zstar/dist table, data freeze (K3515).
// Extends K3513's ALL-EQ-3/4 data to a=3..8, w=2..8, s=w*a<=42
// (a=8: w<=5; a=7: w<=6; a=6: w<=7; a=5: w<=8; a<=4: w<=8).
// dist(w^a) = s - zstar, zstar = smallest z with collapse to the 2-token
// body ((a-1)w, w) on the whole band [zstar, s] (scanned down from s;
// complete per row, R<=s+z+n-2, K1312 T-CSUM).
// Frozen findings (conjectural patterns, DATA ONLY - no closed form
// claimed for even a>=6):
//   a=3: dist=2w-2 (w=2..8)          [K3513 confirm]
//   a=4: dist=2w-1 (w=2..8)          [K3513 confirm]
//   a=5: dist=2w-2[w odd] (w=2..8)
//   a=7: dist=2w-2[w odd] (w=2..6)
//   a=6: dist=2w EXCEPT (5,6)->9, (7,6)->13
//   a=8: dist=2w EXCEPT (3,8)->5
// Deterministic; per-family fresh engine (memory); fail-closed (asserts
// the frozen values).
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global.gc === 'function') global.gc();
  return e;
}
function zstarOf(H, X) {
  const s = X.reduce((a, b) => a + b, 0), m = X[X.length - 1], Y = [s - m, m], n = X.length;
  for (let z = s; z >= 0; z--) {
    const cap = s + z + n - 2;
    for (let R = 0; R <= cap; R++) if (H(R, X, z) !== H(R, Y, z)) return z + 1;
  }
  return 0;
}
const frozen = {
  '3': { 2: 2, 3: 4, 4: 6, 5: 8, 6: 10, 7: 12, 8: 14 },
  '4': { 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15 },
  '5': { 2: 4, 3: 4, 4: 8, 5: 8, 6: 12, 7: 12, 8: 16 },
  '6': { 2: 4, 3: 6, 4: 8, 5: 9, 6: 12, 7: 13 },
  '7': { 2: 4, 3: 4, 4: 8, 5: 8, 6: 12 },
  '8': { 2: 4, 3: 5, 4: 8, 5: 10 },
};
const table = {};
let FAIL = false;
for (const aS of Object.keys(frozen)) {
  const a = parseInt(aS);
  table[aS] = {};
  for (const wS of Object.keys(frozen[aS])) {
    const w = parseInt(wS);
    const { H } = freshEngine();
    const X = Array(a).fill(w);
    const zs = zstarOf(H, X), s = w * a;
    const dist = s - zs;
    table[aS][wS] = dist;
    if (dist !== frozen[aS][wS]) { FAIL = true; console.error('FREEZE MISMATCH a=' + a + ' w=' + w + ' got ' + dist + ' want ' + frozen[aS][wS]); }
    console.log('(' + w + '^' + a + ') s=' + s + ' zstar=' + zs + ' dist=' + dist);
  }
}
const out = { table, frozen, verdict: FAIL ? 'FAIL' : 'ALL-PASS' };
require('fs').writeFileSync(__dirname + '/output/alleq-dist.json', JSON.stringify(out, null, 1));
console.log(FAIL ? 'VERdict: FAIL' : 'VERdict: ALL-PASS');
if (FAIL) process.exit(1);
