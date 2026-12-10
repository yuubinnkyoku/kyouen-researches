// fprime_surface.js: characterize ALL non-template (2,2,2) classes (f' family)
// via two Pell-type surfaces.
//  Type M ("02="): rows 0,2 identical pair {a,b}; row1 = {p,T-p}; T != S=a+b.
//    Atoms R=1 (2-point row = row1): off-diagonal matching (a,b),(b,a) valid
//    iff (2a-T)^2 + (2b-T)^2 = 2u^2 - 8, u = T-2p. per-U comp1 = 1.
//  Type O ("12=" odd row0 / "01=" odd row2): equal-sum rows {x1,x2},{y1,y2},
//    odd row {p,T-p}. Atoms R=0/R=2: 2X^2 - Y^2 = u^2 + 8 (X=2x-T, Y=2y-T),
//    matching constraint x-diff = 2*(y-diff) (row nearer odd row has 2x diff).
// Verify: every dumped class satisfies its surface equation; count classes.
'use strict';
const fs = require('fs');
const d = JSON.parse(fs.readFileSync('output/classes_54.json', 'utf8'));
const nt = [];
for (const e of d) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  if (prof !== '2,2,2' || e.c[3] > 0) continue;
  nt.push({ ...e, rows: rows.map(r => r.split(',').map(Number)) });
}
console.log('non-template (2,2,2) classes:', nt.length);
let okM = 0, badM = 0, okO = 0, badO = 0, other = 0;
const perU = [];
for (const e of nt) {
  const S = e.rows.map(p => p[0] + p[1]);
  const eqs = [[0,1],[0,2],[1,2]].filter(([i,j]) => S[i] === S[j]);
  const c1perU = e.c[1] / (54 - e.span);
  const c0perU = e.c[0] / (54 - e.span);
  perU.push(e.span + ':c0=' + c0perU + ',c1=' + c1perU);
  if (eqs.length === 1 && eqs[0][0] === 0 && eqs[0][1] === 2) {
    // Type M: odd row 1, rows 0,2 equal sums. Check identical pairs + surface.
    const [a, b] = e.rows[0];
    const same = e.rows[0].join() === e.rows[2].join();
    const T = S[1], p = Math.min(...e.rows[1]), u = T - 2 * p;
    const lhs = (2*a-T)**2 + (2*b-T)**2, rhs = 2*u*u - 8;
    if (same && lhs === rhs) okM++; else { badM++; console.log('BAD M:', e.cls, 'same=' + same, lhs, rhs); }
  } else if (eqs.length === 1) {
    // Type O: odd row k = the row not in eqs
    const k = [0,1,2].find(r => !eqs[0].includes(r));
    // atoms: 2-point row = k; x,y in the two equal rows. R=k relation.
    // R=0: 2X^2-Y^2 = u^2+8 with X=2x-T (x in row1), Y=2y-T (y in row2)
    // R=2: 2Y^2-X^2 = u^2+8 with x in row0, y in row1
    // R=1 impossible here (odd row would be 1 -> Type M)
    const T = S[k], p = Math.min(...e.rows[k]), u = T - 2 * p;
    // the two equal rows i<j (not k)
    const [i, j] = eqs[0];
    // try both assignments of (x-row, y-row): for R=0: x in row1,y in row2; R=2: x in row0,y in row1
    let found = false, diag = '';
    for (const [xr, yr] of [[i, j], [j, i]]) {
      // surface: depends on k: R=0 -> 2X^2-Y^2=u^2+8 ; R=2 -> 2Y^2-X^2=u^2+8
      // general: coefficient 2 on the coordinate whose row is "between" ... just test both forms
      for (const form of ['2X-Y', '2Y-X']) {
        // check perfect matching (x1,y1),(x2,y2) and (x1,y2),(x2,y1)
        const Xs = e.rows[xr].map(x => 2*x - T), Ys = e.rows[yr].map(y => 2*y - T);
        const f = (X, Y) => form === '2X-Y' ? 2*X*X - Y*Y : 2*Y*Y - X*X;
        const m1 = f(Xs[0], Ys[0]) === u*u + 8 && f(Xs[1], Ys[1]) === u*u + 8;
        const m2 = f(Xs[0], Ys[1]) === u*u + 8 && f(Xs[1], Ys[0]) === u*u + 8;
        if (m1 || m2) { found = true; diag = form + (m1 && m2 ? ' both' : m1 ? ' m1' : ' m2'); break; }
      }
      if (found) break;
    }
    if (found) okO++; else { badO++; console.log('BAD O:', e.cls, 'odd row', k, 'S=' + S); }
  } else other++;
}
console.log('Type M: ok=' + okM + ' bad=' + badM);
console.log('Type O: ok=' + okO + ' bad=' + badO);
console.log('other (no single equal pair):', other);
// per-U counts distribution
const dist = new Map();
for (const s of perU) dist.set(s, (dist.get(s) || 0) + 1);
console.log('per-U counts:', Array.from(dist).map(([k,v]) => v + 'x[' + k + ']').join(' '));
