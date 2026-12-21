// repair.js: exhaustive 1-move and pruned 2-move repair from a near-witness config.
// Usage: node repair.js W M Q config.json
// config.json: {"stones": [[x,y],...]}  (safe, few unblocked cells)
'use strict';
const fs = require('fs');
const { buildCensus } = require('./engine.js');
const { Search, moveOk } = require('./sa.js');

const [W, M, Q, file] = process.argv.slice(2);
const w = +W, m = +M, q = +Q;
const stones0 = JSON.parse(fs.readFileSync(file, 'utf8')).stones;
const cen = buildCensus(w, m, q);
const S = new Search(cen);
for (const [x, y] of stones0) S.addStone(y * m + x);
S.recomputeAll();
console.log('start E:', S.energy(), 'viol:', S.violations, 'unblocked:', S.unblockedEmpty);

function unblockedCells() {
  const un = [];
  for (let c = 0; c < cen.N; c++) if (!S.occ[c] && S.blockedBy[c] === 0) un.push(c);
  return un;
}
function empties() { const e = []; for (let c = 0; c < cen.N; c++) if (!S.occ[c]) e.push(c); return e; }
// candidate repair targets blocking cell u: empty points on census curves through u
// with exactly q-2 stones (adding one stone there makes q-1 -> blocks u)
function blockers(u) {
  const set = new Set();
  for (const ci of cen.cellCurves[u]) {
    if (S.cnt[ci] === q - 2) for (const p of cen.curvePts[ci]) if (!S.occ[p]) set.add(p);
  }
  return set;
}

const t0 = Date.now();
let witness = null;
// ---- 1-move exhaustive ----
const E0 = S.stones.slice();
const EMP = empties();
let n1 = 0;
outer1:
for (const s of E0) {
  for (const e of EMP) {
    if (S.occ[e] || !moveOk(S, s, e, q)) continue;
    S.removeStone(s); S.addStone(e); n1++;
    if (S.energy() === 0) { witness = S.stones.slice(); break outer1; }
    S.removeStone(e); S.addStone(s);
  }
}
console.log('1-move tried:', n1, 'ms:', Date.now() - t0);
if (witness) { console.log('WITNESS-1MOVE ' + JSON.stringify(witness.map(c => [c % m, Math.floor(c / m)]))); process.exit(0); }

// ---- 2-move pruned ----
let n2 = 0, nOuter = 0;
outer2:
for (const s1 of E0) {
  for (const e1 of EMP) {
    if (S.occ[e1] || !moveOk(S, s1, e1, q)) continue;
    S.removeStone(s1); S.addStone(e1);
    const E1 = S.energy();
    if (E1 === 0) { witness = S.stones.slice(); break outer2; }
    const v1 = S.violations, u1 = S.unblockedEmpty;
    if (v1 === 0 && u1 >= 1 && u1 <= 3) {
      nOuter++;
      const U1 = unblockedCells();
      // candidate e2: must block every u in U1 (each needs a cnt==q-2 curve through u containing e2)
      let cand = null;
      for (const u of U1) {
        const b = blockers(u);
        if (cand === null) cand = b; else { const inter = new Set(); for (const x of cand) if (b.has(x)) inter.add(x); cand = inter; }
        if (cand.size === 0) break;
      }
      if (cand && cand.size > 0) {
        const stonesNow = S.stones.slice();
        for (const e2 of cand) {
          for (const s2 of stonesNow) {
            if (s2 === e2 || S.occ[e2] || !moveOk(S, s2, e2, q)) continue;
            S.removeStone(s2); S.addStone(e2); n2++;
            if (S.energy() === 0) { witness = S.stones.slice(); break outer2; }
            S.removeStone(e2); S.addStone(s2);
          }
        }
      }
    }
    S.removeStone(e1); S.addStone(s1);
  }
}
console.log('2-move outer-eligible:', nOuter, 'inner tried:', n2, 'ms:', Date.now() - t0);
if (witness) console.log('WITNESS-2MOVE ' + JSON.stringify(witness.map(c => [c % m, Math.floor(c / m)])));
else console.log('NO REPAIR within 2 moves');