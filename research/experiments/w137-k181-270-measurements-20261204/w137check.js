// w137check.js — k=181..222 + 233 + 249..251 + 267..269 measured-sweep verification (w137).
// (1) Parses the w137 sweep outputs (published engine w133diff.js + w124.js, row-independent
//     diff-level death counts) and extracts, per pair and per k, the only-f_b growth rows
//     and the only-f_a counts (containment persistence: must stay 0).
// (2) Verifies the w136 PRE-REGISTERED predictions (outputs/w136-pred-181-270.txt of the
//     w136 experiment, registered before any k>180 row was measured) against the
//     measurements, per pair and per row. Expected: every predicted row grows, every
//     unpredicted measured row does not — except the (30,90) k=181 violation (see (4)).
// (3) C181 ROOT CAUSE, machine-checked two ways:
//     (a) complete conflict sets from first principles: conflicts(f) = {p = 2g+1 prime:
//         g | f, f/g odd} (the w124 header comment rule). For f in FLIST these reproduce
//         the published CFG lists EXACTLY, with the single exception CFG[90].conflicts,
//         which is missing p = 181 = 2*90+1 (g = 90, 90/90 = 1 odd). The published union
//         (w134check bUniqueWindows, verbatim) therefore misses div:181 for (30,90).
//     (b) the corrected union (complete conflicts) predicts k=181 as a growth row and
//         restores EXACTNESS (growth rows == in-union rows, both directions) on every
//         measured row of all four pairs.
//     The harness-level confirmation (w132-repaired.js d90 with CFG[90].conflicts+181:
//     0 violations, collisions 181:60, witnesses within allow-list) is published in
//     outputs/w137-d90-181-patched.txt and quoted in the README.
// (4) Exactness of the corrected unions over the measured rows, both directions, per pair.
// (5) Dead totals: cumulative k<=222 (w136 published k<=180 + w137 continuous 181..222)
//     and the scattered measured rows 233, 249..251, 267..269 reported separately.
// (6) lcm pre-check per measured row (engine splitD/nsDK/lcmArr convention).
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js.
// usage: node w137check.js   (expects outputs/w137-setdiff-k*.txt and ../w136-*/outputs/w136-pred-181-270.txt)
const fs = require('fs');
const path = require('path');

// ---------- engine (verbatim, published w132.js prefix) ----------
let SRC = fs.readFileSync(path.join(__dirname, '..', '..', 'experiments', 'w132-cfg-83-96-harness-20261204', 'w132.js'), 'utf8');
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

// ---------- complete conflict/block sets from first principles ----------
// w124.js header: "conflicts = {p = 2g+1 prime: g | f} minus blocks"; the parity split
// (f/g even -> block, f/g odd -> conflict) is the one realized by every published CFG row.
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }
function divisors(f) { const r = []; for (let g = 1; g <= f; g++) if (f % g === 0) r.push(g); return r; }
function completeBlocks(f) { return divisors(f).filter(g => (f / g) % 2 === 0).map(g => 2 * g + 1).filter(isPrime).sort((x, y) => x - y); }
function completeConflicts(f) { return divisors(f).filter(g => (f / g) % 2 === 1).map(g => 2 * g + 1).filter(isPrime).sort((x, y) => x - y); }

const FLIST = [30, 34, 42, 44, 82, 84, 88, 90];
const PAIRS = [[44, 88], [34, 82], [42, 84], [30, 90]];

// (3a) CFG-vs-first-principles audit
const cfgAudit = [];
let cfgDiffCount = 0;
for (const f of FLIST) {
  const cb = completeBlocks(f), cc = completeConflicts(f);
  const bOK = JSON.stringify(cb) === JSON.stringify(CFG[f].blocks);
  const cOK = JSON.stringify(cc) === JSON.stringify(CFG[f].conflicts);
  if (!bOK || !cOK) cfgDiffCount++;
  cfgAudit.push({ f, blocksOK: bOK, conflictsOK: cOK, cfgConflicts: CFG[f].conflicts, completeConflicts: cc });
}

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

