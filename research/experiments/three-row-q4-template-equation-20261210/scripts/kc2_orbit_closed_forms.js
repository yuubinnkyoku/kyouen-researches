// kc2_orbit_closed_forms.js (v3) — canonical closed forms for the 29 value-equivalence classes.
// Kit: research/experiments/three-row-q4-template-equation-20261210/
// Claim 43 (amend 61). Builds on claims 41 (piece QP structure s<=150), 42 (rho orbits).
//
// Results (see claim text for the paper proofs; machine verification here):
//   [Z] structural-zero theorem: 12;23,nZ,S2 / 13;12,Z2,nS / 13;23,nZ,S2 / 23;12,Z2,nS
//       are identically ZERO for all s (ordering-constraint vanishing of every weight
//       indicator; the latter two are rho-images). Corrects claim-41 wording: the 61
//       "nonzero" labels are 57 nonzero + 4 structurally zero (published as "period 1").
//   [T] tau-theorem (verified in kc2_fine_tau.log): fine-label v112 identity, universal.
//   [M] merge-1: 12;12,nZ,S1 == 12;12,nZ,S2 (tau bijection + v102 vanishes on both
//       strata), universal; with rho-images this is the only full-vector merge of
//       distinct rho-orbits among NONZERO pieces.
//   -> value classes: 61 labels -> 29 classes (28 nonzero + 1 zero class).
//   -> canonical closed forms: one representative per class, exact per-residue-class
//      cubics (k=4..7 BigInt interpolation), verified at ALL s=2..150 (incl. k=0..3),
//      pairwise polynomial-distinct (>=1 differing residue class) => 29 is exact.
'use strict';
const fs = require('fs');
const ab = x => x < 0n ? -x : x;
const gcd = (a, b) => { a = ab(a); b = ab(b); while (b) { const t = a % b; a = b; b = t; } return a || 1n; };
const F = (n, d) => { const s = (n < 0n) !== (d < 0n) ? -1n : 1n; const g = gcd(n, d); return [s * ab(n) / g, ab(d) / g]; };
const add = (x, y) => F(x[0] * y[1] + y[0] * x[1], x[1] * y[1]);
const sub = (x, y) => F(x[0] * y[1] - y[0] * x[1], x[1] * y[1]);
const mul = (x, y) => F(x[0] * y[0], x[1] * y[1]);
const str = x => x[1] === 1n ? String(x[0]) : x[0] + '/' + x[1];
const Bv = v => F(BigInt(v), 1n);
const isZero = x => x[0] === 0n;
const eqR = (x, y) => x[0] === y[0] && x[1] === y[1];

function solveVandermonde(ks, vs) {
  const n = ks.length;
  const M = [];
  for (let i = 0; i < n; i++) {
    const row = [];
    let p = Bv(1);
    for (let c = 0; c < n; c++) { row.push(p); p = mul(p, Bv(ks[i])); }
    row.push(Bv(vs[i]));
    M.push(row);
  }
  for (let col = 0; col < n; col++) {
    let piv = -1;
    for (let r = col; r < n; r++) if (M[r][col][0] !== 0n) { piv = r; break; }
    if (piv < 0) throw new Error('singular');
    [M[col], M[piv]] = [M[piv], M[col]];
    for (let r = 0; r < n; r++) if (r !== col) {
      const f = mul(M[r][col], F(M[col][col][1], M[col][col][0]));
      if (f[0] === 0n) continue;
      for (let c = col; c <= n; c++) M[r][c] = sub(M[r][c], mul(f, M[col][c]));
    }
  }
  const cs = [];
  for (let r = 0; r < n; r++) cs.push(F(M[r][n][0] * M[r][r][1], M[r][r][0] * M[r][n][1]));
  return cs;
}
const factCache = {};
function fact(n) { if (n <= 1) return 1; if (factCache[n]) return factCache[n]; return factCache[n] = n * fact(n - 1); }
function substK(cs, r) {
  const q = cs.map((c, i) => mul(c, F(1n, BigInt(12 ** i))));
  const out = [Bv(0), Bv(0), Bv(0), Bv(0)];
  for (let i = 0; i < 4; i++) for (let j = 0; j <= i; j++) {
    const binom = BigInt(fact(i) / (fact(j) * fact(i - j)));
    out[j] = add(out[j], mul(q[i], mul(F(binom, 1n), Bv((-r) ** (i - j)))));
  }
  return out;
}
function evalCubic(cs, s) {
  let acc = Bv(0), p = Bv(1);
  for (let c = 0; c < 4; c++) { acc = add(acc, mul(cs[c], p)); p = mul(p, Bv(s)); }
  return acc;
}

