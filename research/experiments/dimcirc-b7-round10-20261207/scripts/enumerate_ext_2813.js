// enumerate_extensions.js — free-sum-filter enumeration of k-point extensions
// (k = 1, 2) of a base witness embedded in a catalog board, restricted to sets
// satisfying the K1755/K1759 necessary conditions (row size <= 3 [4 in a row
// are collinear]; all within-row pair sums globally distinct in [1, 2m-3]
// [equal sums on two parallel rows = concyclic quad]).
//
// Second implementation of verify_w34_brute.js (which scans ALL C(n,k) supersets
// with no free-sum reasoning). The two must produce identical candidate lists
// and violation counts.
//
// Usage: node enumerate_extensions.js <catalog.json> <basewitness.json> <outprefix>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const w = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const OUT = process.argv[4] || 'ext';
const [a, b, m] = cat.box;
const R = 2 * b;
const U = 2 * m - 3;
const ids = w.witness ?? w;
const pid = (x, y, z) => x + 2 * (y + b * z);

const rows = Array.from({ length: R }, () => []);
for (const p of ids) rows[(p % 2) * b + (Math.floor(p / 2) % b)].push(Math.floor(p / (2 * b)));
for (const zs of rows) zs.sort((p, q) => p - q);
const used = new Set();
for (const zs of rows) for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) used.add(zs[i] + zs[j]);
const free = [];
for (let s = 1; s <= U; s++) if (!used.has(s)) free.push(s);

function violations(setIds) {
  const s = new Uint8Array(cat.n_points);
  for (const p of setIds) s[p] = 1;
  let v = 0;
  for (const q of cat.quads) { let c = 0; for (const p of q) c += s[p]; if (c === 4) v++; }
  return v;
}
function addOptions(r, zs, freeSet) {
  const opts = [];
  for (let z = 0; z < m; z++) {
    if (zs.includes(z)) continue;
    let ok = true;
    for (const zo of zs) if (!freeSet.has(z + zo)) { ok = false; break; }
    if (ok) opts.push(z);
  }
  return opts;
}

const seen1 = new Set(), k1 = [];
for (let r = 0; r < R; r++) {
  if (rows[r].length > 2) continue;
  const freeSet = new Set(free);
  for (const z1 of addOptions(r, rows[r], freeSet)) {
    const p1 = pid(Math.floor(r / b), r % b, z1);
    if (seen1.has(p1)) continue; seen1.add(p1);
    const set = ids.concat([p1]).sort((x, y) => x - y);
    k1.push({ added: [p1], row: r, z: z1, witness: set, violated: violations(set) });
  }
}
const seen2 = new Set(), k2 = [];
for (let r1 = 0; r1 < R; r1++) {
  if (rows[r1].length > 2) continue;
  for (let r2 = r1; r2 < R; r2++) {
    if (rows[r2].length > 2) continue;
    if (r1 === r2 && rows[r1].length > 1) continue;
    const freeSet = new Set(free);
    for (const z1 of addOptions(r1, rows[r1], freeSet)) {
      const ns1 = rows[r1].map(zo => z1 + zo);
      const rem = new Set(free); ns1.forEach(s => rem.delete(s));
      const zs2 = (r1 === r2) ? rows[r2].concat([z1]) : rows[r2];
      for (const z2 of addOptions(r2, zs2, rem)) {
        const p1 = pid(Math.floor(r1 / b), r1 % b, z1);
        const p2 = pid(Math.floor(r2 / b), r2 % b, z2);
        const key = Math.min(p1, p2) + ':' + Math.max(p1, p2);
        if (seen2.has(key)) continue; seen2.add(key);
        const set = ids.concat([p1, p2]).sort((x, y) => x - y);
        k2.push({ added: [p1, p2], witness: set, violated: violations(set) });
      }
    }
  }
}
k1.sort((x, y) => x.violated - y.violated || x.added[0] - y.added[0]);
k2.sort((x, y) => x.violated - y.violated || x.added[0] - y.added[0]);
console.error('base size ' + ids.length + '  used sums ' + used.size + '/' + U + '  free ' + JSON.stringify(free));
console.error('k=1 candidates: ' + k1.length + '  safe: ' + k1.filter(c => c.violated === 0).length);
for (const c of k1) console.error('  +' + c.added[0] + ' (row ' + c.row + ', z=' + c.z + ') viol=' + c.violated);
console.error('k=2 candidates: ' + k2.length + '  safe: ' + k2.filter(c => c.violated === 0).length);
fs.writeFileSync(OUT + '_ext.json', JSON.stringify({ box: cat.box, base: ids, free_sums: free, k1: k1, k2: k2 }, null, 1));
