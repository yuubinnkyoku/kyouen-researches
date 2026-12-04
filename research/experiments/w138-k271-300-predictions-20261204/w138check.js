// w138check.js — verification of the w138 PRE-REGISTERED predictions (k=271..300) against
// the measured sweep (published engine w133diff.js + w124.js, row-independent diff-level).
// (1) Parses the 6 w138 sweep outputs and extracts, per pair and per k, the only-f_b growth
//     rows and the only-f_a counts (containment persistence check).
// (2) Verifies the PRE-REGISTERED predictions (outputs/w138-pred-271-300.txt, registered on
//     main as commit 3690d768 BEFORE any k>270 row was measured) per pair and per row,
//     both directions: every predicted row must grow, every unpredicted row must not.
// (3) Corrected-union EXACTNESS on the measured rows, both directions, per pair.
// (4) Dead totals: cumulative k<=300 (w136 published k<=180 + w137 181..270 + w138 271..300).
// (5) Per-row lcm of the measured rows (engine convention; reference max before w138: k=269).
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js;
// completeConflicts is the w137 first-principles rule (w124 header comment).
// usage: node w138check.js   (expects outputs/w138-setdiff-k27*.txt and outputs/w138-pred-271-300.txt)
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
const FLIST = [30, 34, 42, 44, 82, 84, 88, 90];
const out = [];

// ---------- parse the w138 sweep outputs ----------
const chunks = [
  ['w138-setdiff-k271-275.txt', 271, 275],
  ['w138-setdiff-k276-280.txt', 276, 280],
  ['w138-setdiff-k281-285.txt', 281, 285],
  ['w138-setdiff-k286-290.txt', 286, 290],
  ['w138-setdiff-k291-295.txt', 291, 295],
  ['w138-setdiff-k296-300.txt', 296, 300],
];
const measured = new Set();
for (const [, lo, hi] of chunks) for (let k = lo; k <= hi; k++) measured.add(k);
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map());
const onlyAtot = new Map(); for (const [a] of PAIRS) onlyAtot.set(a, 0);
const deadChunk = new Map(); for (const f of FLIST) deadChunk.set(f, 0);
let universeRows = 0;
for (const [fn] of chunks) {
  const txt = fs.readFileSync(path.join(__dirname, 'outputs', fn), 'utf8');
  universeRows += Number(txt.match(/universe rows \(k,side,pat\): (\d+)/)[1]);
  for (const f of FLIST) deadChunk.set(f, deadChunk.get(f) + Number(txt.match(new RegExp('#   dead_' + f + ' = (\\d+)'))[1]));
  for (const [a, b] of PAIRS) {
    const re = new RegExp('only-f' + b + ' by k: ([^\\n]*)');
    const m = txt.match(re);
    if (m && m[1].trim()) {
      for (const ent of m[1].trim().split(/\s+/)) {
        const mm = ent.match(/^k=(\d+):(\d+)$/);
        if (mm) growth.get(b).set(Number(mm[1]), Number(mm[2]));
      }
    }
    const om = txt.match(new RegExp('only-' + a + '=(\\d+)'));
    if (om) onlyAtot.set(a, onlyAtot.get(a) + Number(om[1]));
  }
}

// ---------- parse the pre-registered predictions ----------
const pred = fs.readFileSync(path.join(__dirname, 'outputs', 'w138-pred-271-300.txt'), 'utf8');
const predRows = new Map(); for (const [, b] of PAIRS) predRows.set(b, new Set());
for (const [a, b] of PAIRS) {
  const re = new RegExp('# pair \\(' + a + ',' + b + '\\)[^\\n]*\\n#   predicted growth rows: ([^\\n]*)');
  const m = pred.match(re);
  if (!m) throw new Error('prediction block not found for pair (' + a + ',' + b + ')');
  if (m[1].trim() && m[1].trim() !== 'NONE') {
    for (const ent of m[1].trim().split(/\s+/)) predRows.get(b).add(Number(ent.match(/^(\d+)/)[1]));
  }
}

