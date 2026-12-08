// make_warm37_2718.js — warm starts for (2,7,18) T=37 from published m=17 36-witnesses.
// Embeds the B(2,7,17) witness into B(2,7,18) (id-preserving: id = x + 2*(y+7z),
// z < 17 < 18) and adds ONE point so that the K1755 necessary conditions hold:
//   - add to a size-1 row  -> profile (9,5,0), Sum2 = 32
//   - add to a size-2 row  -> profile (10,3,1), Sum2 = 33
//   - add to a size-3/0 row impossible (size 4 breaks the move set; size-0 row
//     would need 15 nonempty rows > R = 14)
// New pair sums must be <= U = 33 and distinct from all used Sum2 sums.
// Emits one JSON warm file per candidate (anneal_2bm_any2.js WARM_FILE format).
'use strict';
const fs = require('fs');
const [inp, outPrefix] = process.argv.slice(2);
const w = JSON.parse(fs.readFileSync(inp, 'utf8'));
const b = 7, m = 18, U = 2 * m - 3; // 33
const ids = (w.witness ?? w).slice();
const rowOf = (p) => (p % 2) * b + ((p >> 1) % b);
const zOf = (p) => Math.floor(p / (2 * b));
const pid = (x, y, z) => x + 2 * (y + b * z);

const rows = Array.from({ length: 2 * b }, () => []);
for (const p of ids) rows[rowOf(p)].push(zOf(p));
const used = new Set();
for (const zs of rows) for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) used.add(zs[i] + zs[j]);

let n = 0;
for (let r = 0; r < 2 * b; r++) {
  const zs = rows[r];
  if (zs.length !== 1 && zs.length !== 2) continue;
  for (let z = 0; z < m; z++) {
    if (zs.includes(z)) continue;
    const newSums = zs.map(t => t + z);
    if (newSums.some(s => s > U || used.has(s))) continue;
    const nid = pid(Math.floor(r / b), r % b, z);
    const cand = ids.concat([nid]).sort((x, y) => x - y);
    fs.writeFileSync(outPrefix + '_' + n + '.json', JSON.stringify({ box: [2, b, m], target: 37, witness: cand,
      source: 'warm from ' + inp.split('/').pop() + ' + 1 point (row ' + r + ', z=' + z + ')' }, null, 1));
    n++;
  }
}
console.log(JSON.stringify({ input: inp, used_sum2: used.size, warm_candidates: n }));
