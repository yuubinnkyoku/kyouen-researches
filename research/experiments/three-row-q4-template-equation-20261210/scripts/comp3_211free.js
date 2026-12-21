// comp3_211free.js: for the (2,3,3) profile family —
//  (1) verify the exhibited comp3 example with det4zero (true circles),
//  (2) scan small m for (2,3,3) unions containing NO valid 211
//      (211 = 2+1+1 concyclic, pair row any of the 3 rows).
// If a 211-free U exists, a 211-driver counter (the (2,2,3) schema) is
// INCOMPLETE for (2,3,3) and a 220-branch is mandatory.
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
// (1) verify the exhibited example
const ex = { rows: [[0, 1], [0, 1, 2], [0, 1, 2]] };
const sq = [[[0,0],[1,0],[0,1],[1,1]], [[0,1],[2,1],[0,2],[2,2]], [[1,1],[2,1],[1,2],[2,2]]];
console.log('example 220s det4zero:', sq.map(p => det4zero(p)).join(','));
const uSet = new Set(); for (const p of sq) for (const q of p) uSet.add(q[0] + ',' + q[1]);
console.log('example union size:', uSet.size, '(expect 8)');
// (2) scan for 211-free (2,3,3) U's
const mLo = parseInt(process.env.MMIN || '4', 10), mHi = parseInt(process.env.MMAX || '9', 10);
const perms = [[2,3,3],[3,2,3],[3,3,2]];
for (let m = mLo; m <= mHi; m++) {
  let nU = 0, nFree = 0; const freeEx = [];
  const combos = (k) => { const res = []; const rec = (s, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = s; i < m; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); } }; rec(0, []); return res; };
  const C2 = combos(2), C3 = combos(3);
  for (const p of perms) for (const r0 of (p[0]===2?C2:C3)) for (const r1 of (p[1]===2?C2:C3)) for (const r2 of (p[2]===2?C2:C3)) {
    const rows = [r0, r1, r2]; nU++;
    let has211 = false;
    for (let R = 0; R < 3 && !has211; R++) {
      const S = R === 0 ? 1 : 0, T = R === 2 ? 1 : 2; // other two rows
      const others = [0,1,2].filter(x => x !== R);
      const pr = pairsOf(rows[R]);
      for (const [p1, p2] of pr) for (const s1 of rows[others[0]]) for (const s2 of rows[others[1]]) {
        if (det4zero([[p1, R], [p2, R], [s1, others[0]], [s2, others[1]]])) { has211 = true; break; }
      }
    }
    if (!has211) { nFree++; if (freeEx.length < 3) freeEx.push(JSON.stringify(rows)); }
  }
  console.log('m=' + m, 'U=' + nU, '211-free=' + nFree, freeEx.join(' '));
}
function pairsOf(a){const r=[];for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)r.push([a[i],a[j]]);return r;}
