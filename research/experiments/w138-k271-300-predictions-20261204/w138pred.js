// w138pred.js — PRE-REGISTERED future predictions for the four b-unique window unions,
// k=271..300, using the CORRECTED union (complete conflict sets from first principles).
//
// Background (w137, K1635): the published w136 predictions used the hardcoded CFG conflict
// lists; the single violation (30,90) k=181 was caused by CFG[90].conflicts missing
// p=181=2*90+1. The corrected union (complete conflicts per the w124 header rule:
// conflicts = {p = 2g+1 prime: g | f, f/g odd}) restored EXACTNESS (growth rows ==
// in-union rows, both directions) on all 90 measured rows k=181..270 of all four pairs.
//
// This script:
// (A) REGRESSION: re-parses the 15 published w137 sweep outputs and re-verifies the
//     corrected-union EXACTNESS on the complete measured band k=181..270 (both directions,
//     all four pairs). The predictor must reproduce 27/3/76/27 with 0 violations before
//     any new row is predicted.
// (B) PRE-REGISTRATION: predicted only-f_b growth rows for k=271..300, with the firing
//     mechanism per row (win / div / flagdiff) and an lcm feasibility pre-check per
//     predicted row (engine sD u nD convention; reference max measured: k=269 L=19,248,564).
//
// Epistemic status: (A) is finite complete enumeration (diff-level, row-independent);
// (B) is PREDICTION, not measurement. The union==growth equivalence is machine-verified
// on the complete band k<=270; k>270 rows are falsifiable pre-registered predictions.
//
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js (same as
// w136pred.js / w137check.js); completeConflicts is the w137 first-principles rule.
// usage: node w138pred.js [kmin] [kmax]   (defaults 271 300)

const fs = require('fs');
const path = require('path');

// ---------- engine (verbatim, published w132.js prefix) ----------
let SRC = fs.readFileSync(path.join(__dirname, '..', 'w132-cfg-83-96-harness-20261204', 'w132.js'), 'utf8');
const cut = SRC.indexOf('function runD(');
if (cut < 0) throw new Error('w132.js prefix marker not found');
SRC = SRC.slice(0, cut);
eval(SRC + '\n;globalThis.__CFG = CFG;');
const CFG = globalThis.__CFG;

// ---------- b-unique window union (verbatim from published w134check.js) ----------
function primeFactors(n) { const r = []; let m = n; for (let i = 2; i * i <= m; i++) while (m % i === 0) { r.push(i); m /= i; } if (m > 1) r.push(m); return r; }
function bUniqueWindows(a, b) {
  const A = CFG[a], B = CFG[b];
  const wins = [];
  const divs = [];
  for (const p of B.blocks) {
    const Da = A.blocks.includes(p) ? blockDepthOf(a, p) : 0;
    const Db = blockDepthOf(b, p);
    for (let e = Da + 1; e <= Db; e++) wins.push(Math.pow(p, e));
  }
  for (const p of B.conflicts) if (!A.conflicts.includes(p)) divs.push(p);
  for (const p of B.slack) {
    const shared = A.slack.includes(p);
    const dA = shared ? slackDepthOf(a, p) : 1;
    const dB = slackDepthOf(b, p);
    for (let e = Math.max(2, dA + 1); e <= dB; e++) wins.push(Math.pow(p, e));
  }
  const LB = tw2Lists(B), LA = tw2Lists(A);
  for (const d of LB.npgl) if (!LA.npgl.includes(d)) wins.push(d);
  for (const g of LB.gsplit) if (!LA.gsplit.includes(g)) wins.push(g);
  let flagDiff = null;
  if (B.even && A.even && B.v2f > A.v2f) {
    const mA = Math.pow(2, A.v2f + 1), mB = Math.pow(2, B.v2f + 1);
    flagDiff = { mA, mB };
  }
  return { wins: [...new Set(wins)].sort((x, y) => x - y), divs: [...new Set(divs)].sort((x, y) => x - y), flagDiff };
}
const win3 = (k, m) => k % m === 0 || k % m === 1 || k % m === 2;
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

// ---------- complete conflict sets from first principles (w137 rule) ----------
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }
function divisors(f) { const r = []; for (let g = 1; g <= f; g++) if (f % g === 0) r.push(g); return r; }
function completeConflicts(f) { return divisors(f).filter(g => (f / g) % 2 === 1).map(g => 2 * g + 1).filter(isPrime).sort((x, y) => x - y); }

