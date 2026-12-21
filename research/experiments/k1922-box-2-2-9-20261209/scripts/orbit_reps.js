// orbit_reps.js — 箱の点の等長変換軌道代表を列挙（downset DP用）
'use strict';
function points(a, b, c) {
  const pts = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) for (let z = 0; z < c; z++) pts.push([x, y, z]);
  return pts;
}
function isometries(dims) {
  const [a, b, c] = dims, out = [];
  const perms = [[0,1,2]];
  if (a === b) perms.push([1,0,2]);
  if (a === c) perms.push([2,1,0]);
  if (b === c) perms.push([0,2,1]);
  for (const pi of perms) {
    // check perm keeps dims
    const d = [dims[pi[0]], dims[pi[1]], dims[pi[2]]];
    if (d[0] !== a || d[1] !== b || d[2] !== c) continue;
    for (let fl = 0; fl < 8; fl++) {
      out.push((p) => {
        const q = [p[pi[0]], p[pi[1]], p[pi[2]]];
        return q.map((v, i) => (fl >> i) & 1 ? dims[pi[i]] - 1 - v : v);
      });
    }
  }
  return out;
}
const dims = process.argv.slice(2, 5).map(Number);
const pts = points(...dims);
const sigs = isometries(dims);
const seen = new Set();
const reps = [];
for (const p of pts) {
  const key = p.join(",");
  if (seen.has(key)) continue;
  reps.push(p);
  for (const sig of sigs) seen.add(sig(p).join(","));
}
console.log(JSON.stringify({ dims, group_order: sigs.length, n: pts.length, orbit_reps: reps, n_reps: reps.length }));