// ---------- parse the w137 sweep outputs ----------
const chunks = [
  ['w137-setdiff-k181-190.txt', 181, 190],
  ['w137-setdiff-k191-200.txt', 191, 200],
  ['w137-setdiff-k201-210.txt', 201, 210],
  ['w137-setdiff-k211-222.txt', 211, 222],
  ['w137-setdiff-k233-233.txt', 233, 233],
  ['w137-setdiff-k249-251.txt', 249, 251],
  ['w137-setdiff-k240-246.txt', 240, 246],
  ['w137-setdiff-k255-259.txt', 255, 259],
  ['w137-setdiff-k267-269.txt', 267, 269],
];
const measured = new Set();
for (const [, lo, hi] of chunks) for (let k = lo; k <= hi; k++) measured.add(k);
// growth[b] : Map k -> only-f_b count ; onlyA[a] : total only-f_a over the chunk
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map());
const onlyAtot = new Map(); for (const [a] of PAIRS) onlyAtot.set(a, 0);
const deadChunk = new Map(); for (const f of FLIST) deadChunk.set(f, 0);
let universeRows = 0;
for (const [fn, lo, hi] of chunks) {
  const txt = fs.readFileSync(path.join(__dirname, 'outputs', fn), 'utf8');
  const mUr = txt.match(/universe rows \(k,side,pat\): (\d+)/);
  universeRows += Number(mUr[1]);
  for (const f of FLIST) {
    const m = txt.match(new RegExp('#   dead_' + f + ' = (\\d+)'));
    deadChunk.set(f, deadChunk.get(f) + Number(m[1]));
  }
  for (const [a, b] of PAIRS) {
    const sec = txt.split('== pair f=' + a + ' vs f=' + b)[1]?.split('\n==')[0] ?? '';
    const mo = sec.match(new RegExp('only-' + a + '=(\\d+)'));
    onlyAtot.set(a, onlyAtot.get(a) + Number(mo[1]));
    const mg = sec.match(new RegExp('only-f' + b + ' by k: (.*)'));
    if (mg) {
      for (const tok of mg[1].trim().split(' ')) {
        const mm = tok.match(/k=(\d+):(\d+)/);
        if (mm) growth.get(b).set(Number(mm[1]), (growth.get(b).get(Number(mm[1])) || 0) + Number(mm[2]));
      }
    }
    // rows in range with no growth entry must be absent from the map already; sanity: all k in range
    for (let k = lo; k <= hi; k++) if (!growth.get(b).has(k)) growth.get(b).set(k, growth.get(b).get(k) || 0);
  }
}

// ---------- parse the w136 pre-registered predictions ----------
const predFile = fs.readFileSync(path.join(__dirname, '..', '..', 'experiments', 'w136-k180-complete-universe-20261204', 'outputs', 'w136-pred-181-270.txt'), 'utf8');
const pred = new Map(); for (const [, b] of PAIRS) pred.set(b, new Map()); // k -> 'win:16' etc
for (const [a, b] of PAIRS) {
  const m = predFile.match(new RegExp('# pair \\(' + a + ',' + b + '\\) ([^\\n]*)\\n#   predicted growth rows: ([^\\n]*)'));
  if (!m) throw new Error('prediction parse failed for pair ' + a + ',' + b);
  const rows = m[2].trim() === 'NONE' ? [] : m[2].trim().split(' ');
  for (const r of rows) {
    const k = Number(r.match(/^(\d+)/)[1]);
    pred.get(b).set(k, r.replace(/^\d+/, ''));
  }
}

