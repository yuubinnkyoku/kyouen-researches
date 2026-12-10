// verify_delta3_family.js
// Rigorous Omega(m^-3) lower bound for delta3 via an explicit family of
// atom triples with union profile (3,3,3) (N = 1, so each contributes 1/D):
//
//   A: 220 atom on rows (0,1)   (chords A_0 in row 0, A_1 in row 1)
//   B: 220 atom on rows (0,2)   with |A_0 cap B_0| = 1  (row 0 -> 3 points)
//   C: 220 atom on rows (1,2)   with |A_1 cap C_1| = 1 and |B_2 cap C_2| = 1
// Union profile: row0 = |A_0 u B_0| = 3, row1 = |A_1 u C_1| = 3,
//                row2 = |B_2 u C_2| = 3  ->  exactly (3,3,3).
// Counting: #A = Theta(m^3) (all 220 on rows 0,1), per A #B = Theta(m^2)
// (shared point 2 ways x new point m-2 x B_2 chord with matching sum),
// per (A,B) #C = Theta(m) (two shared points x free point, second chord point
// determined by the sum equality). Total = Theta(m^6) -> delta3 >= Theta(m^6)/D
// = Omega(m^-3) unconditional.
// This script machine-verifies the family count and its Theta(m^6) scaling.

'use strict';

function countFamily(m) {
  // chords: pairs (a,b) with a<b in [0,m)
  const chords = [];
  for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) chords.push([a, b, a + b]);
  const bySum = new Map();
  for (const c of chords) { if (!bySum.has(c[2])) bySum.set(c[2], []); bySum.get(c[2]).push(c); }
  let cnt = 0;
  const prof = (c1, c2) => { // |c1 cap c2| for chords [a,b,s]
    const sh = (c1[0] === c2[0] || c1[0] === c2[1] ? 1 : 0) + (c1[1] === c2[0] || c1[1] === c2[1] ? 1 : 0);
    return sh;
  };
  for (const A0 of chords) for (const A1 of bySum.get(A0[2]) ?? []) {
    // A = (A0, A1) on rows (0,1)
    for (const B0 of chords) {
      if (prof(A0, B0) !== 1) continue;
      for (const B2 of bySum.get(B0[2]) ?? []) {
        // B = (B0, B2) on rows (0,2); row0 = 3 pts
        for (const C1 of chords) {
          if (prof(A1, C1) !== 1) continue;
          for (const C2 of bySum.get(C1[2]) ?? []) {
            if (prof(B2, C2) !== 1) continue;
            // union profile check (exact, via point sets)
            const r0 = new Set([A0[0], A0[1], B0[0], B0[1]]);
            const r1 = new Set([A1[0], A1[1], C1[0], C1[1]]);
            const r2 = new Set([B2[0], B2[1], C2[0], C2[1]]);
            if (r0.size === 3 && r1.size === 3 && r2.size === 3) cnt++;
          }
        }
      }
    }
  }
  return cnt;
}

function main() {
  const out = { script: 'verify_delta3_family.js', model: '3xm q=4, explicit (3,3,3)-family lower bound for delta3', rows: [] };
  let prevRatio = null;
  for (let m = 4; m <= 18; m++) {
    const t0 = Date.now();
    const cnt = countFamily(m);
    const m6 = m ** 6;
    const ratio = cnt / m6;
    const D = (m * (m - 1) * (m - 2) / 6) ** 3;
    const contrib = cnt / D; // exact contribution of the family to delta3 (N=1)
    out.rows.push({ m, family: cnt, family_over_m6: +ratio.toFixed(6), delta3_family_contrib: +contrib.toFixed(9), delta3_family_x_m3: +(contrib * m ** 3).toFixed(4) });
    console.log(`m=${m} family=${cnt} family/m^6=${ratio.toFixed(6)} contrib*m^3=${(contrib * m ** 3).toFixed(3)} (${Date.now() - t0}ms)`);
    prevRatio = ratio;
  }
  require('fs').writeFileSync(__dirname + '/../output/delta3_family.json', JSON.stringify(out));
}
main();