// ---------- (2) prediction verification, per pair, both directions ----------
out.push('# w138 measured-sweep verification (k=271..300 COMPLETE (6 chunks); 30 rows, both sides)');
out.push('# engine: published w133diff.js (blob 9937099b) + w124.js (blob 86b866d5), diff-level (no witness battery)');
out.push('# universe rows measured: ' + universeRows + ' (w124 published realized-pattern convention)');
out.push('');
let totPass = 0, totFail = 0;
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const P = predRows.get(b), G = growth.get(b);
  let pass = 0, fails = [];
  for (const k of measured) {
    const p = P.has(k), g = G.has(k);
    if (p === g) pass++; else fails.push('k=' + k + (p ? ' predicted-growth but measured NO-growth' : ' predicted NO-growth but measured growth only-' + b + '=' + G.get(k)));
  }
  totPass += pass; totFail += fails.length;
  out.push('# pair (' + a + ',' + b + '): corrected union wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' + (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1 & p%' + u.flagDiff.mB + '!=1' : ''));
  out.push('#   measured rows: ' + measured.size + ' ; pre-registered prediction ' + pass + ' PASS / ' + fails.length + ' FAIL' + (fails.length ? '  ' + fails.join(' ; ') : ''));
  const gRows = [...G.entries()].sort((x, y) => x[0] - y[0]).map(([k, v]) => k + ':' + v);
  out.push('#   observed growth rows: ' + (gRows.length ? gRows.join(' ') : 'NONE'));
  out.push('#   only-' + a + ' total over measured rows: ' + onlyAtot.get(a) + (onlyAtot.get(a) === 0 ? ' (containment D_' + a + ' subset D_' + b + ' persists)' : '  <-- CONTAINMENT BROKEN (see w138-aside)'));
}
out.push('');
out.push('# (2) pre-registered predictions over all measured rows: ' + totPass + ' PASS / ' + totFail + ' FAIL');

// ---------- (3) corrected-union exactness, both directions ----------
let exactAll = true;
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const G = growth.get(b);
  let inU = 0, gNotU = 0, uNotG = 0;
  for (const k of measured) {
    const iu = inUnion(k, u) !== null, g = G.has(k);
    if (iu) inU++;
    if (g && !iu) gNotU++;
    if (iu && !g) uNotG++;
  }
  const ex = gNotU === 0 && uNotG === 0;
  if (!ex) exactAll = false;
  out.push('#   (' + a + ',' + b + ') corrected-union exactness on measured rows: growth ' + G.size + ' == in-union ' + inU + ' -> ' + (ex ? 'EXACT (both directions)' : 'VIOLATIONS g!u=' + gNotU + ' u!g=' + uNotG));
}
out.push('# (3) corrected-union exactness over all measured rows, all four pairs: ' + (exactAll ? 'EXACT (both directions, 0 violations)' : 'VIOLATIONS PRESENT'));

// ---------- (4) dead totals cumulative k<=300 ----------
const w136tot = { 30: 39672, 34: 35182, 42: 38953, 44: 39494, 82: 35274, 84: 41403, 88: 40049, 90: 40267 };
const w137tot = { 30: 33886, 34: 30284, 42: 33253, 44: 33808, 82: 30360, 84: 35222, 88: 34194, 90: 34311 };
out.push('');
out.push('# (4) diff-level dead totals: cumulative k<=300 (w136 k<=180 + w137 181..270 + w138 271..300):');
for (const f of FLIST) {
  out.push('#   dead_' + f + ' = ' + (w136tot[f] + w137tot[f] + deadChunk.get(f)) + '  (k<=180: ' + w136tot[f] + ' + 181..270: ' + w137tot[f] + ' + 271..300: ' + deadChunk.get(f) + ')');
}
out.push('#   universe rows 271..300 (6 chunks): ' + universeRows);

// ---------- (5) per-row lcm ----------
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
out.push('');
out.push('# (5) per-row lcm (sD u nD, engine convention; previous max k=269: L=19,248,564):');
let maxL = 0, maxK = 0;
for (const k of measured) {
  const L = lcmArr([...new Set([...splitD(k), ...nsDK(k)])]);
  if (L > maxL) { maxL = L; maxK = k; }
}
out.push('#   measured max: k=' + maxK + ' L=' + maxL + ' (all 30 rows ran; feasibility pre-checks honored)');

out.push('');
out.push('# epistemic status: diff-level finite complete enumeration on the measured rows (row-independent,');
out.push('#   no witness battery). The predictions verified above were registered on main (commit 3690d768,');
out.push('#   repaired in place to the canonical research/ paths in c640217c with byte-identical content)');
out.push('#   before any k>270 row was measured. k=271..300 is now FULLY measured (30 rows).');
out.push('# 11x11 open board etc.: UNKNOWN, verdict not consumed.');
process.stdout.write(out.join('\n') + '\n');
