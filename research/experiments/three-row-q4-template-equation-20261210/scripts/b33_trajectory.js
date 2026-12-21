// b33_trajectory.js: exact trajectory and B(s) statistics for the (2,2,3)
// family from the published m=33 B table (counter223_B33.json, K2104).
//
// Inputs (env B33, default ../output/counter223_B33.json):
//   { m, class_counts: {s: {key: ncls}}, B: {s: {key: [c0,c1,c2,c3]}} }
// The staircase identity T_key(m) = sum_{s<=m-1} (m-s) B_key(s) reproduces
// the published per-key totals for every m <= 33 (validated here against
// the heavy-verbatim perProfile rows m=4..12, the independent 2nd
// implementation m=27..32, and the fast64 m=33 complete run).
//
// Outputs:
//   1. B(s) table (per key, per comp, class counts; family sums).
//   2. Trajectory m=4..33: family T(m), contrib*m^4 = 216*T*m/((m-1)^3(m-2))
//      (exact rational, 3-decimal print), factor-corrected 216*T/m^3,
//      local extrema and monotonicity, global minimum.
//   3. comp0 span mass (per key B(s)[0], family share per span).
//   4. Parity: mean of family B_total(s)/s over odd vs even spans.
//
// Usage: node b33_trajectory.js
'use strict';
const fs = require('fs');

const B33 = process.env.B33 || __dirname + '/../output/counter223_B33.json';
const tbl = JSON.parse(fs.readFileSync(B33, 'utf8'));
const M = tbl.m;
const SPANS = Object.keys(tbl.B).map(Number).sort((a, b) => a - b);
const KEYS = ['2,2,3', '2,3,2', '3,2,2'];

// published per-key totals (heavy verifier perProfile): m=4..12 rows are the
// fast/fast64 published values; m=27..32 are FAMILY totals from
// counter223_indep (2nd impl, "族計数"); m=33 from the fast64 complete run.
const PUB = {
  4: [650, 578, 650], 5: [1754, 1795, 1754], 6: [3566, 3800, 3566],
  7: [6177, 6549, 6177], 8: [9508, 10214, 9508], 9: [14645, 15969, 14645],
  10: [22226, 23980, 22226], 11: [31180, 33503, 31180], 12: [41922, 44830, 41922],
  33: [1068798, 1116701, 1068798],
};
const PUBFAM = {  // family totals (3-key sum), counter223_indep m=27..32
  27: 1788823, 28: 1999086, 29: 2219371, 30: 2451544, 31: 2700543, 32: 2967702,
};

// exact integer arithmetic with BigInt
const sumArr = (a) => a.reduce((x, y) => x + y, 0n);
function stairKey(m, key) {          // T_key(m) via staircase, BigInt
  let t = 0n;
  for (const s of SPANS) {
    if (s > m - 1) break;
    const bs = tbl.B[String(s)][key].map(BigInt);
    t += BigInt(m - s) * sumArr(bs);
  }
  return t;
}
function stairComp(m, key, c) {       // per-comp staircase component
  let t = 0n;
  for (const s of SPANS) {
    if (s > m - 1) break;
    t += BigInt(m - s) * BigInt(tbl.B[String(s)][key][c]);
  }
  return t;
}

const log = [];
const P = (s) => { log.push(s); console.log(s); };

P('=== b33_trajectory: (2,2,3) family B(s) table + exact trajectory (K2104/K2105) ===');
P('B33 table: ' + B33 + '  m=' + M + '  spans ' + SPANS[0] + '..' + SPANS[SPANS.length - 1]);
P('');

// ---- 1. B(s) table ----
P('--- B(s) per key (per-visit comp sums; class counts from the m=33 dump) ---');
P('s | cls[2,2,3/2,3,2/3,2,2] | B(2,2,3) | B(2,3,2) | B(3,2,2) | family total');
for (const s of SPANS) {
  const cc = tbl.class_counts[String(s)];
  const fam = sumArr(KEYS.map((k) => sumArr(tbl.B[String(s)][k].map(BigInt))));
  P([s, (cc['2,2,3'] + '/' + cc['2,3,2'] + '/' + cc['3,2,2']),
    tbl.B[String(s)]['2,2,3'].join(','), tbl.B[String(s)]['2,3,2'].join(','),
    tbl.B[String(s)]['3,2,2'].join(','), fam.toString()].join(' | '));
}
const nclsFam = Number(SPANS.reduce((a, s) => a + sumArr(KEYS.map((k) => BigInt(tbl.class_counts[String(s)][k]))), 0n));
P('family class total (sum over spans of per-key class counts) = ' + nclsFam);
P('');

// ---- 2. trajectory ----
P('--- trajectory m=4..33 (family = 3-key sum) ---');
P('m | T(2,2,3) | T(2,3,2) | T(3,2,2) | famT | famT/m^3 | contrib*m^4 | 216*famT/m^3 | val');
let prev = null, rows = [];
for (let m = 4; m <= M; m++) {
  const tk = KEYS.map((k) => stairKey(m, k));
  const fam = tk[0] + tk[1] + tk[2];
  const m3 = Number(fam) / (m * m * m);
  // contrib*m^4 = 216*T*m/((m-1)^3*(m-2)), exact rational printed at 3 decimals
  const num = 216n * fam * BigInt(m);
  const den = BigInt(m - 1) ** 3n * BigInt(m - 2);
  const cm4 = Number(num * 1000n / den) / 1000;
  const corr = 216 * m3;   // factor-corrected series
  // validation vs published
  let val = 'ok';
  const pub = PUB[m];
  if (pub) {
    for (let i = 0; i < 3; i++) {
      if (pub[i] !== null && tk[i] !== BigInt(pub[i])) val = 'MISMATCH(' + KEYS[i] + ' ' + tk[i] + ' vs ' + pub[i] + ')';
    }
  }
  if (PUBFAM[m] !== undefined && fam !== BigInt(PUBFAM[m])) {
    val = 'MISMATCH(fam ' + fam + ' vs ' + PUBFAM[m] + ')';
  }
  rows.push({ m, tk, fam, m3, cm4, corr, val });
  P([m, tk[0], tk[1], tk[2], fam, m3.toFixed(4), cm4.toFixed(3), corr.toFixed(1), val].join(' | '));
}
const bad = rows.filter((r) => r.val !== 'ok');
P('validation vs published per-key totals: ' + (bad.length === 0 ? 'ALL EXACT (m=4..12 heavy perProfile, m=27..32 indep 2nd impl, m=33 fast64)'
  : bad.map((r) => 'm=' + r.m + ' ' + r.val).join('; ')));
