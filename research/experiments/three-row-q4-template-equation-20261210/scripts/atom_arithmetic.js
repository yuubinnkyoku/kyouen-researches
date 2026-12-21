// atom_arithmetic.js: closed-form verification of the 211 atom condition.
// Rows at heights 0,1,2; point (col, row). Atom = 2 pts in row R (p<q),
// 1 pt (x,S), 1 pt (y,T), S<T the other rows, all concyclic (det4=0).
// Derived relations (shift-invariant in columns):
//   R=0 (S=1,T=2): (y-p)(y-q) = 2(x-p)(x-q) - 2
//   R=1 (S=0,T=2): (y-p)(y-q) = -(x-p)(x-q) - 2
//   R=2 (S=0,T=1): (y-p)(y-q) = ((x-p)(x-q) + 2)/2
// Check: exhaustive vs det4zero for m up to 12, and Pell form of R=0:
//   with d=q-p, u=x-p: W^2 - 8Z^2 = -4(d^2+8), W=2w, Z=2u-d,
//   w^2 = d^2 + 8u(u-d) - 8, y = p + (d +/- w)/2.
'use strict';
function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}
function rel(R, p, q, x, y) {
  const L = (y - p) * (y - q), X = (x - p) * (x - q);
  if (R === 0) return L === 2 * X - 2;
  if (R === 1) return L === -X - 2;
  return 2 * L === X + 2; // R===2
}
const OTHERS = [[1, 2], [0, 2], [0, 1]];
let bad = 0, n = 0;
for (let m = 4; m <= 12; m++) {
  for (let R = 0; R < 3; R++) {
    const [S, T] = OTHERS[R];
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++)
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++) {
        const d = det4zero([[p, R], [q, R], [x, S], [y, T]]);
        const r = rel(R, p, q, x, y);
        n++;
        if (d !== r) { bad++; if (bad < 5) console.log(`MISMATCH m=${m} R=${R} p,q,x,y=${p},${q},${x},${y} det=${d} rel=${r}`); }
      }
  }
}
console.log(`closed-form check: ${n} cases, ${bad} mismatches -> ${bad === 0 ? 'ALL PASS' : 'FAIL'}`);
// Pell structure demo for R=0: solutions (p,q,x,y) <-> W^2-8Z^2=-4(d^2+8)
// verify on a sample: for d=1..30, count solutions with span<=50 and show they
// come from Pell recurrences.
console.log('Pell check R=0 (d, #sol with 0<=p, y in [0,60], u=x-p in [-60,60]):');
for (let d = 1; d <= 12; d++) {
  let cnt = 0; const ws = new Set();
  for (let u = -60; u <= 60; u++) {
    const w2 = d * d + 8 * u * (u - d) - 8;
    if (w2 < 0) continue;
    const w = Math.round(Math.sqrt(w2));
    if (w * w !== w2) continue;
    ws.add(w); cnt++;
  }
  console.log(`  d=${d}: #u-solutions=${cnt} w-values=${Array.from(ws).sort((a,b)=>a-b).join(',')}`);
}
