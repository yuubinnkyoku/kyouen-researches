// surgery_ext_2813.js — complete enumeration of the (1 removal + 2 additions)
// edit shell around a base witness: all target-size sets reachable from the
// base by removing exactly 1 point and adding exactly 2, restricted to sets
// satisfying the K1755/K1759 necessary conditions (row size <= 3; all
// within-row pair sums globally distinct in [1, 2m-3]).
//
// Rigor: every SAFE set in this shell satisfies the necessary conditions, so
// the enumeration is complete for safety claims within the shell. Violations
// are counted against the catalog via quadIdx: base is safe, so any violated
// quad must contain >= 1 added point (quads avoiding added points sit inside
// base minus the removed point, a subset of the safe base).
//
// Usage: node surgery_ext_2813.js <catalog.json> <basewitness.json> <outprefix>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const w = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const OUT = process.argv[4] || 'surgery';
const [a, b, m] = cat.box;
const R = 2 * b;
const U = 2 * m - 3;
const base = w.witness ?? w;
const pid = (x, y, z) => x + 2 * (y + b * z);
const rowOf = p => (p % 2) * b + (Math.floor(p / 2) % b);
const zOf = p => Math.floor(p / (2 * b));

// base rows
const baseRows = Array.from({ length: R }, () => []);
for (const p of base) baseRows[rowOf(p)].push(zOf(p));
for (const zs of baseRows) zs.sort((x, y) => x - y);
const baseSet = new Set(base);

// quad index
const quadIdx = Array.from({ length: cat.n_points }, () => []);
cat.quads.forEach((q, qi) => q.forEach(p => quadIdx[p].push(qi)));

function violOf(added, inSet) {
  // base is safe and the removed point is absent, so every violated quad
  // contains at least one added point; scan only those quads.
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
for (const prem of base) {
  const r = rowOf(prem), zrem = zOf(prem);
  const rows = baseRows.map(zs => zs.slice());
  const idx = rows[r].indexOf(zrem);
  rows[r].splice(idx, 1);
  // used sums after removal
  const used = new Set();
  for (const zs of rows) for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) used.add(zs[i] + zs[j]);
  const free = [];
  for (let s = 1; s <= U; s++) if (!used.has(s)) free.push(s);
  const addOptions = (rr, zs, freeSet) => {
    const opts = [];
    for (let z = 0; z < m; z++) {
      if (zs.includes(z)) continue;
      let ok = true;
      for (const zo of zs) if (!freeSet.has(z + zo)) { ok = false; break; }
      if (ok) opts.push(z);
    }
    return opts;
  };
  for (let r1 = 0; r1 < R; r1++) {
    if (rows[r1].length > 2) continue;
    for (let r2 = r1; r2 < R; r2++) {
      if (rows[r2].length > 2) continue;
      if (r1 === r2 && rows[r1].length > 1) continue;
      const freeSet = new Set(free);
      for (const z1 of addOptions(r1, rows[r1], freeSet)) {
        const ns1 = rows[r1].map(zo => z1 + zo);
        const rem2 = new Set(free); ns1.forEach(s => rem2.delete(s));
        const zs2 = (r1 === r2) ? rows[r2].concat([z1]) : rows[r2];
        for (const z2 of addOptions(r2, zs2, rem2)) {
          const p1 = pid(Math.floor(r1 / b), r1 % b, z1);
          const p2 = pid(Math.floor(r2 / b), r2 % b, z2);
          if (baseSet.has(p1) || baseSet.has(p2)) continue;
          const setIds = base.filter(p => p !== prem).concat([p1, p2]);
          const key = setIds.slice().sort((x, y) => x - y).join(',');
          if (seenSets.has(key)) continue;
          seenSets.add(key);
          const inSet = new Set(setIds);
          results.push({ removed: prem, added: [p1, p2], witness: setIds.slice().sort((x, y) => x - y), violated: violOf([p1, p2], inSet) });
        }
      }
    }
  }
}
results.sort((x, y) => x.violated - y.violated || x.witness[0] - y.witness[0]);
const safe = results.filter(c => c.violated === 0);
console.error('base size ' + base.length + ' -> target ' + (base.length + 1));
console.error('candidates: ' + results.length + '  safe: ' + safe.length);
for (const c of results.slice(0, 12)) console.error('  -' + c.removed + ' +[' + c.added.join(',') + '] viol=' + c.violated);
if (safe.length) for (const c of safe) console.error('  SAFE: -' + c.removed + ' +[' + c.added.join(',') + ']');
fs.writeFileSync(OUT + '_surgery.json', JSON.stringify({ box: cat.box, base, n_candidates: results.length, n_safe: safe.length, results }, null, 1));
