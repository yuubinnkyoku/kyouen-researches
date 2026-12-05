// brute_q6_m8.js <m> <sigma> [first] — COMPLETE from-scratch enumeration of ALL
// maximal safe q=6 configurations on 4 x m at exactly sigma stones.
// Same from-scratch geometry as the published brute_q6.js (mu-level census,
// four-row-q6-mu-level-census-20261205): every circle and line of the board
// rebuilt from exact integer/rational circumcenter keys; no catalog, no
// arrangement decomposition, no L4.
// Two changes, both calibrated against the original on m=6,7 (identical
// enumerated/safe/maximal_safe counts and row lists):
//  (1) safety and maximality are checked against >=6-point circles and
//      >=6-point lines only.  Equivalent because 6 concyclic stones lie on a
//      circle with >=6 board points, and a circle through an empty cell with
//      exactly 5 stones has >=6 board points; a line with 6 stones on 4 x m
//      must be horizontal (non-horizontal lines meet 4 rows in <=4 points),
//      and a blocking line through an empty cell with 5 stones must likewise
//      be its row.  This is what makes the C(32,14)=471,435,600 sweep for
//      m=8 tractable (~39 masks per subset instead of all ~600 circles).
//  (2) optional chunking by the lowest element: argv "first" forces the
//      smallest chosen index to be exactly `first`; the chunks
//      first=0..N-sigma partition all sigma-subsets exactly
//      (chunk f has C(N-1-f, sigma-1) subsets).
// Output: same JSON shape as brute_q6.js plus "first".
'use strict';
const fs = require('fs');
const m = parseInt(process.argv[2]), sigma = parseInt(process.argv[3]);
const first = process.argv.length > 4 ? parseInt(process.argv[4]) : -1;
const pts = [];
for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
const N = pts.length;
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; };
// all circles: group triples by exact rational circumcenter (as published)
const ckey = new Map();
for (let a = 0; a < N; a++) for (let b = a + 1; b < N; b++) for (let c = b + 1; c < N; c++) {
  const [ax, ay] = pts[a], [bx, by] = pts[b], [cx, cy] = pts[c];
  const d = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay);
  if (d === 0) continue;
  const d2 = 2 * d;
  let ux_n = (ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by);
  let uy_n = (ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax);
  let g = gcd(gcd(ux_n, d2), gcd(uy_n, d2)) || 1;
  ux_n /= g; uy_n /= g; const dd = d2 / g;
  const rn = (ax * dd - ux_n) ** 2 + (ay * dd - uy_n) ** 2;
  const rd = dd * dd;
  const g2 = gcd(rn, rd) || 1;
  const key = `${ux_n}/${dd},${uy_n}/${dd},${rn / g2}/${rd / g2}`;
  if (!ckey.has(key)) ckey.set(key, []);
  const arr = ckey.get(key); if (arr.indexOf(a) < 0) arr.push(a);
  if (arr.indexOf(b) < 0) arr.push(b);
  if (arr.indexOf(c) < 0) arr.push(c);
}
const circleSets = [];
for (const [key, idxs] of ckey) {
  const [uxs, uys] = key.split(',');
  const [ux_n, ux_d] = uxs.split('/').map(Number);
  const [uy_n, uy_d] = uys.split('/').map(Number);
  const full = [];
  for (let i = 0; i < N; i++) {
    const [x, y] = pts[i];
    const a = idxs[0]; const [ax, ay] = pts[a];
    const lxn = x * ux_d - ux_n, lxd = ux_d;
    const lyn = y * uy_d - uy_n, lyd = uy_d;
    const rxn = ax * ux_d - ux_n;
    const ryn = ay * uy_d - uy_n;
    const lhs = lxn * lxn * lyd * lyd + lyn * lyn * lxd * lxd;
    const rhs = rxn * rxn * lyd * lyd + ryn * ryn * lxd * lxd;
    if (lhs === rhs) full.push(i);
  }
  if (full.length >= 6) circleSets.push(full);   // >=6-point circles only
}
// all lines: direction-normalized pairs (as published); keep >=6-point lines
const lkey = new Map();
for (let a = 0; a < N; a++) for (let b = a + 1; b < N; b++) {
  let dx = pts[b][0] - pts[a][0], dy = pts[b][1] - pts[a][1];
  const g = gcd(dx, dy) || 1; dx /= g; dy /= g;
  if (dy < 0 || (dy === 0 && dx < 0)) { dx = -dx; dy = -dy; }
  const c = dx * pts[a][1] - dy * pts[a][0];
  const key = `${dx},${dy},${c}`;
  if (!lkey.has(key)) lkey.set(key, []);
  const arr = lkey.get(key); if (arr.indexOf(a) < 0) arr.push(a);
  if (arr.indexOf(b) < 0) arr.push(b);
}
const lineSets = [...lkey.values()].filter(s => s.length >= 6);
const pc16 = new Uint8Array(65536);
for (let i = 1; i < 65536; i++) pc16[i] = pc16[i >> 1] + (i & 1);
const pop = x => pc16[x & 65535] + pc16[x >>> 16];
const circMask = circleSets.map(s => s.reduce((acc, i) => acc | (1 << i), 0));
const lineMask = lineSets.map(s => s.reduce((acc, i) => acc | (1 << i), 0));
const thru = Array.from({ length: N }, () => []);
circleSets.forEach((s, ci) => s.forEach(i => thru[i].push(ci)));
const rowOf = i => pts[i][1];
const results = [];
let count = 0, safe_count = 0;
function rec(start, k, mask) {
  if (k === sigma) {
    count++;
    let safe = true;
    for (let ci = 0; ci < circMask.length; ci++) if (pop(mask & circMask[ci]) >= 6) { safe = false; break; }
    if (safe) for (let li = 0; li < lineMask.length; li++) if (pop(mask & lineMask[li]) >= 6) { safe = false; break; }
    if (!safe) return;
    safe_count++;
    const rowCount = [0, 0, 0, 0];
    for (let i = 0; i < N; i++) if (mask & (1 << i)) rowCount[rowOf(i)]++;
    outer: for (let e = 0; e < N; e++) {
      if (mask & (1 << e)) continue;
      if (rowCount[rowOf(e)] === 5) continue;
      for (const ci of thru[e]) if (pop(mask & circMask[ci]) === 5) continue outer;
      return;
    }
    const rows = [[], [], [], []];
    for (let i = 0; i < N; i++) if (mask & (1 << i)) rows[rowOf(i)].push(pts[i][0]);
    results.push(JSON.stringify(rows));
    return;
  }
  if (k === 0 && first >= 0) { rec(first + 1, 1, mask | (1 << first)); return; }
  for (let i = start; i < N - (sigma - k - 1); i++) rec(i + 1, k + 1, mask | (1 << i));
}
rec(0, 0, 0);
results.sort();
const out = { brute: `m${m}_s${sigma}`, first, enumerated: count, safe: safe_count, maximal_safe: results.length, rows: results };
console.log(JSON.stringify({ brute: `m${m}_s${sigma}`, first, enumerated: count, safe: safe_count, maximal_safe: results.length }));
fs.writeFileSync(`out/brute_m${m}_s${sigma}${first >= 0 ? '_f' + first : ''}.json`, JSON.stringify(out));