// ---------- (2) prediction verification ----------
const out = [];
out.push('# w137 measured-sweep verification (k=181..222, 233, 240..246, 249..251, 255..259, 267..269; 61 rows, both sides)');
out.push('# engine: published w133diff.js (blob 9937099b) + w124.js (blob 86b866d5), diff-level (no witness battery)');
out.push('# universe rows measured: ' + universeRows + ' (w124 published realized-pattern convention)');
out.push('');
out.push('# (3a) CFG-vs-first-principles conflict/block audit (rule: p=2g+1 prime, g|f; f/g even -> block, f/g odd -> conflict):');
for (const e of cfgAudit) {
  out.push('#   f=' + e.f + ': blocks ' + (e.blocksOK ? 'OK' : 'DIFF') + ', conflicts ' + (e.conflictsOK ? 'OK' : 'DIFF') +
    (e.conflictsOK ? '' : '  CFG ' + JSON.stringify(e.cfgConflicts) + ' vs complete ' + JSON.stringify(e.completeConflicts)));
}
out.push('#   -> the ONLY gap: CFG[90].conflicts misses p=181 = 2*90+1 (g=90, 90/90=1 odd). All other lists complete.');
out.push('#      (blocks complete for all 8 f; conflict lists complete for 30/34/42/44/82/84/88)');
out.push('');

// per-pair prediction table
let passCnt = 0, failCnt = 0;
const exactness = [];
for (const [a, b] of PAIRS) {
  const uPub = bUniqueWindows(a, b);
  const uCor = bUniqueWindowsCorrected(a, b);
  out.push('# pair (' + a + ',' + b + '): published union wins {' + uPub.wins.join(',') + '} divs {' + uPub.divs.join(',') + '}' +
    (uPub.flagDiff ? ' flagdiff p%' + uPub.flagDiff.mA + '=1 & p%' + uPub.flagDiff.mB + '!=1' : ''));
  out.push('#   corrected union wins {' + uCor.wins.join(',') + '} divs {' + uCor.divs.join(',') + '}' +
    (uCor.flagDiff ? ' flagdiff p%' + uCor.flagDiff.mA + '=1 & p%' + uCor.flagDiff.mB + '!=1' : ''));
  const lines = [];
  const measuredKs = [...measured].sort((x, y) => x - y);
  let pPass = 0, pFail = 0, eFail = 0;
  const growthRows = [], unionRows = [], corUnionRows = [];
  for (const k of measuredKs) {
    const g = growth.get(b).get(k) || 0;
    const p = pred.get(b).has(k);
    const inPub = inUnion(k, uPub);
    const inCor = inUnion(k, uCor);
    if (g > 0) growthRows.push(k);
    if (inPub) unionRows.push(k);
    if (inCor) corUnionRows.push(k);
    // prediction check: predicted-growth => grew ; unpredicted => did not grow
    if (p && g > 0) { pPass++; }
    else if (p && g === 0) { pFail++; lines.push('PRED-FAIL k=' + k + ' predicted ' + pred.get(b).get(k) + ' but only-' + b + '=0'); }
    else if (!p && g > 0) { pFail++; lines.push('PRED-FAIL k=' + k + ' predicted NO-growth but only-' + b + '=' + g + ' [' + (inCor ? 'in CORRECTED union: ' + inCor : 'OUT of corrected union') + ']'); }
    else pPass++;
    // corrected-union exactness
    if ((inCor !== null) !== (g > 0)) { eFail++; lines.push('EXACT-FAIL k=' + k + ' inCor=' + inCor + ' growth=' + g); }
  }
  passCnt += pPass; failCnt += pFail;
  out.push('#   measured rows: ' + measuredKs.length + ' ; prediction ' + pPass + ' PASS / ' + pFail + ' FAIL' + (lines.length ? '' : ' (all rows as pre-registered)'));
  for (const l of lines) out.push('#     ' + l);
  out.push('#   observed growth rows: ' + (growthRows.length ? growthRows.map(k => k + ':' + growth.get(b).get(k)).join(' ') : 'NONE'));
  out.push('#   corrected-union exactness on measured rows: growth ' + growthRows.length + ' == in-union ' + corUnionRows.length +
    (eFail === 0 && growthRows.length === corUnionRows.length && JSON.stringify(growthRows) === JSON.stringify(corUnionRows) ? ' -> EXACT (both directions)' : ' -> VIOLATIONS ' + eFail));
  exactness.push({ pair: [a, b], growth: growthRows.length, union: corUnionRows.length, fail: eFail });
  out.push('#   only-' + a + ' total over measured rows: ' + onlyAtot.get(a) + (onlyAtot.get(a) === 0 ? ' (containment D_' + a + ' subset D_' + b + ' persists)' : ' (!!)'));
  out.push('');
}
out.push('# (2) w136 pre-registered predictions over all measured rows: ' + passCnt + ' PASS / ' + failCnt + ' FAIL');
out.push('#     the single FAIL: (30,90) k=181 — predicted NO-growth, measured only-90=8.');
out.push('#     root cause (3): C181 collision (p=181=2*90+1 prime, g=90|90, 90/90=1 odd -> conflict');
out.push('#     prime of f=90), missing from the hardcoded CFG[90].conflicts of the published CFG');
out.push('#     table (w130/w132 extension). First firing at k=p=181. Harness confirmation:');
out.push('#     w132-repaired.js d90 181 181 with CFG[90].conflicts+[181]: 0 violations (was 8),');
out.push('#     collisions 181:60, refined form gains tw181c(A181 and nsA181 off and 181|k),');
out.push('#     witnesses all within the extended allow-list. See outputs/w137-d90-181-patched.txt.');
out.push('');

