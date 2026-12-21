'use strict';
// row4_witness.js — SAT-side structure of a row: rediscover a witness
// at T by DFS through the (R)+(S)-valid space with quad pruning,
// verify it with BOTH ablib predicates (authority), and report its column
// profile, pair-sum usage (SC) vs the Lemma S budget 2b-3, and slack.
// Independent rediscovery = cross-check of published witnesses.
// Usage: node row4_witness.js <a> <b> <T> [outPrefix]
const fs = require('fs');
const path = require('path');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a = +process.argv[2];
const b = +process.argv[3];
const T = +process.argv[4];
const outPrefix = process.argv[5] || (a + 'x' + b + '_at' + T);
const n = a * b;
if (n > 32) { console.error('n > 32 not supported'); process.exit(2); }
const kmax = Math.min(3, b);

const { P, quads } = genQuads2d(a, b);
// triggers for incremental kill detection: trigAll[p] = list of 3-masks of
// the other points of every quad containing p
const trigAll = Array.from({ length: n }, () => []);
for (const [i, j, k, l] of quads) {
  trigAll[i].push((1 << j) | (1 << k) | (1 << l));
  trigAll[j].push((1 << i) | (1 << k) | (1 << l));
  trigAll[k].push((1 << i) | (1 << j) | (1 << l));
  trigAll[l].push((1 << i) | (1 << j) | (1 << k));
}

const colSubsets = [];
for (let x = 0; x < a; x++) {
  const list = [];
  for (let m = 0; m < (1 << b); m++) {
    const pts = [];
    for (let y = 0; y < b; y++) if (m & (1 << y)) pts.push(y);
    if (pts.length > kmax) continue;
    const sums = [];
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) sums.push(pts[i] + pts[j]);
    let sumMask = 0;
    for (const s of sums) sumMask |= 1 << (s - 1);
    let mask = 0;
    for (const y of pts) mask |= 1 << (x * b + y);
    list.push({ size: pts.length, pts, sums, sumMask, mask });
  }
  list.sort((p, q) => p.size - q.size);
  colSubsets.push(list);
}

let witnessCols = null, nodes = 0;
function dfs(x, count, usedSums, placed, cols) {
  if (witnessCols) return;
  nodes++;
  if (x === a) {
    if (count === T) witnessCols = cols.map(c => ({ size: c.size, pts: c.pts.slice(), sums: c.sums.slice() }));
    return;
  }
  for (const sub of colSubsets[x]) {
    if (count + sub.size > T) break;
    if (count + sub.size + (a - 1 - x) * kmax < T) continue;
    if (sub.sumMask & usedSums) continue;
    // incremental kill check against the COMBINED mask (placed | new column):
    // quads with 2+ points in the new column must also be caught here.
    // (3+1 is never forbidden, 4+0 excluded by profile; 2+2 concircular is
    // excluded by the sum filter, but the check is uniform anyway.)
    let dead = false;
    const combined = placed | sub.mask;
    for (const y of sub.pts) {
      const i = x * b + y;
      for (const t of trigAll[i]) if ((t & combined) === t) { dead = true; break; }
      if (dead) break;
    }
    if (dead) continue;
    cols.push(sub);
    dfs(x + 1, count + sub.size, usedSums | sub.sumMask, placed | sub.mask, cols);
    cols.pop();
    if (witnessCols) return;
  }
}
dfs(0, 0, 0, 0, []);

if (!witnessCols) {
  const out = { a, b, T, witness: null, nodes };
  fs.writeFileSync(path.join(__dirname, '..', 'output', 'w_' + outPrefix + '.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out));
  process.exit(0);
}

// verify with both ablib predicates (full C(T,4) sweep)
const pts2 = [];
for (let x = 0; x < a; x++) for (const y of witnessCols[x].pts) pts2.push([x, y, 0]);
let viol = 0;
for (let i = 0; i < pts2.length; i++) for (let j = i + 1; j < pts2.length; j++)
  for (let k = j + 1; k < pts2.length; k++) for (let l = k + 1; l < pts2.length; l++)
    if (forbidden4(pts2[i], pts2[j], pts2[k], pts2[l]) || forbidden4_rat(pts2[i], pts2[j], pts2[k], pts2[l])) viol++;
const SC = witnessCols.reduce((s, c) => s + c.sums.length, 0);
const allSums = witnessCols.flatMap(c => c.sums);
const distinctSums = new Set(allSums).size === allSums.length;
const profile = witnessCols.map(c => c.size).sort((p, q) => q - p).join('+');
const out = {
  a, b, T, nodes,
  witness: pts2.map(p => [p[0], p[1]]),
  profile, SC, budget: 2 * b - 3, slack: (2 * b - 3) - SC,
  pairSumsDistinct: distinctSums,
  ablibViolations: viol,
};
fs.writeFileSync(path.join(__dirname, '..', 'output', 'w_' + outPrefix + '.json'), JSON.stringify(out, null, 1));
console.log(JSON.stringify({ a, b, T, nodes, profile, SC, budget: 2 * b - 3, slack: out.slack, pairSumsDistinct: distinctSums, ablibViolations: viol, witness: out.witness }, null, 1));
