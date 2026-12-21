// w39: orbit-constancy spot check for n (family sets containing {0,a,b}).
// For each rep pair, apply each G0 generator once and re-count; all must equal n(rep).
// usage: node constcheck.js <q> <keys0-unique-file>
'use strict';
const fs = require('fs');
const q = parseInt(process.argv[2]);
const file = process.argv[3];
const reps = [];
for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
  const v = [a, b, c, d];
  let k = 0; while (v[k] === 0) k++;
  if (v[k] === 1) reps.push(v);
}
const NP = reps.length;
const ridx = new Map(); reps.forEach((v, i) => ridx.set(v.join(','), i));
const invTab = new Array(q).fill(0);
for (let x = 1; x < q; x++) for (let y = 1; y < q; y++) if ((x * y) % q === 1) invTab[x] = y;
const md = (x) => ((x % q) + q) % q;
const B = (u, w) => md(u[0] * w[2] + u[1] * w[3] - u[2] * w[0] - u[3] * w[1]);
const canonIdx = (vin) => {
  const v = [md(vin[0]), md(vin[1]), md(vin[2]), md(vin[3])];
  let k = 0; while (v[k] === 0) k++;
  if (v[k] !== 1) { const iv = invTab[v[k]]; for (let i = 0; i < 4; i++) v[i] = (v[i] * iv) % q; }
  return ridx.get(v.join(','));
};
const transvectionPerm = (u) => {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = B(p, u);
    perm[i] = b === 0 ? i : canonIdx([p[0] + b * u[0], p[1] + b * u[1], p[2] + b * u[2], p[3] + b * u[3]]);
  }
  return perm;
};
const p0 = reps[0];
const gens = [];
for (const u of reps) if (B(p0, u) === 0) gens.push(transvectionPerm(u));

const Wn = Math.ceil(NP / 32);
const sets = fs.readFileSync(file, 'utf8').trim().split('\n').filter(Boolean).map(l => {
  const m = new Uint32Array(Wn);
  for (let w = 0; w < Wn; w++) m[w] = parseInt(l.substr(w * 8, 8), 16) >>> 0;
  return m;
});
const countN = (a, b) => {
  const ba = 1 << (a & 31), bb = 1 << (b & 31), wa = a >> 5, wb = b >> 5;
  let n = 0;
  for (const m of sets) if ((m[wa] & ba) !== 0 && (m[wb] & bb) !== 0) n++;
  return n;
};
const repTable = {
  3: [[1, 2], [1, 4], [1, 13], [1, 22], [4, 5], [4, 7], [4, 8]],
  5: [[1, 2], [1, 6], [1, 31], [1, 56], [6, 7], [6, 8], [6, 11], [6, 12], [6, 13]],
  7: [[1, 2], [1, 8], [1, 57], [1, 106], [8, 9], [8, 10], [8, 11], [8, 15], [8, 16], [8, 17], [8, 18]],
};
if (process.argv[4]) {
  const orb = fs.readFileSync(process.argv[4], 'utf8').trim().split('\n');
  const reps = [];
  for (const line of orb) { const m = line.match(/^REP (\d+),(\d+) SIZE \d+$/); if (m) reps.push([+m[1], +m[2]]); }
  repTable[q] = reps;
}
let bad = 0, checked = 0;
for (const [a, b] of repTable[q]) {
  const n = countN(a, b);
  for (let gi = 0; gi < gens.length; gi += Math.max(1, Math.floor(gens.length / 5))) {
    const g = gens[gi];
    const na = g[a], nb = g[b];
    if (na === 0 || nb === 0 || na === nb) continue;
    const n2 = countN(Math.min(na, nb), Math.max(na, nb));
    checked++;
    if (n2 !== n) { bad++; console.log('MISMATCH rep ' + a + ',' + b + ' n=' + n + ' gen' + gi + ' -> ' + na + ',' + nb + ' n=' + n2); }
  }
  console.log('rep ' + a + ',' + b + ' n=' + n + ' spot-checked');
}
console.log('checked=' + checked + ' mismatches=' + bad + ' -> ' + (bad === 0 ? 'ALL_CONST' : 'NOT_CONST'));
