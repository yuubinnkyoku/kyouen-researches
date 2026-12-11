// span2_enum.js: complete enumeration of the 27 normalized span-2 (2,2,3)
// assignments (K2104: explain n(2)=26 for the (2,2,3) family).
// A span-2 normalized (2,2,3) row choice is: one row = {0,1,2} (the 3-row,
// 3 positions), the other two rows each one of {0,1},{0,2},{1,2} (9 ordered
// pairs) => 27 assignments. counter223 at m=3 sees exactly 26 classes, so
// exactly one assignment has NO covering atom-triple. This script finds it
// and counts covering triples for all 27, using the same atom logic as
// counter233.js (211 via det4zero VSET-free direct check, 220 via equal
// column sums + det4zero validation).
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

const PAIRS = [[0, 1], [0, 2], [1, 2]];
function main() {
  let noCov = [], results = [];
  for (let pos3 = 0; pos3 < 3; pos3++) {
    for (const pA of PAIRS) for (const pB of PAIRS) {
      const rows = [0, 1, 2].map(r => r === pos3 ? [0, 1, 2] : null);
      let idx = 0;
      for (let r = 0; r < 3; r++) if (r !== pos3) rows[r] = (idx++ === 0 ? pA : pB);
      // atoms: 211 candidates (pair in one row + 1 pt in each other row),
      // 220 candidates (2+2 in two rows, validated equal-sum + det4zero)
      const atoms = []; // {mask, w}
      const pts = [];
      for (let r = 0; r < 3; r++) for (const c of rows[r]) pts.push([c, r]);
      const n = pts.length;
      const id = (r, c) => { for (let i = 0; i < n; i++) if (pts[i][0] === c && pts[i][1] === r) return i; return -1; };
      for (let R = 0; R < 3; R++) {
        const o1 = R === 0 ? 1 : 0, o2 = R === 2 ? 1 : 2;
        const rR = rows[R];
        for (let i = 0; i < rR.length; i++) for (let j = i + 1; j < rR.length; j++)
          for (const s1 of rows[o1]) for (const s2 of rows[o2])
            if (det4zero([[rR[i], R], [rR[j], R], [s1, o1], [s2, o2]]))
              atoms.push({ mask: (1 << id(R, rR[i])) | (1 << id(R, rR[j])) | (1 << id(o1, s1)) | (1 << id(o2, s2)), w: 0 });
      }
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
        const ri = rows[i], rj = rows[j];
        for (let a = 0; a < ri.length; a++) for (let b = a + 1; b < ri.length; b++)
          for (let c = 0; c < rj.length; c++) for (let d = c + 1; d < rj.length; d++)
            if (ri[a] + ri[b] === rj[c] + rj[d] && det4zero([[ri[a], i], [ri[b], i], [rj[c], j], [rj[d], j]]))
              atoms.push({ mask: (1 << id(i, ri[a])) | (1 << id(i, ri[b])) | (1 << id(j, rj[c])) | (1 << id(j, rj[d])), w: 1 });
      }
      const full = (1 << n) - 1;
      let cov = 0, cov3 = 0;
      for (let x = 0; x < atoms.length; x++) for (let y = x + 1; y < atoms.length; y++) for (let z = y + 1; z < atoms.length; z++)
        if ((atoms[x].mask | atoms[y].mask | atoms[z].mask) === full) { cov++; if (atoms[x].w + atoms[y].w + atoms[z].w === 3) cov3++; }
      const name = 'pos3=' + pos3 + ' rows=' + rows.map(r => '{' + r.join(',') + '}').join('/');
      results.push({ name, cov, cov3, atoms: atoms.length });
      if (cov === 0) noCov.push(name);
    }
  }
  console.log('27 assignments enumerated; covering-triple counts:');
  for (const r of results) console.log(r.name + ' atoms=' + r.atoms + ' cov=' + r.cov + ' cov3=' + r.cov3);
  console.log('assignments with NO covering triple (' + noCov.length + '):');
  for (const n of noCov) console.log('  ' + n);
  console.log('total covering triples over all 27 = ' + results.reduce((a, r) => a + r.cov, 0));
}
main();
