// indep_colfull7_check.js — independent third-party checks for the colfull7 kit.
// Shares ONLY ablib.js with the original kit (authoritative predicates).
// Axes:
//   A. SPD formula  SPD = ((b-1)/2) * (C(b,3) - (b-1)/2) / 2  for b = 9, 11, 13
//      derived from first principles by brute enumeration of height triples.
//   B. Lemma D core: every self-symmetric triple {i, m, b-1-i} (m=(b-1)/2)
//      contains the pair sum b-1; hence any two self-symmetric triples in
//      different columns conflict on the sum set (at most one such column).
//   C. Witness re-verification for the 3 SAT faces with ablib predicates,
//      read from the published battery1 JSONs.
//   D. sym7 vs sym sanity from the published battery1 JSONs: same verdict,
//      sym7 <= sym in nodes, sym7 == sym for even b.
'use strict';
const fs = require('fs');
const path = require('path');
const { forbidden4, forbidden4_rat } = require(path.join(__dirname, '..', 'published', 'ablib.js'));

let fails = 0;
function check(name, cond, detail) {
  if (cond) { console.log(`OK   ${name}${detail ? ' ' + detail : ''}`); }
  else { fails++; console.log(`BAD  ${name}${detail ? ' ' + detail : ''}`); }
}

// ---- A: SPD formula from brute force ----
function selfSymCount(b) { // number of self-symmetric height triples
  if (b % 2 === 0) return 0;
  const m = (b - 1) / 2;
  let c = 0;
  for (let i = 0; i < b; i++) for (let j = i + 1; j < b; j++) for (let k = j + 1; k < b; k++)
    if (i + k === b - 1 && 2 * j === b - 1) c++;
  return c;
}
function triplesCount(b) {
  let c = 0;
  for (let i = 0; i < b; i++) for (let j = i + 1; j < b; j++) for (let k = j + 1; k < b; k++) c++;
  return c;
}
// non-canonical triples under flip orbit {U, phi(U)}: fixed points are the
// self-symmetric ones; the rest pair up, half being non-canonical.
function nonCanonical(b) { const ss = selfSymCount(b); return (triplesCount(b) - ss) / 2; }
for (const [b, expectSPD] of [[9, 160], [11, 400], [13, 840]]) {
  const spd = selfSymCount(b) * nonCanonical(b);
  check(`A: SPD(${b}) formula`, spd === expectSPD, `computed=${spd} expected=${expectSPD} (roots=${selfSymCount(b)} nonCanon=${nonCanonical(b)})`);
  check(`A: SPD(${b}) equals README machine claim`, spd === ((b - 1) / 2) * (triplesCount(b) - (b - 1) / 2) / 2, `formula match`);
}

// ---- B: Lemma D core property ----
for (const b of [9, 11, 13, 15]) {
  if (b % 2 === 0) continue;
  const m = (b - 1) / 2;
  let allHaveB1 = true, n = 0;
  for (let i = 0; i < m; i++) {
    const k = b - 1 - i;
    const sums = [i + m, i + k, m + k];
    n++;
    if (!sums.includes(b - 1)) allHaveB1 = false;
  }
  check(`B: b=${b} all ${n} self-sym triples contain pair sum b-1`, allHaveB1);
  check(`B: b=${b} self-sym count == (b-1)/2`, n === (b - 1) / 2, `n=${n}`);
}

// ---- C: witness re-verification (published battery1 SAT faces) ----
const b1 = path.join(__dirname, '..', 'published', 'battery1');
for (const f of ['o_3x7_sym.json', 'o_3x9_sym.json', 'o_3x11_sym.json', 'o_3x7_sym7.json', 'o_3x9_sym7.json', 'o_3x11_sym7.json']) {
  const j = JSON.parse(fs.readFileSync(path.join(b1, f), 'utf8'));
  const b = j.b;
  const idxs = j.witness;
  check(`C: ${f} status SAT`, j.status === 'SAT');
  // independent verification with ablib authoritative predicates
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  let viol = 0, quads = 0;
  const N = W.length;
  for (let i1 = 0; i1 < N; i1++) for (let i2 = i1 + 1; i2 < N; i2++) for (let i3 = i2 + 1; i3 < N; i3++) for (let i4 = i3 + 1; i4 < N; i4++) {
    quads++;
    if (forbidden4(W[i1], W[i2], W[i3], W[i4]) || forbidden4_rat(W[i1], W[i2], W[i3], W[i4])) viol++;
  }
  // structural: column-full (T=3a stones, 3 per column, a columns)
  const colCount = new Array(j.a).fill(0);
  let inBoard = true;
  for (const i of idxs) { const c = Math.floor(i / b); colCount[c]++; if (i < 0 || i >= j.a * b) inBoard = false; }
  const colFull = colCount.every(c => c === 3);
  check(`C: ${f} witness ablib 0 violations`, viol === 0, `quads=${quads} viol=${viol} colFull=${colFull} inBoard=${inBoard} n=${N}`);
}

// ---- D: sym7 vs sym sanity from published battery1 ----
const pairs = [['3x6', 6], ['5x10', 10], ['5x11', 11], ['5x9', 9]];
for (const [tag, b] of pairs) {
  const s = JSON.parse(fs.readFileSync(path.join(b1, `o_${tag}_sym.json`), 'utf8'));
  const s7 = JSON.parse(fs.readFileSync(path.join(b1, `o_${tag}_sym7.json`), 'utf8'));
  check(`D: (${tag}) same verdict`, s.status === s7.status, `${s.status}/${s7.status}`);
  check(`D: (${tag}) sym7 <= sym nodes`, s7.nodes <= s.nodes, `${s7.nodes} <= ${s.nodes}`);
  if (b % 2 === 0) check(`D: (${tag}) even b: sym7 == sym`, s7.nodes === s.nodes, `${s7.nodes}==${s.nodes}`);
  else check(`D: (${tag}) odd b: symPrunedDeep == SPD prediction`, s7.symPrunedDeep === selfSymCount(b) * nonCanonical(b), `deep=${s7.symPrunedDeep} pred=${selfSymCount(b) * nonCanonical(b)}`);
}

// ---- E: regression values vs colfull6 published (K2185) ----
const reg = [
  ['3x6_noflip', 85], ['3x6_sym', 43], ['3x6_sym7', 43],
  ['5x11_noflip', 218022], ['5x11_sym', 111396], ['5x11_sym7', 109014],
  ['5x10_noflip', 48221], ['5x10_sym', 24111], ['5x10_sym7', 24111],
];
for (const [tag, nodes] of reg) {
  const j = JSON.parse(fs.readFileSync(path.join(b1, `o_${tag}.json`), 'utf8'));
  check(`E: ${tag} nodes == ${nodes}`, j.nodes === nodes, `got=${j.nodes}`);
}

console.log(fails === 0 ? 'ALL PASS' : `FAILURES=${fails}`);
process.exit(fails ? 1 : 0);
