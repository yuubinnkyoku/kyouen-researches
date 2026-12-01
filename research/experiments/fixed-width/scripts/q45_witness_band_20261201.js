#!/usr/bin/env node
// Independent verification of deficient maximal safe sets on the 4xm, q=5 board.
// Board: integer lattice (x,y), 0<=x<m, 0<=y<4. Forbidden: 5 points on one circle or line.
// Checks: (1) all rows have <=4 stones (q-point row capacity),
//         (2) safety: no 5 stones cocircular (5 collinear impossible: horizontal rows <=4,
//             non-horizontal lines meet the 4 rows in <=4 points),
//         (3) maximality: every blank point (x,y) is blocked: its row is full (4 stones)
//             or some circle through (x,y) already carries >=4 stones.
// Output: one JSON line per witness {m, stones, ok, rows}, then a summary.
'use strict';
function circle3(p1, p2, p3) {
  const [x1, y1] = p1, [x2, y2] = p2, [x3, y3] = p3;
  const A = x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2);
  if (A === 0) return null;
  const r1 = x1 * x1 + y1 * y1, r2 = x2 * x2 + y2 * y2, r3 = x3 * x3 + y3 * y3;
  const a = y1 * (r2 - r3) + y2 * (r3 - r1) + y3 * (r1 - r2);
  const b = x1 * (r3 - r2) + x2 * (r1 - r3) + x3 * (r2 - r1);
  const c = r1 * (y2 * x3 - x2 * y3) + r2 * (x1 * y3 - y1 * x3) + r3 * (y1 * x2 - x1 * y2);
  return [A, a, b, c];
}
function onC(cir, x, y) { return cir[0]*(x*x+y*y) + cir[1]*x + cir[2]*y + cir[3] === 0; }
function verify(m, rows) {
  const stones = [];
  for (let y = 0; y < 4; y++) {
    if (rows[y].length > 4) return { ok: false, why: 'row capacity' };
    for (const x of rows[y]) { if (x < 0 || x >= m) return { ok:false, why:'x range'}; stones.push([x, y]); }
  }
  const n = stones.length;
  if (n >= 16) return { ok: false, why: 'not deficient' };
  // distinct circles through stone triples
  const circ = [];
  const seen = new Set();
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
    const cir = circle3(stones[i], stones[j], stones[k]);
    if (!cir) continue;
    const key = cir.join('|');
    if (!seen.has(key)) { seen.add(key); circ.push(cir); }
  }
  // safety: no circle with >=5 stones
  for (const cir of circ) {
    let cnt = 0;
    for (const [x, y] of stones) if (onC(cir, x, y)) cnt++;
    if (cnt >= 5) return { ok: false, why: 'unsafe circle ' + cnt };
  }
  // maximality
  const occ = new Set(stones.map(p => p[0] + ',' + p[1]));
  const rc = rows.map(r => r.length);
  for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) {
    if (occ.has(x + ',' + y)) continue;
    if (rc[y] >= 4) continue;
    let blocked = false;
    for (const cir of circ) {
      if (!onC(cir, x, y)) continue;
      let cnt = 0;
      for (const p of stones) if (onC(cir, p[0], p[1])) cnt++;
      if (cnt >= 4) { blocked = true; break; }
    }
    if (!blocked) return { ok: false, why: `addable blank (${x},${y})` };
  }
  return { ok: true, stones: n };
}
// witness table: outer-row deficient (dy=0), profile (3,4,4,4), 15 stones, m=8..19
const W = {
8:[[6,0,7],[6,7,4,2],[7,1,2,5],[3,1,7,2]],
9:[[0,7,1],[2,3,1,8],[4,5,0,3],[8,5,6,4]],
10:[[2,0,7],[4,2,0,3],[8,0,9,5],[3,4,7,8]],
11:[[3,1,7],[4,3,5,7],[6,7,10,1],[9,4,7,5]],
12:[[11,8,5],[1,7,3,10],[4,9,3,0],[9,6,2,4]],
13:[[5,8,6],[11,1,8,2],[6,9,2,11],[3,1,4,9]],
14:[[2,12,4],[13,11,9,4],[11,0,12,4],[13,10,3,6]],
15:[[1,11,7],[11,12,5,4],[5,2,3,12],[11,6,4,5]],
16:[[13,4,10],[6,13,2,9],[14,10,5,3],[7,6,11,4]],
17:[[13,10,8],[8,1,5,12],[11,14,5,10],[12,11,8,7]],
18:[[12,5,17],[11,15,4,12],[11,14,3,12],[10,5,11,9]],
19:[[4,0,9],[16,6,9,5],[13,12,9,3],[10,9,5,6]],
};
// supplementary: inner-row deficient (dy=1), profile (4,3,4,4), 15 stones
const WI = {
9:[[7,0,2,5],[3,6,1],[2,1,7,4],[6,4,0,8]],
10:[[7,8,2,3],[0,9,2],[5,7,4,6],[6,9,5,2]],
11:[[8,6,9,3],[2,3,5],[4,10,1,2],[0,2,5,8]],
12:[[4,3,9,8],[0,1,7],[2,4,7,1],[7,4,6,11]],
13:[[3,8,11,10],[10,0,11],[9,12,3,7],[5,4,7,8]],
14:[[9,4,10,6],[7,8,6],[13,1,5,7],[10,3,4,6]],
15:[[5,12,3,2],[5,10,3],[10,11,4,14],[5,3,12,6]],
16:[[5,12,7,6],[3,5,4],[5,3,12,4],[11,3,2,1]],
17:[[4,10,6,3],[7,5,4],[6,9,0,12],[9,5,4,10]],
};
// supplementary: outer 14-stone (a=2), profile (2,4,4,4)
const W14 = {
8:[[4,7],[4,0,5,6],[1,2,3,0],[6,1,5,7]],
9:[[2,8],[6,8,0,5],[1,5,0,2],[2,7,3,0]],
10:[[0,4],[9,4,1,8],[5,8,2,0],[7,2,3,8]],
11:[[7,1],[3,7,9,10],[8,5,1,10],[1,4,9,3]],
12:[[4,3],[4,0,2,9],[2,1,4,7],[11,10,5,7]],
13:[[9,3],[3,4,1,8],[10,5,3,4],[7,6,1,8]],
14:[[11,10],[6,13,10,3],[12,6,5,1],[3,4,12,2]],
15:[[1,9],[1,12,7,9],[9,7,12,3],[4,7,6,5]],
16:[[1,0],[13,2,1,7],[4,9,3,8],[6,1,7,5]],
};
function runGroup(name, tab) {
  let allok = true;
  for (const ms of Object.keys(tab)) {
    const m = +ms, rows = tab[ms];
    const v = verify(m, rows);
    const ok = v.ok === true && v.stones === rows.flat().length;
    if (!ok) allok = false;
    console.log(JSON.stringify({ group: name, m, stones: rows.flat().length, ok, detail: v }));
  }
  return allok;
}
// supplementary: 12-stone m=11 witnesses (dy=0 / dy=1 empty row), profile (0,4,4,4)
const W12 = {
11:[[],[1,8,9,4],[4,9,2,6],[2,6,7,5]],
};
const W12b = {
11:[[9,1,6,4],[],[1,8,9,2],[6,4,7,3]],
};
const okA = runGroup('outer15', W);
const okB = runGroup('inner15', WI);
const okC = runGroup('outer14', W14);
const okD = runGroup('small12', W12);
const okE = runGroup('small12b', W12b);
console.log(JSON.stringify({ all_ok: okA && okB && okC && okD && okE }));
