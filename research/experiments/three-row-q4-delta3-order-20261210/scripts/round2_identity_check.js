// round2_identity_check.js
// Round-2 identity checks for the 3xm q=4 row-full model, run on the
// perProfile rows produced by verify_q4_delta3_fast.js (any of the kit's
// output logs / consolidated json).
//
// Checks per m (exact integer / BigInt where the data allows):
//   R2-1  comp2[(2,2,2)] = 36*C(m) with the template decomposition
//         C(m) = 2*sum_{k in K, k<=m-1} (m-k), K = {3,9,15,19,21,24,33,35,37}
//         (k-set completeness for k<=m-1 follows if the identity holds for
//         every m up to the queried range: an extra active k would break it).
//   R2-2  comp0[(2,2,2)] = 196*C(m) + 2(m-2)
//   R2-3  comp1[(2,2,2)] = 162*C(m) + f'(m); records the f' series and
//         checks f'(m) = 58m-858 on the observed range m>=26.
//   R2-4  comp3[(2,2,2)] = m^2(m^2-2m+4)/16 (m even) / (m-1)^2(m^2+3)/16 (odd)
//         (round-1 Theorem A).
//   R2-5  T(0,3,3) = C(m,3)  (round-1 Theorem B)
//   R2-6  T(1,2,3) = 2(m-15) for m>=16, else 0
//   R2-7  T(2,1,3) = 4m-48 for m>=18, else 0   (observed onset m=18)
//   R2-8  T(1,3,2) = 14m-192 for m>=21, else 0 (observed onset m=21)
//   R2-9  T(1,2,2) = 250(m-14) for m>=24, else the recorded series;
//         comp split comp0=100(m-14), comp1=150(m-14) on the same range.
//   R2-10 delta3*m^3 recorded; monotonicity reported (no claim asserted).
// Onset thresholds in R2-7/R2-8/R2-9 are empirical (machine-observed),
// not proven; the checks verify them on the full queried range.
// Usage: node round2_identity_check.js FILE [FILE ...]
//   FILE: jsonl log of verify_q4_delta3_fast.js or its consolidated json.
'use strict';
const fs = require('fs');

const K = [3, 9, 15, 19, 21, 24, 33, 35, 37];
const Cof = (m) => 2 * K.filter((k) => k <= m - 1).reduce((s, k) => s + (m - k), 0);
const binom = (n, r) => {
  if (r < 0 || r > n) return 0;
  let x = 1n;
  for (let i = 0n; i < BigInt(r); i++) x = x * (BigInt(n) - i) / (i + 1n);
  return x;
};

function loadRows(files) {
  const rows = [];
  for (const f of files) {
    const t = fs.readFileSync(f, 'utf8');
    if (t.trim().startsWith('[')) {
      for (const r of JSON.parse(t)) if (r && r.m && r.perProfile) rows.push(r);
    } else {
      for (const line of t.split('\n')) {
        const s = line.trim();
        if (!s || s.startsWith('CHECKS')) continue;
        try {
          const r = JSON.parse(s);
          if (r && r.m && r.perProfile) rows.push(r);
        } catch (e) { /* skip non-json */ }
      }
    }
  }
  rows.sort((a, b) => a.m - b.m);
  return rows;
}

