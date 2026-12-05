// brute_q6.js <m> <sigma> — COMPLETE from-scratch enumeration of ALL maximal
// safe q=6 configurations on 4 x m at exactly sigma stones.  No catalog, no
// arrangement decomposition, no L4: builds every circle and line of the board
// from scratch (Fraction-free integer circumcenters via BigInt rationals are
// avoided by using the *squared-distance comparison* trick: points are
// cocircular iff same circumcenter; we compute centers as exact rationals with
// Number pairs (num/den) using the determinant formula, then group by the
// normalized rational key).  Safety: no circle and no line holds >= 6 stones.
// Maximality: every empty cell's row has exactly 5 stones OR some circle
// (any circle, ANY size) through it holds exactly 5 stones.
// Output: JSON with count and sorted row-lists, compared against the census.
'use strict';
const fs = require('fs');
const m = parseInt(process.argv[2]), sigma = parseInt(process.argv[3]);
const pts = [];
for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
const N = pts.length;
// gcd
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; };
// all circles: group triples by exact rational circumcenter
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
  // radius^2 as exact rational: ((ax*dd-ux_n)^2 + (ay*dd-uy_n)^2) / dd^2
  const rn = (ax * dd - ux_n) ** 2 + (ay * dd - uy_n) ** 2;
  const rd = dd * dd;
  const g2 = gcd(rn, rd) || 1;
  const key = `${ux_n}/${dd},${uy_n}/${dd},${rn / g2}/${rd / g2}`;
  if (!ckey.has(key)) ckey.set(key, []);
  const arr = ckey.get(key); if (arr.indexOf(a) < 0) arr.push(a);
  if (arr.indexOf(b) < 0) arr.push(b);
  if (arr.indexOf(c) < 0) arr.push(c);
}
// full point sets per circle
const circleSets = [];
for (const [key, idxs] of ckey) {
  const [uxs, uys] = key.split(',');
  const [ux_n, ux_d] = uxs.split('/').map(Number);
  const [uy_n, uy_d] = uys.split('/').map(Number);
  const full = [];
  for (let i = 0; i < N; i++) {
    const [x, y] = pts[i];
    // (x - ux)^2 + (y - uy)^2 == r2 where r2 from first point
    const a = idxs[0]; const [ax, ay] = pts[a];
    // compare (x-ux)^2+(y-uy)^2 with (ax-ux)^2+(ay-uy)^2 using rationals:
    // lhs = ((x*ux_d - ux_n)^2 * uy_d^2 + (y*uy_d - uy_n)^2 * ux_d^2) * (ux_d^2*uy_d^2)... simpler: cross-multiply
    const lxn = x * ux_d - ux_n, lxd = ux_d;
    const lyn = y * uy_d - uy_n, lyd = uy_d;
    const rxn = ax * ux_d - ux_n;
    const ryn = ay * uy_d - uy_n;
    const lhs = lxn * lxn * lyd * lyd + lyn * lyn * lxd * lxd;
    const rhs = rxn * rxn * lyd * lyd + ryn * ryn * lxd * lxd;
    if (lhs === rhs) full.push(i);
  }
  circleSets.push(full);
}
// all lines: direction-normalized pairs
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
const lineSets = [...lkey.values()];
const pc16 = new Uint8Array(65536);
for (let i = 1; i < 65536; i++) pc16[i] = pc16[i >> 1] + (i & 1);
const pop = x => pc16[x & 65535] + pc16[x >>> 16];
// bitmask per circle/line + membership lists per point
const circMask = circleSets.map(s => s.reduce((acc, i) => acc | (1 << i), 0));
const lineMask = lineSets.map(s => s.reduce((acc, i) => acc | (1 << i), 0));
// circles through each point (any size)
const thru = Array.from({ length: N }, () => []);
circleSets.forEach((s, ci) => s.forEach(i => thru[i].push(ci)));
const rowOf = i => pts[i][1];
// enumerate all sigma-subsets
const results = [];
const idx = Array(sigma).fill(0);
let count = 0, safe_count = 0;
function rec(start, k, mask) {
  if (k === sigma) {
    count++;
    // safety
    let safe = true;
    for (const cm of circMask) { if (pop(mask & cm) >= 6) { safe = false; break; } }
    if (safe) for (const lm of lineMask) { if (pop(mask & lm) >= 6) { safe = false; break; } }
    if (!safe) return;
    safe_count++;
    // maximality (all circles version)
    const rowCount = [0, 0, 0, 0];
    for (let i = 0; i < N; i++) if (mask & (1 << i)) rowCount[rowOf(i)]++;
    outer: for (let e = 0; e < N; e++) {
      if (mask & (1 << e)) continue;
      if (rowCount[rowOf(e)] === 5) continue;
      for (const ci of thru[e]) if (pop(mask & circMask[ci]) === 5) continue outer;
      return; // not maximal
    }
    const rows = [[], [], [], []];
    for (let i = 0; i < N; i++) if (mask & (1 << i)) rows[rowOf(i)].push(pts[i][0]);
    results.push(JSON.stringify(rows));
    return;
  }
  for (let i = start; i < N - (sigma - k - 1); i++) {
    idx[k] = i;
    rec(i + 1, k + 1, mask | (1 << i));
  }
}
rec(0, 0, 0);
results.sort();
const out = { brute: `m${m}_s${sigma}`, enumerated: count, safe: safe_count, maximal_safe: results.length, rows: results };
console.log(JSON.stringify({ brute: `m${m}_s${sigma}`, enumerated: count, safe: safe_count, maximal_safe: results.length }));
fs.writeFileSync(`out/brute_m${m}_s${sigma}.json`, JSON.stringify(out));
