// k3type-0745z-20261226 — classify the gap-8 pair type of each unique pq^2 dx2
// config, and probe the two observed families for the z formula.
// For a config (m,n,r,s) [pi = m+ni, rho = r+si], reps:
//   wA = pib*rhob^2, wB = q*pib, wC = pib*rho^2
// The three class points come from unit rotations; we identify which rep each
// point is, and which expression among the 22 gap-8 candidates the pair
// difference matches.
'use strict';
const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];

function repsOf(m, n, r, s) {
  const pib = [m, -n], rho = [r, s], rhob = gconj(rho), q = r * r + s * s;
  return { wA: gmul(pib, gmul(rhob, rhob)), wB: gmul([q, 0], pib), wC: gmul(pib, gmul(rho, rho)) };
}

// which rep and unit does the point (A,S) come from?
function identify(A, S, reps) {
  for (const [name, w] of Object.entries(reps)) {
    const wbar = gconj(w);
    for (const base of [w, wbar]) {
      let z = base;
      for (let u = 0; u < 4; u++) {
        if (z[0] === A && z[1] === S) return { rep: name, unit: u, conj: base === wbar };
        z = [-z[1], z[0]];
      }
    }
  }
  return null;
}

function classify(m, n, r, s, pts, w0x) {
  const reps = repsOf(m, n, r, s);
  // pts: [[x,y],...] sorted by x; A = 4x - w0x, S = 4y
  const info = pts.map(p => {
    const A = 4 * p[0] - w0x, S = 4 * p[1];
    const id = identify(A, S, reps);
    return { A, S, ...id };
  });
  // gap-8 pair = first two
  const d = info[1].A - info[0].A;
  const g4 = info[2].A - info[1].A;
  return { info, d, g4, reps };
}

const CONFIGS = [
  [5, -4, 3, -2, [[-18, 10], [-16, 13], [6, 20]], 1, 6929],
  [5, -4, 3, -2, [[-5, 20], [17, 13], [19, 10]], 3, 6929],
  [13, -8, 3, -2, [[-42, 26], [-40, 29], [8, 49]], 1, 39377],
  [13, -8, 3, -2, [[-7, 49], [41, 29], [43, 26]], 3, 39377],
  [17, -12, 3, -2, [[-67, 24], [-65, 29], [-27, 66]], 1, 73177],
  [9, -4, 5, -2, [[-67, 24], [-65, 29], [-27, 66]], 1, 81577],
  [25, -16, 3, -2, [[-42, 26], [-40, 29], [8, 49]], 1, 148889],
  [31, -20, 3, -2, [[-42, 26], [-40, 29], [8, 49]], 1, 230009],
];

function main() {
  const seen = new Set();
  const seen2 = new Map();
  for (const [m, n, r, s] of [[5, -4, 3, -2], [13, -8, 3, -2], [17, -12, 3, -2], [9, -4, 5, -2], [25, -16, 3, -2], [31, -20, 3, -2]]) {
    for (const w0x of [1, 3]) {
      const reps = repsOf(m, n, r, s);
      // build class points
      const kx = (4 - w0x) % 4;
      const ptsArr = [];
      const seenPts = new Set();
      for (const w of Object.values(reps)) for (const base of [w, gconj(w)]) {
        let z = base;
        for (let u = 0; u < 4; u++) {
          const A = z[0], S = z[1];
          if (S > 0 && S % 4 === 0 && ((A % 4) + 4) % 4 === kx) {
            const key = A + ',' + S;
            if (!seenPts.has(key)) { seenPts.add(key); ptsArr.push([(A + w0x) / 4, S / 4]); }
          }
          z = [-z[1], z[0]];
        }
      }
      ptsArr.sort((a, b) => a[0] - b[0]);
      if (ptsArr.length !== 3) { console.log('k!=3', m, n, r, s, w0x); continue; }
      const cls = classify(m, n, r, s, ptsArr, w0x);
      const key = JSON.stringify(cls.info.map(i => [i.rep, i.unit, i.conj]));
      if (seen.has(key)) continue;
      seen.add(key);
      const units = cls.info.map(i => i.unit + (i.conj ? 'c' : '')).join(',');
      console.log(`m=${m} n=${n} r=${r} s=${s} w0x=${w0x}: reps=[${cls.info.map(i => i.rep).join(',')}] d=${cls.d} 4g=${cls.g4} units=[${units}]`);
      // z
      const xs = ptsArr.map(p => p[0]), ys = ptsArr.map(p => p[1]);
      const bb = xs.map((x, i) => x + ys[i]), aa = xs.map((x, i) => x - ys[i]);
      let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
      let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
      const z = aa[pi] - bb[qi];
      console.log(`   p=${cls.info[pi].rep} q=${cls.info[qi].rep} z=${z}`);
    }
  }
}
main();