const ZERO4 = ['12;23,nZ,S2', '13;12,Z2,nS', '13;23,nZ,S2', '23;12,Z2,nS'];

// ================= main =================
console.log('# kc2_orbit_closed_forms v3 — ' + new Date().toISOString());
console.log('# claim 43 (amend 61): 29 value-class canonical closed forms + zero/tau/merge-1 theorems');
const data = JSON.parse(fs.readFileSync(__dirname + '/kc2_data_150.json', 'utf8'));
const SMAX = data.length + 1;
const at = (s) => data[s - 2];
console.log('# data: s = 2..' + SMAX + ' (kc2_data_150.json, claim 41 cache)');

// [0] totals cross-check
let ok0 = true;
for (let s = 2; s <= SMAX; s++) {
  const rec = at(s); let v102 = 0, v112 = 0;
  for (const k in rec.pieces) { v102 += rec.pieces[k].v102; v112 += rec.pieces[k].v112; }
  if (v102 !== rec.n102 || v112 !== rec.n112) { ok0 = false; console.log('TOTALS MISMATCH s=' + s); }
}
console.log('[0] sum(pieces) == n102/n112, s=2..' + SMAX + ': ' + (ok0 ? 'ALL MATCH' : 'FAIL'));

// [Z] structural-zero verification (paper theorem; machine reinforcement)
let okZ = true, cfgZ = 0;
for (const lab of ZERO4) {
  for (let s = 2; s <= SMAX; s++) {
    const p = at(s).pieces[lab];
    if (p && (p.v102 !== 0 || p.v112 !== 0)) { okZ = false; console.log('ZERO VIOLATION ' + lab + ' s=' + s); }
    if (p) cfgZ++;
  }
}
console.log('[Z] 4 structural-zero labels == 0 at every s=2..' + SMAX + ' (configs exist at ' + cfgZ + ' label-s pairs; weights vanish by ordering constraints — paper proof in claim text): ' + (okZ ? 'ALL MATCH' : 'FAIL'));

