// ext714.js — targeted SAT search for (7,14)@21 by extending the published
// (6,14)@18 witness (K2160, cap(6,14)=18) with a 3-point 7th column.
// If a compatible triple exists in column x=6, cap(7,14) >= 21 = 3a, hence
// cap(7,14) = 21 and position(7) = 14 (given cap(7,b) < 21 for b <= 13).
// Checks ALL forbidden quads of the (7,14) board that involve >= 1 new point
// (quads among the 18 old points are already clean by the witness's validity).
'use strict';
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a = 7, b = 14, T = 21;
const w614 = [0,4,10,19,20,27,28,30,31,50,51,54,57,61,63,81,82,83]; // published (6,14)@18 witness
const oldPts = new Set(w614);
const old3d = w614.map(i => [Math.floor(i / b), i % b, 0]);

// sanity: the old witness must be valid on the (7,14) board as well
// (embedding of (6,14) into (7,14): columns 0..5, same rows)
{
  let bad = 0, n = old3d.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++)
    if (forbidden4(old3d[i], old3d[j], old3d[k], old3d[l]) || forbidden4_rat(old3d[i], old3d[j], old3d[k], old3d[l])) bad++;
  if (bad > 0) { console.log('OLD WITNESS INVALID: ' + bad); process.exit(1); }
  console.log('old witness valid on (7,14): ' + n + ' pts, quads clean');
}

const { quads } = genQuads2d(a, b);
// quads involving at least one cell of column 6 (indices 84..97)
const colStart = 6 * b;
const relQuads = quads.filter(q => q.some(i => i >= colStart));
console.log('quads total=' + quads.length + ' involving col6=' + relQuads.length);

const idx3d = (i) => [Math.floor(i / b), i % b, 0];
let found = [];
let tried = 0;
for (let y1 = 0; y1 < b; y1++) for (let y2 = y1+1; y2 < b; y2++) for (let y3 = y2+1; y3 < b; y3++) {
  tried++;
  const newPts = [colStart + y1, colStart + y2, colStart + y3];
  const all = [...w614, ...newPts];
  const allSet = new Set(all);
  let ok = true;
  for (const q of relQuads) {
    if (q.every(i => allSet.has(i))) {
      // verify with both predicates (quad list should already be exact, but double-check)
      const P = q.map(idx3d);
      if (forbidden4(P[0], P[1], P[2], P[3]) || forbidden4_rat(P[0], P[1], P[2], P[3])) { ok = false; break; }
    }
  }
  if (ok) found.push(newPts);
}
console.log('triples tried=' + tried + ' compatible=' + found.length);
if (found.length > 0) {
  const witness = [...w614, ...found[0]].sort((x, y) => x - y);
  // full independent verification of the 21-point config with both predicates
  const W = witness.map(idx3d);
  let bad = 0, q4 = 0;
  for (let i = 0; i < 21; i++) for (let j = i+1; j < 21; j++) for (let k = j+1; k < 21; k++) for (let l = k+1; l < 21; l++) {
    q4++;
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) bad++;
  }
  console.log('WITNESS: ' + JSON.stringify(witness));
  console.log('full verify: quads=' + q4 + ' bad=' + bad);
  console.log('RESULT: cap(7,14) = 21 (SAT) => position(7) = 14 [conditional on b<=13 UNSAT]');
} else {
  console.log('RESULT: no compatible triple for THIS witness (other (6,14)@18 witnesses may still extend)');
}
