// w139pred.js — PRE-REGISTERED future predictions for the four b-unique window unions,
// k=301..365, using the CORRECTED union (complete conflict sets from first principles).
//
// Background (w138, K1636): the corrected union (complete conflicts per the w124 header
// rule: conflicts = {p = 2g+1 prime: g | f, f/g odd}) was pre-registered for k=271..300
// (commit 3690d768) and verified 120/120 PASS, both-direction EXACT on all 30 measured
// rows. The out-of-sample verification of the corrected union is therefore complete on
// k=181..300 (120 rows). This run extends the pre-registration to k=301..365, a range
// chosen to contain four registered-mechanism events:
//   - b83 4th window 332..334 (pair (34,82), win:83)
//   - C37 9th firing k=333 (pair (30,90), div:37)
//   - b89 4th window 356..358 (pair (44,88), win:89) — and k=356 = 4*89 is ALSO the
//     4th firing of the (44,88) a-unique conflict C89 (w138-aside: predicted only-44=0,
//     b89 block coverage) — the first row where the a-unique and b-unique mechanisms
//     of the same prime fire together.
//   - C181 2nd firing k=362 (pair (30,90), div:181) — the first re-firing of the
//     conflict prime discovered at k=181 (w137); tests the p | k periodicity claim.
//   - new flag-prime candidates: (44,88) p=313 (≡9 mod 16, 6th of the family),
//     (42,84) p=317 and p=349 (≡5 mod 8).
// The range also tests the w138 containment-break attribution: the 17²=289 window of
// (34,82) has its 2nd period at k=578..580 (OUT of range), so only-34 = 0 is predicted
// for EVERY row of 301..365 — containment D_34 ⊂ D_82 is predicted to RESTORE and hold
// throughout the range (a measured only-34 > 0 at any row outside k ≡ 0,1,2 mod 289
// would refute the w138 row-level attribution).
//
// This script:
// (A) REGRESSION: re-parses the 15 published w137 sweep outputs AND the 6 published
//     w138 sweep outputs and re-verifies the corrected-union EXACTNESS on the complete
//     measured band k=181..300 (both directions, all four pairs). The predictor must
//     reproduce 27/3/76/27 (w137) and 9/0/25/9 (w138) with 0 violations before any new
//     row is predicted.
// (B) PRE-REGISTRATION: predicted only-f_b growth rows for k=301..365, with the firing
//     mechanism per row (win / div / flagdiff) and an lcm feasibility pre-check per
//     predicted row (engine sD u nD convention; reference max measured: k=299
//     L=26,463,294, w138).
//
// Epistemic status: (A) is finite complete enumeration (diff-level, row-independent);
// (B) is PREDICTION, not measurement. The union==growth equivalence is machine-verified
// on the complete band k<=300; k>300 rows are falsifiable pre-registered predictions.
//
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js (same as
// w136pred.js / w137check.js / w138pred.js); completeConflicts is the w137 first-principles rule.
// usage: node w139pred.js [kmin] [kmax]   (defaults 301 365)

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
const kmin = Number(process.argv[2] || 301), kmax = Number(process.argv[3] || 365);
const out = [];

// ---------- (A) regression on the complete measured band k=181..300 ----------
const W137 = path.join(__dirname, '..', 'w137-k181-270-measurements-20261204', 'outputs');
const W138 = path.join(__dirname, '..', 'w138-k271-300-predictions-20261204', 'outputs');
const chunks = [
  ['w137-setdiff-k181-190.txt', 181, 190], ['w137-setdiff-k191-200.txt', 191, 200], ['w137-setdiff-k201-210.txt', 201, 210],
  ['w137-setdiff-k211-222.txt', 211, 222], ['w137-setdiff-k223-232.txt', 223, 232], ['w137-setdiff-k233-233.txt', 233, 233],
  ['w137-setdiff-k234-239.txt', 234, 239], ['w137-setdiff-k240-246.txt', 240, 246], ['w137-setdiff-k247-248.txt', 247, 248],
  ['w137-setdiff-k249-251.txt', 249, 251], ['w137-setdiff-k252-254.txt', 252, 254], ['w137-setdiff-k255-259.txt', 255, 259],
  ['w137-setdiff-k260-266.txt', 260, 266], ['w137-setdiff-k267-269.txt', 267, 269], ['w137-setdiff-k270-270.txt', 270, 270],
  ['w138-setdiff-k271-275.txt', 271, 275], ['w138-setdiff-k276-280.txt', 276, 280], ['w138-setdiff-k281-285.txt', 281, 285],
  ['w138-setdiff-k286-290.txt', 286, 290], ['w138-setdiff-k291-295.txt', 291, 295], ['w138-setdiff-k296-300.txt', 296, 300],
];
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map()); // b -> k -> only-f_b
const measured = new Set();
for (const [fn, lo, hi] of chunks) {
  const txt = fs.readFileSync(path.join(fn.startsWith('w137') ? W137 : W138, fn), 'utf8');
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
out.push('# w139pred: pre-registered only-f_b growth-row predictions, k=' + kmin + '..' + kmax + ' (PREDICTION, not measurement)');
out.push('# predictor: CORRECTED union (complete conflict sets, w137/K1635) — the union that was');
out.push('# machine-verified EXACT (both directions) on the complete measured band k=181..300');
out.push('# (w137 90 rows + w138 30 rows, the latter pre-registered then verified 120/120).');
out.push('');
out.push('# (A) regression of the corrected union on the published w137+w138 sweeps (k=181..300, 120 rows):');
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
out.push('#   ' + (regOK ? 'REGRESSION PASS: corrected union reproduces all 120 measured rows of all four pairs.' : 'REGRESSION FAIL — predictions below are NOT registered.'));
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
const REFL = 26463294; // k=299, max measured lcm (w138)
out.push('# lcm pre-check (sD u nD, engine convention; reference max measured k=299: L=' + REFL.toLocaleString('en-US') + '):');
const ks = [...predicted.keys()].sort((x, y) => x - y);
let maxL = 0, maxK = 0;
for (const k of ks) {
  const L = lcmArr([...new Set([...splitD(k), ...nsDK(k)])]);
  if (L > maxL) { maxL = L; maxK = k; }
  out.push('#   k=' + k + ': L=' + L.toLocaleString('en-US') + '  [' + predicted.get(k).join(', ') + ']' +
    (L > REFL ? '  (ABOVE k=299 max — feasibility note: w135/w136/w137/w138 ran rows by actual lcm, not estimate)' : ''));
}
out.push('#   range max: k=' + maxK + ' L=' + maxL.toLocaleString('en-US') +
  (maxL > REFL ? ' (above the k=299 reference; ~' + (maxL / 26463294).toFixed(1) + 'x)' : ' (within the k=299 reference)'));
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
// next firings of the large mechanisms beyond the range (context for future lanes)
out.push('# next firings beyond the range (context): C181 (divs of (30,90)) 3rd at k=543; b83 5th window at');
out.push('#   k=415..417; b89 5th window at k=445..447; the (34,82) 17^2=289 window 2nd period at k=578..580');
out.push('#   (w138 only-34 break attribution: only-34 = 0 is predicted for EVERY row of ' + kmin + '..' + kmax + ').');
out.push('');
out.push('# epistemic status: (A) finite complete enumeration on the measured band (diff-level, row-independent).');
out.push('#   (B) PREDICTION. Registered ' + new Date().toISOString() + ' before any k>300 row was measured.');
process.stdout.write(out.join('\n') + '\n');