// corrected union: published bUniqueWindows with the complete conflict sets spliced in
function bUniqueWindowsCorrected(a, b) {
  const savedA = CFG[a].conflicts, savedB = CFG[b].conflicts;
  CFG[a].conflicts = completeConflicts(a);
  CFG[b].conflicts = completeConflicts(b);
  const u = bUniqueWindows(a, b);
  CFG[a].conflicts = savedA;
  CFG[b].conflicts = savedB;
  return u;
}

const PAIRS = [[44, 88], [34, 82], [42, 84], [30, 90]];
const kmin = Number(process.argv[2] || 271), kmax = Number(process.argv[3] || 300);
const out = [];

// ---------- (A) regression on the complete measured band k=181..270 ----------
const W137 = path.join(__dirname, '..', 'w137-k181-270-measurements-20261204', 'outputs');
const chunks = [
  'w137-setdiff-k181-190.txt', 'w137-setdiff-k191-200.txt', 'w137-setdiff-k201-210.txt',
  'w137-setdiff-k211-222.txt', 'w137-setdiff-k223-232.txt', 'w137-setdiff-k233-233.txt',
  'w137-setdiff-k234-239.txt', 'w137-setdiff-k240-246.txt', 'w137-setdiff-k247-248.txt',
  'w137-setdiff-k249-251.txt', 'w137-setdiff-k252-254.txt', 'w137-setdiff-k255-259.txt',
  'w137-setdiff-k260-266.txt', 'w137-setdiff-k267-269.txt', 'w137-setdiff-k270-270.txt',
];
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map()); // b -> k -> only-f_b
const measured = new Set();
for (const fn of chunks) {
  const txt = fs.readFileSync(path.join(W137, fn), 'utf8');
  const lo = Number(fn.match(/k(\d+)-/)[1]);
  const hi = Number(fn.match(/-(\d+)\.txt/)[1]);
  for (let k = lo; k <= hi; k++) measured.add(k);
  for (const [a, b] of PAIRS) {
    const re = new RegExp('only-f' + b + ' by k: ([^\\n]*)');
    const m = txt.match(re);
    if (m && m[1].trim()) {
      for (const ent of m[1].trim().split(/\s+/)) {
        const mm = ent.match(/^k=(\d+):(\d+)$/);
        if (mm) growth.get(b).set(Number(mm[1]), Number(mm[2]));
      }
    }
  }
}
out.push('# w138pred: pre-registered only-f_b growth-row predictions, k=' + kmin + '..' + kmax + ' (PREDICTION, not measurement)');
out.push('# predictor: CORRECTED union (complete conflict sets, w137/K1635) — the union that was');
out.push('# machine-verified EXACT (both directions) on the complete measured band k=181..270.');
out.push('');
out.push('# (A) regression of the corrected union on the published w137 sweep (k=181..270, 90 rows):');
let regOK = true;
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const g = growth.get(b);
  let inU = 0, both = 0, gNotU = 0, uNotG = 0;
  for (const k of measured) {
    const inUnionK = inUnion(k, u) !== null;
    const isGrowth = g.has(k);
    if (inUnionK) inU++;
    if (inUnionK && isGrowth) both++;
    if (isGrowth && !inUnionK) gNotU++;
    if (inUnionK && !isGrowth) uNotG++;
  }
  const exact = gNotU === 0 && uNotG === 0;
  if (!exact) regOK = false;
  out.push('#   pair (' + a + ',' + b + '): growth rows ' + g.size + ', in-union rows ' + inU + ', both ' + both +
    ' -> ' + (exact ? 'EXACT (both directions)' : 'VIOLATIONS g!u=' + gNotU + ' u!g=' + uNotG));
}
out.push('#   ' + (regOK ? 'REGRESSION PASS: corrected union reproduces all 90 measured rows of all four pairs.' : 'REGRESSION FAIL — predictions below are NOT registered.'));
out.push('');

