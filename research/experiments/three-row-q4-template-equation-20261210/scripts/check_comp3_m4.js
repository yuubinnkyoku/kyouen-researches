// brute-force: all 220 (chord) atoms at m=4, all 3-subsets, union profile (2,2,2)
'use strict';
function enumerate220(m) {
  const atoms = [];
  for (let r = 0; r < 3; r++) for (let s = r + 1; s < 3; s++)
    for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++)
      for (let c = 0; c < m; c++) for (let d = c + 1; d < m; d++)
        if (a + b === c + d) atoms.push({ rows: [r, s], pts: [[a, r], [b, r], [c, s], [d, s]] });
  return atoms;
}
const m = 4;
const atoms = enumerate220(m);
console.log('n220 at m=4:', atoms.length);
let cnt = 0;
const list = [];
for (let i = 0; i < atoms.length; i++) for (let j = i + 1; j < atoms.length; j++) for (let k = j + 1; k < atoms.length; k++) {
  const u = new Set();
  for (const a of [atoms[i], atoms[j], atoms[k]]) for (const p of a.pts) u.add(p[0] + ',' + p[1]);
  const rc = [0, 0, 0];
  for (const p of u) rc[Number(p.split(',')[1])]++;
  if (rc[0] === 2 && rc[1] === 2 && rc[2] === 2) { cnt++; list.push([atoms[i].pts, atoms[j].pts, atoms[k].pts]); }
}
console.log('comp3 triples (union (2,2,2)) at m=4:', cnt);
for (const t of list) console.log('  ' + t.map(a => a.map(p => p.join(',')).join('|')).join('  '));
