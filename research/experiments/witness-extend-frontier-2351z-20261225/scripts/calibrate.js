'use strict';
// Calibration: (1) census curve counts vs published anchors, (2) verifyConfig on all pool witnesses.
const { pts, buildCensus, verifyConfig } = require('/home/user/work/kyouen-witness/scripts/row_deficient_sat.js');
const fs = require('fs');
// anchors from K1217/K0815-era census gates (curves with >= q points)
const anchors = [
  [5, 12, 6, 212], [5, 15, 5, 629], [5, 23, 6, 996], [5, 27, 5, 2355],
  [6, 23, 6, 1890], [6, 24, 6, 2088], [6, 25, 6, 2302],
];
let fail = 0;
for (const [w, m, q, expect] of anchors) {
  const t0 = Date.now();
  const { curves } = buildCensus(w, m, q);
  const ok = curves.length === expect;
  if (!ok) fail++;
  console.log((ok ? 'PASS' : 'FAIL') + ' census ' + w + 'x' + m + ' q=' + q + ': ' + curves.length + ' (expect ' + expect + ') ' + (Date.now() - t0) + 'ms');
}
// verify all pool witnesses
const pool = fs.readFileSync('/home/user/work/kyouen-witness/ext6-root/witness-pool/found.jsonl', 'utf8').trim().split('\n').map(l => JSON.parse(l));
for (const p of pool) {
  const v = verifyConfig(p.w, p.m, p.q, p.witness);
  const cap = p.w * (p.q - 1);
  const ok = v.ok && p.witness.length <= cap - 1;
  if (!ok) fail++;
  console.log((ok ? 'PASS' : 'FAIL') + ' verify ' + p.w + 'x' + p.m + ' q=' + p.q + ' size=' + p.witness.length + ' rows=' + JSON.stringify(v.rows || v) + (v.why ? ' why=' + v.why : ''));
}
console.log(fail === 0 ? 'ALL CALIBRATION PASS' : 'CALIBRATION FAILURES: ' + fail);