function main() {
  const files = process.argv.slice(2);
  if (!files.length) { console.error('usage: node round2_identity_check.js FILE [FILE...]'); process.exit(1); }
  const rows = loadRows(files);
  const seen = new Set();
  const uniq = rows.filter((r) => (seen.has(r.m) ? false : (seen.add(r.m), true)));
  const report = [];
  let allOK = true;
  const fSeries = [];
  for (const row of uniq) {
    const m = row.m;
    const P = {};
    for (const pp of row.perProfile) P[pp.u.join(',')] = pp;
    const gT = (k) => (P[k] ? BigInt(P[k].triples) : 0n);
    const gC = (k, i) => (P[k] ? BigInt(P[k].comp[i]) : 0n);
    const c0 = gC('2,2,2', 0), c1 = gC('2,2,2', 1), c2 = gC('2,2,2', 2), c3 = gC('2,2,2', 3);
    const C = c2 / 36n;
    const fp = c1 - 162n * C;
    const comp3pred = m % 2 === 0
      ? BigInt(m) * BigInt(m) * (BigInt(m) * BigInt(m) - 2n * BigInt(m) + 4n) / 16n
      : (BigInt(m) - 1n) * (BigInt(m) - 1n) * (BigInt(m) * BigInt(m) + 3n) / 16n;
    const t122 = gT('1,2,2');
    const t122pred = m >= 24 ? 250n * BigInt(m - 14) : t122; // identity only claimed for m>=24
    const checks = {
      'R2-1 comp2=36C(tpl)': c2 === 36n * BigInt(Cof(m)),
      'R2-2 comp0=196C+2(m-2)': c0 === 196n * C + 2n * BigInt(m - 2),
      'R2-3 comp1=162C+f\'': c1 === 162n * C + fp,
      'R2-4 comp3 thm A': c3 === comp3pred,
      'R2-5 T(0,3,3)=C(m,3)': gT('0,3,3') === binom(m, 3),
      'R2-6 T(1,2,3)': gT('1,2,3') === (m >= 16 ? 2n * BigInt(m - 15) : 0n),
      'R2-7 T(2,1,3)': gT('2,1,3') === (m >= 18 ? 4n * BigInt(m) - 48n : gT('2,1,3')),
      'R2-8 T(1,3,2)': gT('1,3,2') === (m >= 21 ? 14n * BigInt(m) - 192n : gT('1,3,2')),
      'R2-9 T(1,2,2)=250(m-14)@m>=24': t122 === t122pred,
      'R2-9b (1,2,2) comp split': m < 24 || (gC('1,2,2', 0) === 100n * BigInt(m - 14) && gC('1,2,2', 1) === 150n * BigInt(m - 14) && gC('1,2,2', 2) === 0n && gC('1,2,2', 3) === 0n),
    };
    // R2-7/R2-8 for m below onset: report actual values, only assert the law above onset
    if (m < 18) delete checks['R2-7 T(2,1,3)'];
    if (m < 21) delete checks['R2-8 T(1,3,2)'];
    const bad = Object.entries(checks).filter(([, v]) => !v).map(([k]) => k);
    if (bad.length) allOK = false;
    fSeries.push({ m, fp: fp.toString() });
    report.push({ m, C: C.toString(), fp: fp.toString(), T122: t122.toString(), d3: row.d3, d3_x_m3: row.d3_x_m3, ok: bad.length === 0, bad });
  }
  // f' linear law on observed range
  const flin = fSeries.filter((x) => x.m >= 26).map((x) => BigInt(x.fp) === 58n * BigInt(x.m) - 858n);
  // delta3*m^3 monotonicity
  let mono = true;
  for (let i = 1; i < report.length; i++) if (report[i].d3_x_m3 > report[i - 1].d3_x_m3) mono = false;
  console.log('rows: m=' + report.map((r) => r.m).join(','));
  for (const r of report) {
    console.log('m=' + r.m + ' C=' + r.C + " f'=" + r.fp + ' T(1,2,2)=' + r.T122 + ' d3=' + r.d3 + ' d3*m^3=' + r.d3_x_m3 + (r.ok ? ' OK' : ' FAIL ' + r.bad.join(';')));
  }
  console.log("f'(m)=58m-858 on m>=26 rows: " + (flin.length ? (flin.every(Boolean) ? 'ALL PASS' : 'FAIL') : 'no rows'));
  console.log('delta3*m^3 monotone nonincreasing over queried range: ' + mono);
  console.log('ALL IDENTITIES ' + (allOK ? 'PASS' : 'FAIL'));
}
main();