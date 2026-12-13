// verify_f64.js — third predicate family: float64 4x4 determinant
// det[[x^2+y^2, x, y, 1]] via explicit cofactor expansion (float64; all
// intermediate values < 2^53 for coordinates <= 8, so exact).
'use strict';
const fs = require('fs');
const doc = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const a = doc.a, b = doc.b, w = doc.witness;
const pts = w.map(i => [Math.floor(i / b), i % b]);
function det4(m) {
  let s = 0;
  for (let r = 0; r < 4; r++) {
    const mi = [0, 1, 2, 3].filter(i => i !== r);
    const sub = mi.map(i => [m[i][0], m[i][1], m[i][2]]);
    const d3 = sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1])
             - sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0])
             + sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0]);
    s += Math.pow(-1, r + 3) * m[r][3] * d3;
  }
  return s;
}
let bad = 0, n = pts.length;
for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
  const q = [pts[i], pts[j], pts[k], pts[l]].map(p => [p[0] * p[0] + p[1] * p[1], p[0], p[1], 1]);
  if (det4(q) === 0) { bad++; console.log('FORBIDDEN', q.map(p => [p[1], p[2]])); }
}
console.log(JSON.stringify({ family: 'float64-det', a, b, T: n, forbiddenQuads: bad, verdict: bad === 0 ? 'WITNESS-OK' : 'WITNESS-INVALID' }));