// ---------- (B) pre-registration k=kmin..kmax ----------
out.push('# (B) pre-registered predictions, k=' + kmin + '..' + kmax + ' (falsifiable: a measured no-growth row');
out.push('#     listed here, or a measured growth row not listed here, falsifies the predictor):');
const predicted = new Map(); // k -> [pair mech]
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const rows = [];
  for (let k = kmin; k <= kmax; k++) {
    const w = inUnion(k, u);
    if (w) { rows.push(k + '(' + w + ')'); if (!predicted.has(k)) predicted.set(k, []); predicted.get(k).push('(' + a + ',' + b + ')' + w); }
  }
  out.push('# pair (' + a + ',' + b + ') corrected wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' +
    (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1 & p%' + u.flagDiff.mB + '!=1' : ''));
  out.push('#   predicted growth rows: ' + (rows.length ? rows.join(' ') : 'NONE'));
}
out.push('');

// ---------- lcm feasibility pre-check per predicted row ----------
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
const REFL = 19248564; // k=269, max measured lcm (w137)
out.push('# lcm pre-check (sD u nD, engine convention; reference max measured k=269: L=' + REFL.toLocaleString('en-US') + '):');
const ks = [...predicted.keys()].sort((x, y) => x - y);
let maxL = 0, maxK = 0;
for (const k of ks) {
  const L = lcmArr([...new Set([...splitD(k), ...nsDK(k)])]);
  if (L > maxL) { maxL = L; maxK = k; }
  out.push('#   k=' + k + ': L=' + L.toLocaleString('en-US') + '  [' + predicted.get(k).join(', ') + ']' +
    (L > REFL ? '  (ABOVE k=269 max — feasibility note: w135/w136/w137 ran rows by actual lcm, not estimate)' : ''));
}
out.push('#   range max: k=' + maxK + ' L=' + maxL.toLocaleString('en-US') +
  (maxL > REFL ? ' (above the k=269 reference; ~' + (maxL / 19248564).toFixed(1) + 'x)' : ' (within the k=269 reference)'));
out.push('');

// ---------- mechanism notes for the registered range ----------
out.push('# mechanism notes for k=' + kmin + '..' + kmax + ':');
// conflict-prime (divs) firings in range, per pair
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const firings = [];
  for (const p of u.divs) {
    const mult = [];
    for (let k = kmin; k <= kmax; k++) if (k % p === 0) mult.push(k);
    if (mult.length) firings.push('C' + p + ' (p=' + p + ') at k=' + mult.join(','));
  }
  if (firings.length) out.push('#   (' + a + ',' + b + ') conflict firings: ' + firings.join(' ; '));
}
// flag-diff firings in range, per pair
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  if (!u.flagDiff) continue;
  const hits = [];
  for (let k = kmin; k <= kmax; k++) {
    const ps = [...new Set(primeFactors(k))].filter(p => p !== 2);
    for (const p of ps) if (p % u.flagDiff.mA === 1 && p % u.flagDiff.mB !== 1) hits.push('k=' + k + ' flag p=' + p);
  }
  if (hits.length) out.push('#   (' + a + ',' + b + ') flag-diff firings: ' + hits.join(' ; '));
}
// next firings of the large conflict primes beyond the range (context for future lanes)
out.push('# next firings beyond the range (context): C181 (divs of (30,90)) next at k=362; C89 (b89 window of');
out.push('#   (44,88)) 4th window at k=356..358; b83 4th window at k=332..334 (pair (34,82)).');
out.push('');
out.push('# epistemic status: (A) finite complete enumeration on the measured band (diff-level, row-independent).');
out.push('#   (B) PREDICTION. Registered ' + new Date().toISOString() + ' before any k>270 row was measured.');
process.stdout.write(out.join('\n') + '\n');