// [1] labels + value-equivalence classes
const allLabels = new Set();
for (let s = 2; s <= SMAX; s++) for (const k in at(s).pieces) allLabels.add(k);
const labels = [...allLabels].sort();
console.log('[1] labels: ' + labels.length + ' (= 57 nonzero + 4 structurally zero)');
const sig = (lab) => {
  const parts = [];
  for (let s = 2; s <= SMAX; s++) { const p = at(s).pieces[lab]; parts.push(p ? p.v102 + ',' + p.v112 : '0,0'); }
  return parts.join(';');
};
const bySig = new Map();
for (const lab of labels) { const g = sig(lab); if (!bySig.has(g)) bySig.set(g, []); bySig.get(g).push(lab); }
const valClasses = [...bySig.values()].map(v => v.slice().sort()).sort((a, b) => (a[0] < b[0] ? -1 : 1));
const classOf = new Map(); valClasses.forEach((c, i) => c.forEach(l => classOf.set(l, i)));
console.log('[1] value-equivalence classes (identical (v102,v112) over ALL s=2..' + SMAX + '): ' + valClasses.length);
const zeroClassIdx = valClasses.findIndex(c => c.every(l => ZERO4.includes(l)));
console.log('[1] zero class: idx=' + zeroClassIdx + ' members=' + valClasses[zeroClassIdx].join('|'));
const nonzeroClasses = valClasses.filter((c, i) => i !== zeroClassIdx);
console.log('[1] nonzero classes: ' + nonzeroClasses.length);
// rho consistency
const ORBITS = [
  ['12;12,Z1,S1', '23;23,Z1,S1'], ['12;12,Z1,nS', '23;23,nZ,S1'], ['12;12,Z2,S2', '23;23,Z2,S2'],
  ['12;12,Z2,nS', '23;23,nZ,S2'], ['12;12,nZ,S1', '23;23,Z1,nS'], ['12;12,nZ,S2', '23;23,Z2,nS'],
  ['12;12,nZ,nS', '23;23,nZ,nS'], ['12;13,Z1,S1', '23;13,Z1,S1'], ['12;13,Z1,nS', '23;13,nZ,S1'],
  ['12;13,Z2,S1', '23;13,Z1,S2'], ['12;13,Z2,nS', '23;13,nZ,S2'], ['12;13,nZ,S1', '23;13,Z1,nS'],
  ['12;13,nZ,nS', '23;13,nZ,nS'], ['12;23,Z1,S1', '23;12,Z1,S1'], ['12;23,Z1,nS', '23;12,nZ,S1'],
  ['12;23,Z2,S1', '23;12,Z1,S2'], ['12;23,Z2,S2', '23;12,Z2,S2'], ['12;23,Z2,nS', '23;12,nZ,S2'],
  ['12;23,nZ,S1', '23;12,Z1,nS'], ['12;23,nZ,S2', '23;12,Z2,nS'], ['12;23,nZ,nS', '23;12,nZ,nS'],
  ['13;12,Z1,S2', '13;23,Z2,S1'], ['13;12,Z1,nS', '13;23,nZ,S1'], ['13;12,Z2,S2', '13;23,Z2,S2'],
  ['13;12,Z2,nS', '13;23,nZ,S2'], ['13;12,nZ,S2', '13;23,Z2,nS'], ['13;12,nZ,nS', '13;23,nZ,nS'],
  ['13;13,Z1,S2', '13;13,Z2,S1'], ['13;13,Z1,nS', '13;13,nZ,S1'], ['13;13,Z2,nS', '13;13,nZ,S2'],
  ['13;13,nZ,nS', null],
];
let rhoOK = true;
for (const [rep, partner] of ORBITS) {
  if (!classOf.has(rep)) { rhoOK = false; console.log('ORBIT REP NOT IN DATA: ' + rep); continue; }
  if (partner && classOf.get(partner) !== classOf.get(rep)) { rhoOK = false; console.log('RHO PAIR SPLIT: ' + rep + '/' + partner); }
}
console.log('[1] rho-pairing inside value-classes: ' + (rhoOK ? 'YES' : 'NO'));
// merges beyond rho (nonzero only)
const orbitIndex = new Map(); ORBITS.forEach(([rep, partner], i) => { orbitIndex.set(rep, i); if (partner) orbitIndex.set(partner, i); });
let nm = 0;
for (let i = 0; i < valClasses.length; i++) {
  if (i === zeroClassIdx) continue;
  const orbs = new Set(valClasses[i].map(l => orbitIndex.get(l)));
  if (valClasses[i].length > 1 && orbs.size > 1) { nm++; console.log('    MERGE(beyond rho) ' + valClasses[i].join(' == ')); }
}
console.log('[1] nonzero classes merging distinct rho-orbits: ' + nm + ' (merge-1: tau theorem + v102 vanishing, see [M])');

