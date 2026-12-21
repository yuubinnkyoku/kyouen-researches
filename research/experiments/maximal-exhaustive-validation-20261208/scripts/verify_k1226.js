// Third-implementation check of K1226's published witnesses (n7 k8, n8 k9)
// against our independently-verified rich-curve catalogs (catalog.js output,
// cross-verified by verify_catalog.py Fraction circumcenter route).
// Safety: no rich curve contains 4 stones. Maximality: every empty cell lies
// on at least one rich curve with exactly 3 stones.
const fs = require('fs');
function loadCat(p) { return JSON.parse(fs.readFileSync(p, 'utf8')).rich.map(c => c.pts); }
function check(name, N, idxSet, curves) {
  const S = new Set(idxSet);
  const bad = [];
  for (const c of curves) {
    let k = 0; for (const p of c) if (S.has(p)) k++;
    if (k >= 4) bad.push(c);
  }
  const uncovered = [];
  for (let p = 0; p < N * N; p++) {
    if (S.has(p)) continue;
    let ok = false;
    for (const c of curves) {
      if (!c.includes(p)) continue;
      let k = 0; for (const q of c) if (S.has(q)) k++;
      if (k === 3) { ok = true; break; }
    }
    if (!ok) uncovered.push(p);
  }
  console.log(`${name}: stones=${idxSet.length} safe=${bad.length === 0} maximal=${uncovered.length === 0}` +
    (bad.length ? ' UNSAFE_CURVES=' + JSON.stringify(bad) : '') +
    (uncovered.length ? ' UNCOVERED=' + JSON.stringify(uncovered) : ''));
  return bad.length === 0 && uncovered.length === 0;
}
const c7 = loadCat('output/catalog_n7.json');
const c8 = loadCat('output/catalog_n8.json');
const xy = (N, pts) => pts.map(([x, y]) => x + N * y).sort((a, b) => a - b);
let all = true;
// K1226 claim 1: n7 k8 witness
all &= check('n7k8-main', 7, xy(7, [[3,2],[5,2],[1,3],[5,3],[6,3],[0,4],[2,4],[3,4]]), c7);
// K1226 claim 2: n8 k9 witnesses (two non-equivalent orbits)
all &= check('n8k9-w1', 8, xy(8, [[7,0],[7,1],[0,2],[2,2],[7,2],[0,3],[1,3],[0,6],[1,7]]), c8);
all &= check('n8k9-w2', 8, xy(8, [[6,2],[2,3],[6,3],[7,3],[2,4],[3,4],[4,4],[1,5],[2,5]]), c8);
// K1226 census leaders of interest (index form already)
all &= check('n7k8-rot2leader', 7, [3,6,14,19,29,34,42,45], c7);
all &= check('n7k8-nocollin1', 7, [10,12,15,20,25,27,42,45], c7);
all &= check('n7k8-nocollin2', 7, [10,12,14,23,39,40,45,46], c7);
console.log(all ? 'ALL K1226 WITNESS CHECKS PASS' : 'SOME CHECKS FAILED');
