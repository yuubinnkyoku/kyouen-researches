// surgery_ext_k.js — complete enumeration of the (1 removal + K additions)
// edit shell around a base witness (generalization of surgery_ext_2813.js to
// arbitrary K). All target-size sets reachable from the base by removing
// exactly 1 point and adding exactly K, restricted to sets satisfying the
// K1755/K1759 necessary conditions (row size <= 3; all within-row pair sums
// globally distinct in [1, 2m-3]).
//
// Rigor: every SAFE set in the shell satisfies the necessary conditions, so
// the enumeration is complete for safety claims within the shell. Violations
// are counted via quadIdx over the added points only (base is safe; quads
// avoiding added points sit inside base minus the removed point).
//
// Usage: node surgery_ext_k.js <catalog.json> <basewitness.json> <K> <outprefix>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const w = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const K = parseInt(process.argv[4], 10);
const OUT = process.argv[5] || 'surgeryk';
const [a, b, m] = cat.box;
const R = 2 * b;
const U = 2 * m - 3;
const base = w.witness ?? w;
const pid = (x, y, z) => x + 2 * (y + b * z);
const rowOf = p => (p % 2) * b + (Math.floor(p / 2) % b);
const zOf = p => Math.floor(p / (2 * b));

const baseRows = Array.from({ length: R }, () => []);
for (const p of base) baseRows[rowOf(p)].push(zOf(p));
for (const zs of baseRows) zs.sort((x, y) => x - y);
const baseSet = new Set(base);

const quadIdx = Array.from({ length: cat.n_points }, () => []);
cat.quads.forEach((q, qi) => q.forEach(p => quadIdx[p].push(qi)));

function violOf(added, inSet) {
  let v = 0;
  const seen = new Set();
  for (const p of added) {
    for (const qi of quadIdx[p]) {
      if (seen.has(qi)) continue;
      seen.add(qi);
      const q = cat.quads[qi];
      let c = 0;
      for (const pp of q) c += inSet.has(pp) ? 1 : 0;
      if (c === 4) v++;
    }
  }
  return v;
}

const results = [];
const seenSets = new Set();
let nCombos = 0;

// sequential addition enumeration: rows = current row contents (mutable copy),
// freeSet = remaining free sums, chosen = added points so far, lastRow = row
// index of the last addition (rows are processed in nondecreasing order to
// avoid permutation duplicates).
function enumerateAdds(rows, freeArr, chosen, startRow) {
  const freeSet = new Set(freeArr);
  if (chosen.length === K) {
    nCombos++;
    const setIds = base.filter(p => p !== curPrem).concat(chosen);
    const key = setIds.slice().sort((x, y) => x - y).join(',');
    if (seenSets.has(key)) return;
    seenSets.add(key);
    const inSet = new Set(setIds);
    results.push({ removed: curPrem, added: chosen.slice(), witness: setIds.slice().sort((x, y) => x - y), violated: violOf(chosen, inSet) });
    return;
  }
  for (let r = startRow; r < R; r++) {
    if (rows[r].length > 2) continue;
    // same row can be picked again only if it stays <= 3 total, i.e. at most
    // (3 - rows[r].length) additions to it; the length check below plus the
    // sequential structure handles it: re-picking r is allowed while
    // rows[r].length <= 2 at each step.
    for (let z = 0; z < m; z++) {
      if (rows[r].includes(z)) continue;
      let ok = true;
      for (const zo of rows[r]) if (!freeSet.has(z + zo)) { ok = false; break; }
      if (!ok) continue;
      const newSums = rows[r].map(zo => z + zo);
      const nf = new Set(freeArr); // freeArr is an array here
      // rebuild freeSet minus newSums
      for (const s of newSums) nf.delete(s);
      const oldZs = rows[r];
      rows[r] = oldZs.concat([z]).sort((x, y) => x - y);
      const p = pid(Math.floor(r / b), r % b, z);
      if (!baseSet.has(p)) {
        chosen.push(p);
        enumerateAdds(rows, [...nf], chosen, r);
        chosen.pop();
      }
      rows[r] = oldZs;
    }
  }
}

let curPrem = -1;
for (const prem of base) {
  curPrem = prem;
  const r = rowOf(prem), zrem = zOf(prem);
  const rows = baseRows.map(zs => zs.slice());
  const idx = rows[r].indexOf(zrem);
  rows[r].splice(idx, 1);
  const used = new Set();
  for (const zs of rows) for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) used.add(zs[i] + zs[j]);
  const free = [];
  for (let s = 1; s <= U; s++) if (!used.has(s)) free.push(s);
  enumerateAdds(rows, free, [], 0);
}
results.sort((x, y) => x.violated - y.violated || x.witness[0] - y.witness[0]);
const safe = results.filter(c => c.violated === 0);
console.error('base size ' + base.length + ' -> target ' + (base.length - 1 + K) + '  K=' + K);
console.error('combos: ' + nCombos + '  distinct candidates: ' + results.length + '  safe: ' + safe.length);
for (const c of results.slice(0, 10)) console.error('  -' + c.removed + ' +[' + c.added.join(',') + '] viol=' + c.violated);
if (safe.length) for (const c of safe) console.error('  SAFE: -' + c.removed + ' +[' + c.added.join(',') + ']');
fs.writeFileSync(OUT + '_surgery.json', JSON.stringify({ box: cat.box, base, K, n_candidates: results.length, n_safe: safe.length, results }, null, 1));
