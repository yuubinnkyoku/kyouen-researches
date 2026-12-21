// gen_catalog.js — generate & verify the forbidden-quad catalog for an a×m grid.
//
// A 4-subset {(xi,yi)} is FORBIDDEN iff the points lie on a common circle or a common
// line, i.e. iff there is a nonzero (A,B,C,D) with A(x²+y²)+Bx+Cy+D = 0 for all four
// points (A≠0: circle, A=0: line). That is exactly det[[x²+y², x, y, 1]]_{4 rows} = 0.
// All arithmetic is integer; 3×3 minor determinants are bounded by 6·(a²+m²)³ < 2^53,
// so double-precision integer arithmetic is exact.
//
// Usage:
//   node gen_catalog.js <a> <m>              -> print catalog JSON to stdout
//   node gen_catalog.js <a> <m> --verify F    -> check catalog file F: every listed
//        quad has det 0 (soundness) and every det-0 quad is listed (completeness);
//        print verdict JSON.
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const N = a * m;
const mode = process.argv[4] || '--gen';

const px = new Int32Array(N), py = new Int32Array(N), pw = new Int32Array(N);
for (let y = 0; y < m; y++) for (let x = 0; x < a; x++) {
  const id = x + a * y; px[id] = x; py[id] = y; pw[id] = x * x + y * y;
}
// det of [[w,x,y]] rows i,j,k (3x3)
const det3 = (i, j, k) =>
  pw[i] * (px[j] * py[k] - py[j] * px[k])
  - px[i] * (pw[j] * py[k] - py[j] * pw[k])
  + py[i] * (pw[j] * px[k] - px[j] * pw[k]);
// 4x4 det with last column all ones:
// det = -det3(1,2,3) + det3(0,2,3) - det3(0,1,3) + det3(0,1,2)
const det4 = (i, j, k, l) =>
  -det3(j, k, l) + det3(i, k, l) - det3(i, j, l) + det3(i, j, k);

const key = (q) => q[0] + ',' + q[1] + ',' + q[2] + ',' + q[3];
const gen = () => {
  const out = [];
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) for (let l = k + 1; l < N; l++) {
    if (det4(i, j, k, l) === 0) out.push([i, j, k, l]);
  }
  return out;
};

if (mode === '--gen') {
  const out = gen();
  process.stdout.write(JSON.stringify(out));
} else if (mode.startsWith('--verify')) {
  const file = process.argv[5];
  const cat = JSON.parse(fs.readFileSync(file, 'utf8'));
  const catSet = new Set(cat.map(key));
  let bad = 0;
  for (const q of cat) if (det4(q[0], q[1], q[2], q[3]) !== 0) bad++;
  const genSet = new Set(gen().map(key));
  let missing = 0;
  for (const s of genSet) if (!catSet.has(s)) missing++;
  let extra = 0;
  for (const s of catSet) if (!genSet.has(s)) extra++;
  console.log(JSON.stringify({ a, m, listed: cat.length, generated: genSet.size, det_nonzero_listed: bad, missing_from_catalog: missing, extra_in_catalog: extra, pass: bad === 0 && missing === 0 && extra === 0 }));
} else {
  console.error('unknown mode'); process.exit(1);
}
