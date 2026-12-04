// w136pred.js — pre-registered future predictions for the four b-unique window unions
// (K1632 §4/§5, exactness closed at k<=180 by w136): predicted only-f_b growth rows for
// k=181..270, computed mechanically from the same verbatim union logic (bUniqueWindows/
// inUnion from the published w134check.js, engine CFG from the published w132.js prefix).
// A row is predicted to grow iff inUnion(k, union(a,b)) !== null; predicted no-growth
// otherwise. Epistemic status: PREDICTION (not measurement); the union==growth
// equivalence is machine-verified only up to k=180.
// usage: node w136pred.js [kmin] [kmax]   (defaults 181 270)

const fs = require('fs');
const path = require('path');

let SRC = fs.readFileSync(path.join(__dirname, '..', '..', 'experiments', 'w132-cfg-83-96-harness-20261204', 'w132.js'), 'utf8');
const cut = SRC.indexOf('function runD(');
if (cut < 0) throw new Error('w132.js prefix marker not found');
SRC = SRC.slice(0, cut);
eval(SRC + '\n;globalThis.__CFG = CFG;');
const CFG = globalThis.__CFG;

function primeFactors(n) { const r = []; let m = n; for (let i = 2; i * i <= m; i++) while (m % i === 0) { r.push(i); m /= i; } if (m > 1) r.push(m); return r; }
function bUniqueWindows(a, b) {
  const A = CFG[a], B = CFG[b];
  const wins = [];   // k mod m in {0,1,2}
  const divs = [];   // p | k
  for (const p of B.blocks) {
    const Da = A.blocks.includes(p) ? blockDepthOf(a, p) : 0;
    const Db = blockDepthOf(b, p);
    for (let e = Da + 1; e <= Db; e++) wins.push(Math.pow(p, e));
  }
  for (const p of B.conflicts) if (!A.conflicts.includes(p)) divs.push(p);
  for (const p of B.slack) {
    const shared = A.slack.includes(p);
    const dA = shared ? slackDepthOf(a, p) : 1; // slack killer needs cylinder p-part e >= 2 (j >= 1, e > j)
    const dB = slackDepthOf(b, p);
    for (let e = Math.max(2, dA + 1); e <= dB; e++) wins.push(Math.pow(p, e));
  }
  const LB = tw2Lists(B), LA = tw2Lists(A);
  for (const d of LB.npgl) if (!LA.npgl.includes(d)) wins.push(d);
  for (const g of LB.gsplit) if (!LA.gsplit.includes(g)) wins.push(g);
  let flagDiff = null;
  if (B.even && A.even && B.v2f > A.v2f) {
    const mA = Math.pow(2, A.v2f + 1), mB = Math.pow(2, B.v2f + 1);
    flagDiff = { mA, mB }; // prime p | k with p % mA === 1 && p % mB !== 1
  }
  return { wins: [...new Set(wins)].sort((x, y) => x - y), divs: [...new Set(divs)].sort((x, y) => x - y), flagDiff };
}
function win3(k, m) { const r = k % m; return r === 0 || r === 1 || r === 2; }
function inUnion(k, u) {
  if (u.wins.some(m => win3(k, m))) return 'win:' + u.wins.find(m => win3(k, m));
  if (u.divs.some(p => k % p === 0)) return 'div:' + u.divs.find(p => k % p === 0);
  if (u.flagDiff) {
    const ps = [...new Set(primeFactors(k))].filter(p => p !== 2);
    const hit = ps.find(p => p % u.flagDiff.mA === 1 && p % u.flagDiff.mB !== 1);
    if (hit !== undefined) return 'flagdiff:p=' + hit;
  }
  return null;
}

const PAIRS = [[44, 88], [34, 82], [42, 84], [30, 90]];
const kmin = Number(process.argv[2] || 181), kmax = Number(process.argv[3] || 270);
const out = [];
out.push('# w136pred: pre-registered only-f_b growth-row predictions, k=' + kmin + '..' + kmax + ' (PREDICTION, not measurement)');
out.push('# union==growth equivalence machine-verified up to k=180 (w136); beyond that this is the');
out.push('# K1632 window theorem applied forward. lcm pre-check per predicted row follows.');
for (const [a, b] of PAIRS) {
  const u = bUniqueWindows(a, b);
  const rows = [];
  for (let k = kmin; k <= kmax; k++) {
    const w = inUnion(k, u);
    if (w) rows.push(k + '(' + w + ')');
  }
  out.push('# pair (' + a + ',' + b + ') wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' + (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1 & p%' + u.flagDiff.mB + '!=1' : ''));
  out.push('#   predicted growth rows: ' + (rows.length ? rows.join(' ') : 'NONE'));
}
// lcm pre-check for every predicted row (feasibility of the future measurement run)
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
const seen = new Set();
out.push('# lcm pre-check (sD u nD, engine convention; max measured so far k=179: L=5,639,574):');
for (const [a, b] of PAIRS) {
  const u = bUniqueWindows(a, b);
  for (let k = kmin; k <= kmax; k++) {
    if (!inUnion(k, u)) continue;
    if (seen.has(k)) continue;
    seen.add(k);
    const L = lcmArr([...new Set([...splitD(k), ...nsDK(k)])]);
    out.push('#   k=' + k + ': L=' + L + (L > 5639574 ? '  (ABOVE k=179 max — check feasibility)' : ''));
  }
}
process.stdout.write(out.join('\n') + '\n');
