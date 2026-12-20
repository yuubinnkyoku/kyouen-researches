// root_children_count.js -- run the exact-replay solve for one root and report
// ONLY the root's expanded direct children (stones==6 canonical keys), without
// writing the full DFS trace to disk. Because stones strictly increase along a
// DFS path, every stones==6 node visited by exactProp is a direct child of the
// 5-stone root; the number of DISTINCT stones==6 canonical keys is therefore
// the number of children the root expanded before its verdict was decided.
// Mechanism check for first-child convergence:
//   1 child  -> the first child decided the root (first child LOSS at AND root)
//   >1 children -> the first child did NOT refute (first child WIN), the root
//                  kept exploring and node counts diverge across shared-first-
//                  child roots.
// Usage: node root_children_count.js <lo> <hi>
'use strict';
const path = require('path');
const { Solver, buildCompletionTable } = require(path.join(__dirname, 'jsreplay.js'));
const { wob } = buildCompletionTable();
const orig = Solver.prototype.exactProp;
let children = new Map(); // canonicalKey -> first-visit index
let visits = 0;
Solver.prototype.exactProp = function (state, stones, legal, b) {
  if (stones === 6) {
    const kb = [0, 0, 0, 0];
    this.canonicalRow(state, kb);
    const k = (kb[0] >>> 0) + ',' + (kb[1] >>> 0) + ',' + (kb[2] >>> 0) + ',' + (kb[3] >>> 0);
    if (!children.has(k)) children.set(k, visits);
  }
  visits++;
  return orig.call(this, state, stones, legal, b);
};
const [, , loS, hiS] = process.argv;
const loB = BigInt(loS), hiB = BigInt(hiS);
const lo0 = Number(loB & 0xffffffffn), lo1 = Number((loB >> 32n) & 0xffffffffn);
const hi0 = Number(hiB & 0xffffffffn), hi1 = Number((hiB >> 32n) & 0xffffffffn);
const solver = new Solver(22, wob);
const r = solver.exactReplay(lo0, lo1, hi0, hi1, 5, 15000000);
console.log('res=' + r.res + ' nodes=' + r.nodes + ' rootChildren=' + children.size);
for (const [k, idx] of children) console.log('child ' + idx + ' ' + k);
