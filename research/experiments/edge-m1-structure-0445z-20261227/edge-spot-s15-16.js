'use strict';
// edge-spot-s15-16.js — EDGE-M1 structure spot battery, s=15,16 complete
// (K3515). Same laws as verify.js C1, beyond its s=6..14 range.
// Deterministic; per-s fresh engine (memory); fail-closed.
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global.gc === 'function') global.gc();
  return e;
}
function isOdd(x) { return x % 2 !== 0; }
function partitionsHas1(s) {
  const out = [];
  function rec(rem, maxP, cur) {
    if (rem === 0) { if (cur.length >= 3 && cur.includes(1) && !cur.every(t => t === 1)) out.push(cur.slice()); return; }
    for (let p = Math.min(rem, maxP); p >= 1; p--) { cur.push(p); rec(rem - p, p, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
const out = {};
let FAIL = false;
for (const s of [15, 16]) {
  const { H } = freshEngine();
  let fams = 0, pts = 0, fail = 0, zeroDev = 0;
  let endOK = 0, contigOK = 0, valsOK = 0, startOK = 0;
  for (const X of partitionsHas1(s)) {
    const n = X.length, z = s - 3, cap = s + z + n - 2;
    fams++;
    const d = [], vals = new Set();
    for (let R = 0; R <= cap; R++) {
      pts++;
      const hx = H(R, X, z), hy = H(R, [s - 1, 1], z);
      if (hx !== hy) { d.push(R); vals.add(hx + '/' + hy); }
    }
    if (!d.length) { zeroDev++; continue; }
    fail++;
    if (d.every(x => isOdd(x)) && d.every((x, i) => i === 0 || x - d[i - 1] === 2)) contigOK++;
    if (d[d.length - 1] === 2 * s - 3) endOK++;
    if ([...vals].every(vv => vv === (s % 2) + '/2')) valsOK++;
    if (isOdd(d[0]) && d[0] >= s + 1 + (s % 2) && d[0] <= 2 * s - 3) startOK++;
  }
  out['s' + s] = { fams, pts, fail, zeroDev, contiguousOddBlock: contigOK, endAt2sMinus3: endOK, valuesSmP2: valsOK, startBounds: startOK };
  console.log('s=' + s, JSON.stringify(out['s' + s]));
  if (!(zeroDev === 0 && contigOK === fail && endOK === fail && valsOK === fail && startOK === fail)) FAIL = true;
}
out.verdict = FAIL ? 'FAIL' : 'ALL-PASS';
require('fs').writeFileSync(__dirname + '/output/edge-spot-s15-16.json', JSON.stringify(out, null, 1));
console.log(FAIL ? 'VERdict: FAIL' : 'VERdict: ALL-PASS');
if (FAIL) process.exit(1);
