// repair3.js: exhaustive pruned depth-D move-repair search from a near-witness config.
// Middle levels: all legal moves with resulting energy <= MAXE (and no violations);
// last level: candidate targets must lie on (q-2)-stone curves through every unblocked cell.
// Usage: node repair3.js W M Q config.json DEPTH MAXE
'use strict';
const fs = require('fs');
const { buildCensus } = require('./engine.js');
const { Search, moveOk } = require('./sa.js');

const [W, M, Q, file, DEPTH, MAXE] = process.argv.slice(2);
const w = +W, m = +M, q = +Q, depth = +DEPTH, maxE = +MAXE;
const stones0 = JSON.parse(fs.readFileSync(file, 'utf8')).stones;
const cen = buildCensus(w, m, q);
const S = new Search(cen);
for (const [x, y] of stones0) S.addStone(y * m + x);
S.recomputeAll();
console.log('start E:', S.energy());

let nodes = 0, witness = null;
const t0 = Date.now();

function unblockedCells() {
  const un = [];
  for (let c = 0; c < cen.N; c++) if (!S.occ[c] && S.blockedBy[c] === 0) un.push(c);
  return un;
}
function emptiesList() { const e = []; for (let c = 0; c < cen.N; c++) if (!S.occ[c]) e.push(c); return e; }

function lastLevel() {
  // candidate e: empty cells on (q-2)-stone census curves through EVERY unblocked cell
  const U = unblockedCells();
  if (U.length === 0 || U.length > 4) return;
  let cand = null;
  for (const u of U) {
    const b = new Set();
    for (const ci of cen.cellCurves[u]) if (S.cnt[ci] === q - 2) for (const p of cen.curvePts[ci]) if (!S.occ[p]) b.add(p);
    if (cand === null) cand = b;
    else { const inter = new Set(); for (const x of cand) if (b.has(x)) inter.add(x); cand = inter; }
    if (cand.size === 0) return;
  }
  const stonesNow = S.stones.slice();
  for (const e of cand) {
    for (const s of stonesNow) {
      if (s === e || S.occ[e] || !moveOk(S, s, e, q)) continue;
      S.removeStone(s); S.addStone(e); nodes++;
      if (S.energy() === 0) { witness = S.stones.slice(); return; }
      S.removeStone(e); S.addStone(s);
      if (witness) return;
    }
  }
}

function search(d) {
  if (witness) return;
  if (d === 1) { lastLevel(); return; }
  const stonesNow = S.stones.slice();
  const emp = emptiesList();
  for (const s of stonesNow) {
    for (const e of emp) {
      if (S.occ[e] || !moveOk(S, s, e, q)) continue;
      S.removeStone(s); S.addStone(e); nodes++;
      const E = S.energy();
      if (E === 0) { witness = S.stones.slice(); return; }
      if (S.violations === 0 && E <= maxE) search(d - 1);
      S.removeStone(e); S.addStone(s);
      if (witness) return;
    }
  }
}

search(depth);
console.log(JSON.stringify({ depth, nodes, ms: Date.now() - t0, found: !!witness }));
if (witness) console.log('WITNESS ' + JSON.stringify(witness.map(c => [c % m, Math.floor(c / m)])));
else console.log('NO REPAIR within ' + depth + ' moves');