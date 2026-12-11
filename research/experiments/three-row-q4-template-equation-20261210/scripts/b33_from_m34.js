// b33_from_m34.js: derive the per-comp B(33) breakdown of the (2,2,3) family
// from the fast64 m=34 perProfile comp arrays minus the s<=32 staircase part
// (K2104 amend 2). Also verifies the family identity
//   T(34) = T(33) + 286595 + B33_family_total
// against the counter223_indep measured B(33) per-key totals 8784/8564/8784.
//
// Usage: node b33_from_m34.js <fast64_m34_result_json_or_log>
'use strict';
const fs = require('fs');

const src = process.argv[2];
const raw = fs.readFileSync(src, 'utf8');
const cands = raw.split('\n').filter((l) => l.trim().startsWith('{') && l.includes('"m"'));
if (cands.length === 0) { console.error('no JSON result line'); process.exit(1); }
const data = JSON.parse(cands[cands.length - 1]);
const B33 = JSON.parse(fs.readFileSync(__dirname + '/../output/counter223_B33.json', 'utf8'));
const KEYS = ['2,2,3', '2,3,2', '3,2,2'];

const pp = {};
for (const e of data.perProfile) pp[e.u.join(',')] = e;
const log = [];
const P = (s) => { log.push(s); console.log(s); };
P('=== b33_from_m34: B(33) per-comp breakdown from fast64 m=34 perProfile (K2104 amend 2) ===');
P('source: ' + src + '  m=' + data.m);
const B33new = { '2,2,3': [0, 0, 0, 0], '2,3,2': [0, 0, 0, 0], '3,2,2': [0, 0, 0, 0] };
const tot34 = {};
for (const k of KEYS) {
  const e = pp[k];
  const comp = e.comp.map(Number);
  tot34[k] = Number(e.triples);
  // staircase part s<=32 at m=34
  for (const s of Object.keys(B33.B)) {
    const S = Number(s);
    for (let c = 0; c < 4; c++) B33new[k][c] += (34 - S) * B33.B[s][k][c];
  }
  // B(33)[c] = comp_c(34) - staircase part (coefficient (34-33)=1)
  const b33 = comp.map((c, i) => c - B33new[k][i]);
  B33new[k] = b33;
  P('key ' + k + ': T(34)=' + tot34[k] + ' comp=[' + comp.join(',') + ']  staircase(s<=32) sum=[' +
    [0, 1, 2, 3].map((i) => comp[i] - b33[i]).join(',') + ']  => B(33) per-comp = [' + b33.join(',') + ']');
}
const famB33 = B33new['2,2,3'].map((c, i) => c + B33new['2,3,2'][i] + B33new['3,2,2'][i]);
P('family B(33) per-comp = [' + famB33.join(',') + ']  total = ' + (famB33[0] + famB33[1] + famB33[2] + famB33[3]));
// identity check vs counter223_indep measured per-key totals (K2104 amend 1)
const INDEP = { '2,2,3': 8784, '2,3,2': 8564, '3,2,2': 8784 };
let ok = true;
for (const k of KEYS) {
  const t = B33new[k].reduce((a, b) => a + b, 0);
  P('key ' + k + ': derived B(33) total = ' + t + ' vs counter223_indep measured = ' + INDEP[k] + ' -> ' + (t === INDEP[k] ? 'EXACT' : 'MISMATCH'));
  if (t !== INDEP[k]) ok = false;
  // identity T(34) = T(33) + 286595 + B(33)
  const t33 = { '2,2,3': 1068798, '2,3,2': 1116701, '3,2,2': 1068798 }[k];
  const d3196 = { '2,2,3': 94050, '2,3,2': 98495, '3,2,2': 94050 }[k];
  const idOK = tot34[k] === t33 + d3196 + t;
  P('  identity T(34) = T(33)+' + d3196 + '+B(33): ' + (idOK ? 'EXACT' : 'MISMATCH (' + tot34[k] + ' vs ' + (t33 + d3196 + t) + ')'));
  if (!idOK) ok = false;
}
P(ok ? 'ALL EXACT: B(33) per-comp breakdown derived; m=34 (2,2,3) family now DUAL-SOURCE (fast64 + counter223_indep)'
  : 'SOME CHECKS FAILED');
fs.writeFileSync(__dirname + '/../output/b33_from_m34.log', log.join('\n') + '\n');
console.log('WROTE ../output/b33_from_m34.log');
