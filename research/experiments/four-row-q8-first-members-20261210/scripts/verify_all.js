// Formal verification of scan211.ndjson (all 211 slopes, all classes).
// Checks per class: (1) family equation QM^2-PL^2=8 (BigInt),
// (2) chord recomputation & positivity, (3) maxchord match, (4) sig27 match,
// (5) L strictly ascending per slope, (6) orbit self-minimality
//     (one eps-reduction step must not yield a smaller positive-L element),
// (7) pairwise orbit independence within a slope (distinct (lam,z) AND distinct (M,L)).
// Emits verify_all_summary.json for the experiment kit.
const { fundUnit } = require('./fm.js');
const fs = require('fs');
const lines = fs.readFileSync('scan211.ndjson', 'utf8').trim().split('\n').map(JSON.parse);
let ncls = 0, fails = [];
const t0 = Date.now();

for (const rec of lines) {
  const A = BigInt(rec.A), B = BigInt(rec.B);
  const P = A * A - B * B, Q = rec.case === 3 ? A * A - 9n * B * B : (A * A - 9n * B * B) / 9n;
  if (P * Q !== BigInt(rec.P * rec.Q)) fails.push(`P/Q mismatch ${rec.A}/${rec.B}`);
  if (rec.capped !== 0) fails.push(`capped ${rec.A}/${rec.B}`);
  if (rec.nDropped !== 0) fails.push(`dropped ${rec.A}/${rec.B}`);
  if (rec.nclasses !== rec.classes.length) fails.push(`nclasses mismatch ${rec.A}/${rec.B}`);
  const eps = fundUnit(Number(P) * Number(Q));
  const Pb = P, Qb = Q;
  const A3 = rec.case === 2 ? A / 3n : null;
  let prevL = 0n;
  const seenLZ = new Set(), seenML = new Set();
  for (const c of rec.classes) {
    ncls++;
    const key = `${rec.A}/${rec.B}#${rec.classes.indexOf(c)}`;
    const M = BigInt(c.M), L = BigInt(c.L);
    if (Qb * M * M - Pb * L * L !== 8n) fails.push(`eq ${key}`);
    if (L <= prevL) fails.push(`order ${key}`); prevL = L;
    const a = rec.case === 3 ? A * L - 3n * B * M : A * L - B * M;
    const b = rec.case === 3 ? A * M - B * L : A3 * M - B * L;
    const cc = rec.case === 3 ? A * M + B * L : A3 * M + B * L;
    const d = rec.case === 3 ? A * L + 3n * B * M : A * L + B * M;
    if (a <= 0n || b <= 0n || cc <= 0n || d <= 0n) fails.push(`chordpos ${key}`);
    if ([a, b, cc, d].map(String).join(',') !== c.chords.join(',')) fails.push(`chords ${key}`);
    const mx = a > b ? (a > cc ? (a > d ? a : d) : (cc > d ? cc : d)) : (b > cc ? (b > d ? b : d) : (cc > d ? cc : d));
    if (mx.toString() !== c.maxchord) fails.push(`maxchord ${key}`);
    const m27 = x => Number(((x % 27n) + 27n) % 27n);
    if (JSON.stringify([m27(a * a), m27(b * b), m27(cc * cc), m27(d * d)]) !== JSON.stringify(c.sig27)) fails.push(`sig27 ${key}`);
    // (6) orbit self-minimality
    const M2 = M * eps.U - Pb * L * eps.V;
    const L2 = L * eps.U - Qb * M * eps.V;
    if (L2 > 0n && M2 > 0n && L2 < L) fails.push(`not-minimal ${key}`);
    if (c.walked !== 0) fails.push(`walked!=0 ${key}`);
    // (7) pairwise independence
    const lz = c.lam + ':' + c.z;
    if (seenLZ.has(lz)) fails.push(`dup (lam,z) ${key}`); seenLZ.add(lz);
    const ml = c.M + '/' + c.L;
    if (seenML.has(ml)) fails.push(`dup (M,L) ${key}`); seenML.add(ml);
  }
}
const summary = {
  slopes: lines.length, classes: ncls, fails: fails.length,
  failDetails: fails.slice(0, 20), sec: +((Date.now() - t0) / 1000).toFixed(1),
  checks: ['family-eq-BigInt', 'chord-recompute-positive', 'maxchord', 'sig27', 'L-ascending', 'orbit-self-minimality', 'pairwise-(lam,z)-and-(M,L)-distinct', 'capped=0', 'nDropped=0']
};
fs.writeFileSync('verify_all_summary.json', JSON.stringify(summary, null, 2));
console.log(JSON.stringify(summary, null, 2));
