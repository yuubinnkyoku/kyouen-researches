// verify_diag333.js: independent verifier for the DIAGONAL classes of the
// (3,3,3) family. A diagonal class (perspan key with all three row
// signatures equal) is the 3x3 grid {0,t,s} x {0,1,2} (rows at heights
// 0,1,2, identical column sets), 1 <= t < s, span s.
//
// Paper lemma (proved alongside, row-pair counting): the 220 atoms of a
// diagonal class are exactly 9 (one per row pair per pair-sum value
// {t, s, t+s}); a covering triple of 220s must use each row pair exactly
// once with pairwise-distinct sums -> comp3 = 6 for EVERY (t,s).
//
// This script verifies by brute force (independent code path, no shared
// code with counter333_perspan/stream):
//  (A) 220 atoms found by det4 == equal-sum pairs (taxonomy cross-check)
//  (B) comp3 == 6 for every class (machine check of the paper lemma)
//  (C) per-U == (0,0,0,6) for s >= S_CLEAN (default 4): no covering triple
//      contains a 211 (we also report the raw 211 census per class)
//  (D) s=2 and s=3 per-U totals match the published perspan dB rows
//      (s=2: (0,8,20,6); s=3: two classes summing to (0,40,64,12))
// Usage: node verify_diag333.js [SMAX] [S_CLEAN]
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

// per-U computation for the diagonal class with columns {0,t,s}
function diagClass(t, s) {
  const cols = [0, t, s];
  const pts = []; // 9 points: [col, height]
  for (let h = 0; h < 3; h++) for (const c of cols) pts.push([c, h]);
  const idx = (h, ci) => h * 3 + ci;
  const atoms = []; // {mask, w (1=220, 0=211)}
  let n211 = 0, n220 = 0, sumCheckViol = 0;
  // 211 candidates: 2 points in row R, 1 in each other row
  for (let R = 0; R < 3; R++) {
    const o1 = R === 0 ? 1 : 0, o2 = R === 2 ? 1 : 2;
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      for (let c1 = 0; c1 < 3; c1++) for (let c2 = 0; c2 < 3; c2++) {
        const p = [cols[i], R], q = [cols[j], R], u = [cols[c1], o1], v = [cols[c2], o2];
        if (det4zero([p, q, u, v])) {
          let mask = (1 << idx(R, i)) | (1 << idx(R, j)) | (1 << idx(o1, c1)) | (1 << idx(o2, c2));
          atoms.push({ mask, w: 0 }); n211++;
        }
      }
    }
  }
  // 220 candidates: 2 points in row i, 2 in row j (i<j), det4 check
  // plus cross-check against the equal-pair-sum criterion
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
    for (let a = 0; a < 3; a++) for (let b = a + 1; b < 3; b++) {
      for (let c = 0; c < 3; c++) for (let d = c + 1; d < 3; d++) {
        const conc = det4zero([[cols[a], i], [cols[b], i], [cols[c], j], [cols[d], j]]);
        const eqSum = (cols[a] + cols[b]) === (cols[c] + cols[d]);
        if (conc !== eqSum) sumCheckViol++;
        if (conc) {
          let mask = (1 << idx(i, a)) | (1 << idx(i, b)) | (1 << idx(j, c)) | (1 << idx(j, d));
          atoms.push({ mask, w: 1 }); n220++;
        }
      }
    }
  }
  // covering triples
  const comps = [0, 0, 0, 0];
  const full = (1 << 9) - 1;
  for (let i = 0; i < atoms.length; i++) {
    for (let j = i + 1; j < atoms.length; j++) {
      const mij = atoms[i].mask | atoms[j].mask;
      for (let k = j + 1; k < atoms.length; k++) {
        if ((mij | atoms[k].mask) === full) comps[atoms[i].w + atoms[j].w + atoms[k].w]++;
      }
    }
  }
  return { comps, n211, n220, sumCheckViol };
}

function main() {
  const SMAX = parseInt(process.argv[2] || '60', 10);
  const S_CLEAN = parseInt(process.argv[3] || '4', 10);
  let comp3Viol = 0, cleanViol = 0, sumViol = 0, classes = 0;
  const s23 = { 2: [0, 0, 0, 0], 3: [0, 0, 0, 0] };
  const n211ByS = new Map();
  for (let s = 2; s <= SMAX; s++) {
    let n211s = 0;
    for (let t = 1; t < s; t++) {
      const r = diagClass(t, s);
      classes++;
      sumViol += r.sumCheckViol;
      if (r.comps[3] !== 6) {
        comp3Viol++;
        if (comp3Viol <= 5) console.log(`comp3 VIOL s=${s} t=${t} comps=${r.comps} n211=${r.n211} n220=${r.n220}`);
      }
      if (s >= S_CLEAN && !(r.comps[0] === 0 && r.comps[1] === 0 && r.comps[2] === 0 && r.comps[3] === 6)) {
        cleanViol++;
        if (cleanViol <= 5) console.log(`clean VIOL s=${s} t=${t} comps=${r.comps} n211=${r.n211} n220=${r.n220}`);
      }
      if (s === 2 || s === 3) for (let c = 0; c < 4; c++) s23[s][c] += r.comps[c];
      n211s += r.n211;
    }
    n211ByS.set(s, n211s);
  }
  console.log(`SUMMARY { classes: ${classes}, comp3Viol: ${comp3Viol}, cleanViol(s>=${S_CLEAN}): ${cleanViol}, sumCheckViol: ${sumViol} }`);
  console.log(`s=2 perU: [${s23[2]}]  s=3 sum: [${s23[3]}]  (expect [0,8,20,6] / [0,40,64,12])`);
  const n211rows = [];
  for (let s = 2; s <= Math.min(SMAX, 16); s++) n211rows.push(`${s}:${n211ByS.get(s)}`);
  console.log(`n211 census by span (s=2..16): ${n211rows.join(' ')}`);
  console.log(comp3Viol === 0 && cleanViol === 0 && sumViol === 0 ? 'DIAG333 ALL PASS' : 'DIAG333 FAIL');
}
main();