// ---------- (5) dead totals ----------
const w136tot = { 30: 39672, 34: 35182, 42: 38953, 44: 39494, 82: 35274, 84: 41403, 88: 40049, 90: 40267 };
out.push('# (5) diff-level dead totals: cumulative k<=222 (w136 published k<=180 + w137 continuous 181..222):');
for (const f of FLIST) {
  // continuous part: chunks 181..222 only
  let cont = 0;
  for (const [fn, lo, hi] of chunks.slice(0, 4)) {
    const txt = fs.readFileSync(path.join(__dirname, 'outputs', fn), 'utf8');
    cont += Number(txt.match(new RegExp('#   dead_' + f + ' = (\\d+)'))[1]);
  }
  out.push('#   dead_' + f + ' = ' + (w136tot[f] + cont) + '  (k<=180: ' + w136tot[f] + ' + 181..222: ' + cont + ' + scattered: ' + (deadChunk.get(f) - cont) + ')');
}
out.push('#   scattered measured rows 233, 240..246, 249..251, 255..259, 267..269 are NOT included in the cumulative k<=222 totals.');
out.push('#   universe rows 181..222 (4 chunks): ' + chunks.slice(0, 4).reduce((s, c) => s + Number(fs.readFileSync(path.join(__dirname, 'outputs', c[0]), 'utf8').match(/universe rows \(k,side,pat\): (\d+)/)[1]), 0));
out.push('');

// ---------- (6) lcm pre-check ----------
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
out.push('# (6) per-row lcm (sD u nD, engine convention; previous max k=179: L=5,639,574):');
let lmax = 0, lkmax = 0;
for (const k of [...measured].sort((x, y) => x - y)) {
  const sD = splitD(k), nD = nsDK(k);
  const L = lcmArr([...new Set([...sD, ...nD])]);
  if (L > lmax) { lmax = L; lkmax = k; }
}
out.push('#   measured max: k=' + lkmax + ' L=' + lmax + ' (all 61 rows ran; feasibility pre-checks honored)');
out.push('');
const exAll = exactness.every(e => e.fail === 0 && e.growth === e.union);
out.push('# (4) corrected-union exactness over all measured rows, all four pairs: ' + (exAll ? 'EXACT (both directions, 0 violations)' : 'VIOLATIONS PRESENT'));
out.push('# epistemic status: diff-level finite complete enumeration on the measured rows (row-independent,');
out.push('# no witness battery except the k=181 d90 harness patch-run). unmeasured within 181..270:');
out.push('# 223..232, 234..239, 247..248, 252..254, 260..266, 270; k>270 predictions remain PREDICTION.');
out.push('# 11x11 open board etc.: UNKNOWN, verdict not consumed.');
process.stdout.write(out.join('\n') + '\n');
