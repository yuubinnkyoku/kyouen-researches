// diag333_exceptions.js: individual per-U of the three exceptional diagonal
// classes (t,s) in {(1,2),(1,3),(2,3)} — the ONLY diagonal classes with 211
// atoms (Theorem D211). Per-U is a class constant (fixed 9-point grid), so
// these values complete the universal diagonal closed forms:
//   comp_c^diag(m) = sum_s (m-s) * dB_c(s)
//     dB_c(2) = perU_c(1,2),  dB_c(3) = perU_c(1,3) + perU_c(2,3),
//     dB_c(s) = (0,0,0,6)*(s-1) for s >= 4   [D211: no 211 atoms]
// Cross-checks: (a) per-U sums match published dB rows (0,8,20,6)/(0,40,64,12)
// (b) comp3 == 6 per class (row-pair counting lemma) (c) 211 census 5/8/8.
// Usage: node diag333_exceptions.js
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

function perU(t, s) {
  const cols = [0, t, s];
  const pts = [];
  for (let r = 0; r < 3; r++) for (const c of cols) pts.push([c, r]);
  // atoms
  const atoms = []; // {mask, w} w=1 (220) / 0 (211)
  let n211 = 0;
  // 211s: 2 pts in row R, 1 pt in each other row
  for (let R = 0; R < 3; R++) {
    const o1 = R === 0 ? 1 : 0, o2 = R === 2 ? 1 : 2;
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const p = cols[i], q = cols[j];
      for (const s1 of cols) for (const s2 of cols) {
        if (det4zero([[p, R], [q, R], [s1, o1], [s2, o2]])) {
          const mask = (1 << pts.findIndex(([c, r]) => r === R && c === p))
            | (1 << pts.findIndex(([c, r]) => r === R && c === q))
            | (1 << pts.findIndex(([c, r]) => r === o1 && c === s1))
            | (1 << pts.findIndex(([c, r]) => r === o2 && c === s2));
          atoms.push({ mask, w: 0 }); n211++;
        }
      }
    }
  }
  // 220s: equal-sum pairs across two rows
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
    for (let a = 0; a < 3; a++) for (let b = a + 1; b < 3; b++) {
      const sum = cols[a] + cols[b];
      for (let c2 = 0; c2 < 3; c2++) for (let d = c2 + 1; d < 3; d++) {
        if (sum === cols[c2] + cols[d]) {
          const mask = (1 << pts.findIndex(([c, r]) => r === i && c === cols[a]))
            | (1 << pts.findIndex(([c, r]) => r === i && c === cols[b]))
            | (1 << pts.findIndex(([c, r]) => r === j && c === cols[c2]))
            | (1 << pts.findIndex(([c, r]) => r === j && c === cols[d]));
          atoms.push({ mask, w: 1 });
        }
      }
    }
  }
  // covering triples
  const comps = [0, 0, 0, 0];
  const full = (1 << 9) - 1;
  const n220 = atoms.length - n211;
  for (let i = 0; i < atoms.length; i++)
    for (let j = i + 1; j < atoms.length; j++) {
      const mij = atoms[i].mask | atoms[j].mask;
      for (let k = j + 1; k < atoms.length; k++)
        if ((mij | atoms[k].mask) === full) comps[atoms[i].w + atoms[j].w + atoms[k].w]++;
    }
  return { comps, n211, n220 };
}

let allOk = true;
const res = {};
for (const [t, s] of [[1, 2], [1, 3], [2, 3]]) {
  const r = perU(t, s);
  res[t + ',' + s] = r;
  console.log(`(${t},${s}): perU=${JSON.stringify(r.comps)} n211=${r.n211} n220=${r.n220}`);
  if (r.comps[3] !== 6) { console.log('  comp3 != 6 VIOLATION'); allOk = false; }
}
// cross-checks against published dB rows
const sum3 = [0, 1, 2, 3].map(c => res['1,3'].comps[c] + res['2,3'].comps[c]);
console.log('s=3 sum: ' + JSON.stringify(sum3) + '  (expect [0,40,64,12])');
if (JSON.stringify(sum3) !== '[0,40,64,12]') { console.log('  s=3 sum MISMATCH'); allOk = false; }
if (JSON.stringify(res['1,2'].comps) !== '[0,8,20,6]') { console.log('  s=2 perU MISMATCH'); allOk = false; }
if (res['1,2'].n211 !== 5 || res['1,3'].n211 !== 8 || res['2,3'].n211 !== 8) { console.log('  n211 census MISMATCH'); allOk = false; }
// universal diagonal closed forms sanity: comp_c^diag(m) for m=13 vs perspan dB reconstruction
for (let m = 5; m <= 13; m++) {
  const diag = [0, 0, 0, 0];
  diag[0] += (m - 2) * res['1,2'].comps[0] + (m - 3) * sum3[0];
  diag[1] += (m - 2) * res['1,2'].comps[1] + (m - 3) * sum3[1];
  diag[2] += (m - 2) * res['1,2'].comps[2] + (m - 3) * sum3[2];
  let d3 = (m - 2) * res['1,2'].comps[3] + (m - 3) * sum3[3];
  for (let s = 4; s < m; s++) d3 += (m - s) * 6 * (s - 1);
  diag[3] = d3;
  const c3check = 6 * (m * (m - 1) * (m - 2) / 6);
  if (d3 !== c3check) { console.log(`m=${m}: comp3^diag ${d3} != 6C(m,3) ${c3check} VIOLATION`); allOk = false; }
  console.log(`m=${m}: comp^diag = ${JSON.stringify(diag)}`);
}
console.log(allOk ? 'DIAG333-EXC ALL PASS' : 'DIAG333-EXC FAIL');