// extrema / monotonicity of contrib*m^4
let gm = rows[0]; for (const r of rows) if (r.cm4 < gm.cm4) gm = r;
let gM = rows[0]; for (const r of rows) if (r.cm4 > gM.cm4) gM = r;
P('contrib*m^4: global min ' + gm.cm4.toFixed(3) + ' (m=' + gm.m + '), global max ' + gM.cm4.toFixed(3) + ' (m=' + gM.m + ')');
const locals = [];
for (let i = 1; i < rows.length - 1; i++) {
  if (rows[i].cm4 < rows[i - 1].cm4 && rows[i].cm4 < rows[i + 1].cm4) locals.push('min@' + rows[i].m + '=' + rows[i].cm4.toFixed(1));
  if (rows[i].cm4 > rows[i - 1].cm4 && rows[i].cm4 > rows[i + 1].cm4) locals.push('max@' + rows[i].m + '=' + rows[i].cm4.toFixed(1));
}
P('local extrema: ' + (locals.join(', ') || 'none'));
const tail = rows.filter((r) => r.m >= 26);
let mono = true; for (let i = 1; i < tail.length; i++) if (tail[i].cm4 > tail[i - 1].cm4) mono = false;
P('m=26..33: monotone decreasing = ' + mono + '; factor-corrected 216*T/m^3 range [' +
  Math.min(...tail.map((r) => r.corr)).toFixed(0) + ', ' + Math.max(...tail.map((r) => r.corr)).toFixed(0) + ']');
// corrected-series extrema (plateau window m>=19; raw min at m=4 is trivial)
let cm = rows[0], cM = rows[0];
for (const r of rows) { if (r.corr < cm.corr) cm = r; if (r.corr > cM.corr) cM = r; }
const pw = rows.filter((r) => r.m >= 19);
let pm = pw[0], pM = pw[0];
for (const r of pw) { if (r.corr < pm.corr) pm = r; if (r.corr > pM.corr) pM = r; }
P('216*T/m^3: raw min ' + cm.corr.toFixed(1) + ' (m=' + cm.m + '), raw max ' + cM.corr.toFixed(1) + ' (m=' + cM.m + ')');
P('216*T/m^3 plateau window m>=19: min ' + pm.corr.toFixed(1) + ' (m=' + pm.m + '), max ' + pM.corr.toFixed(1) + ' (m=' + pM.m + ')');
P('');

// ---- 3. comp0 span mass ----
P('--- comp0 span mass (per-visit, from the B table; cross-check vs class dump in analyze_223_calculus) ---');
let c0tot = 0n;
for (const s of SPANS) {
  const c0 = KEYS.reduce((a, k) => a + BigInt(tbl.B[String(s)][k][0]), 0n);
  c0tot += c0;
  P('s=' + s + ' comp0=' + c0);
}
P('sum_s B(s)[0] family = ' + c0tot + '  (staircase check: comp0 T(33) family = ' +
  KEYS.reduce((a, k) => a + stairComp(33, k, 0), 0n) + ')');
P('');

// ---- 4. parity ----
P('--- parity: mean of family B_total(s)/s over odd vs even spans (s=2..32) ---');
let oddSum = 0, oddN = 0, evenSum = 0, evenN = 0;
for (const s of SPANS) {
  const fam = Number(KEYS.reduce((a, k) => a + sumArr(tbl.B[String(s)][k].map(BigInt)), 0n));
  if (s % 2 === 1) { oddSum += fam / s; oddN++; } else { evenSum += fam / s; evenN++; }
}
P('odd  spans: n=' + oddN + '  mean B(s)/s = ' + (oddSum / oddN).toFixed(2));
P('even spans: n=' + evenN + '  mean B(s)/s = ' + (evenSum / evenN).toFixed(2));
// even spans excluding s=2 (B(2)=102, B(2)/2=51 is a small-span outlier)
let eS = 0, eN = 0;
for (const s of SPANS) {
  if (s % 2 === 0 && s >= 4) { const fam = Number(KEYS.reduce((a, k) => a + sumArr(tbl.B[String(s)][k].map(BigInt)), 0n)); eS += fam / s; eN++; }
}
P('even spans s>=4: n=' + eN + '  mean B(s)/s = ' + (eS / eN).toFixed(2) + '  (s=2 outlier B/s=51 excluded)');
P('parity ratio odd/even = ' + (oddSum / oddN / (evenSum / evenN)).toFixed(4));
P('');
P('NOTE: all values exact integers from the published B table; contrib*m^4 and');
P('means are printed at fixed precision but computed exactly/resp. in double');
P('from exact integers. No universal claim beyond m <= ' + M + '.');

fs.writeFileSync(__dirname + '/../output/b33_trajectory.log', log.join('\n') + '\n');
console.log('WROTE ../output/b33_trajectory.log');