// [M] merge-1 verification
let okM = true;
for (const s0 = 0; s0 < 0;);
{
  let bad = false;
  for (let s = 2; s <= SMAX; s++) {
    const a = at(s).pieces['12;12,nZ,S1'] || { v102: 0, v112: 0 }, b = at(s).pieces['12;12,nZ,S2'] || { v102: 0, v112: 0 };
    if (a.v102 !== b.v102 || a.v112 !== b.v112) { bad = true; console.log('MERGE1 MISMATCH s=' + s); }
  }
  okM = !bad;
}
console.log('[M] merge-1 12;12,nZ,S1 == 12;12,nZ,S2, all s=2..' + SMAX + ' (tau bijection, DS=excluded for (12,12), v102=0 both sides — paper proof): ' + (okM ? 'ALL MATCH' : 'FAIL'));

// [4] canonical representatives, exact cubics, full verification
const reps = valClasses.map(c => c[0]);
let ok4 = true, nCubics = 0;
const table = [];
for (const rep of reps) {
  for (let r = 0; r < 12; r++) {
    const ks = [], v102s = [], v112s = [];
    for (let k = 4; k <= 7; k++) { const s = r + 12 * k; ks.push(k); const p = at(s).pieces[rep]; v102s.push(p ? p.v102 : 0); v112s.push(p ? p.v112 : 0); }
    const c102 = substK(solveVandermonde(ks, v102s), r), c112 = substK(solveVandermonde(ks, v112s), r);
    nCubics += 2;
    table.push({ label: rep, r, v102: c102, v112: c112 });
    let start = r === 0 ? 12 : r; if (start < 2) start += 12;
    for (let s = start; s <= SMAX; s += 12) {
      const p = at(s).pieces[rep];
      const w102 = p ? p.v102 : 0, w112 = p ? p.v112 : 0;
      if (!isZero(sub(evalCubic(c102, s), Bv(w102))) || !isZero(sub(evalCubic(c112, s), Bv(w112)))) {
        ok4 = false; console.log('CUBIC MISMATCH ' + rep + ' r=' + r + ' s=' + s);
      }
    }
  }
}
console.log('[4] ' + reps.length + ' canonical reps x 12 classes x (v102,v112) = ' + nCubics + ' cubics (k=4..7 exact interpolation)');
console.log('[4] verification vs ALL s=2..' + SMAX + ' class points (incl. k=0..3): ' + (ok4 ? 'ALL MATCH' : 'FAIL'));

// [5] pairwise polynomial distinctness
let distinct = true, checked = 0;
for (let i = 0; i < reps.length; i++) for (let j = i + 1; j < reps.length; j++) {
  const ti = table.filter(t => t.label === reps[i]), tj = table.filter(t => t.label === reps[j]);
  let anyDiff = false;
  for (let r = 0; r < 12; r++) {
    const a = ti[r], b = tj[r];
    for (let c = 0; c < 4; c++) {
      if (!eqR(a.v102[c], b.v102[c]) || !eqR(a.v112[c], b.v112[c])) { anyDiff = true; break; }
    }
    if (anyDiff) break;
  }
  checked++;
  if (!anyDiff) { distinct = false; console.log('NOT DISTINCT: ' + reps[i] + ' vs ' + reps[j]); }
}
console.log('[5] pairwise polynomial distinctness (' + checked + ' pairs): ' + (distinct ? 'ALL DISTINCT' : 'FAIL'));

// [6] canonical table
console.log('[6] canonical table: piece(r) = c3*s^3 + c2*s^2 + c1*s + c0 per r = s mod 12 (exact rationals)');
for (let i = 0; i < reps.length; i++) {
  console.log('REP ' + reps[i] + (i === zeroClassIdx ? '  [ZERO-CLASS]' : '') + '  classSize=' + valClasses[i].length + '  members=' + valClasses[i].join('|'));
}
for (const row of table) {
  const f = cs => cs.map(str).join(',');
  console.log('TAB ' + row.label + ' r=' + row.r + ' v102 ' + f(row.v102) + ' v112 ' + f(row.v112));
}
console.log('# done');
