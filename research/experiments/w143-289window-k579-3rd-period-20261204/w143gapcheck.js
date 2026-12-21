// w143gapcheck.js — verification of the w139/K1637 pre-registered growth-row predictions
// on the two gap chunks k=335..339 and k=345..354 that w139 could not measure within its
// 295s per-command window (measured here by w143 background execution), plus a full-band
// closure check: with the gap chunks filled, k=301..365 is completely measured (65/65 rows)
// and the pre-registered prediction sets are verified in both directions over the whole band.
//
// (A) Predictor regression: recomputes the corrected-union growth rows for k=301..365 with
//     the verbatim union machinery and requires exact equality with the PUBLISHED pre-
//     registration file (outputs/w139-pred-301-365.txt, registered before any k>300 row was
//     measured). This guards the check itself against union-code divergence from w139pred.js.
// (B) Corrected-union EXACTNESS (both directions) on the 15 gap rows, all four pairs:
//     measured growth rows == in-union rows.
// (C) Pre-registered set equality on the gap rows: measured growth rows per pair ==
//     pre-registered rows restricted to the gap, including per-row mechanism labels.
// (D) a-side containment on the gap rows: only-34 = only-44 = only-42 = only-30 = 0
//     (only-34 > 0 anywhere in 301..365 would falsify the K1637 containment-return
//     prediction; 44/42/30 are the persisting b-side containments of K1636/K1638).
// (E) Full-band closure (requires the published w139 outputs): k=301..365 all 65 rows
//     measured (w139 50 rows + w143 15 gap rows); per pair, the measured growth-row set
//     equals the pre-registered set in both directions; only-34 = 0 across the band.
// (F) Chunk-level universe/dead aggregates of the two gap outputs.
//
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js (same as
// w143check.js); completeConflicts is the w137 first-principles rule. NOTE (w142): the
// w132.js tw2Lists npgl d<=57 cap is INERT for these four pairs (v2(f) <= 3, 2^depth2 <= 32
// < 64; w142 regression 16/16 byte-identical) — the corrected union here is unaffected.
// usage: node w143gapcheck.js
//   expects outputs/w143-setdiff-k335-339.txt and outputs/w143-setdiff-k345-354.txt (w143 gap
//   measurements) and, for (E), ../w139-k301-365-predictions-20261204/outputs/*.txt (published
//   w139 outputs + pre-registration; layout matches a repository clone).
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
  const wins = []; const divs = [];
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
const GAP = [...Array(340 - 335)].map((_, i) => 335 + i).concat([...Array(355 - 345)].map((_, i) => 345 + i)); // 335..339, 345..354
const BAND = [...Array(365 - 301 + 1)].map((_, i) => 301 + i);
const OUT = path.join(__dirname, 'outputs');
const W139 = path.join(__dirname, '..', 'w139-k301-365-predictions-20261204', 'outputs');
const out = [];
let FAIL = 0;
const fail = (m) => { out.push('FAIL: ' + m); FAIL++; };

// ---------- parse the published pre-registration ----------
const PRED = path.join(W139, 'w139-pred-301-365.txt');
if (!fs.existsSync(PRED)) throw new Error('published pre-registration not found: ' + PRED);
const predTxt = fs.readFileSync(PRED, 'utf8');
const predRows = new Map(); // pair key "a,b" -> Map(k -> label)
const predRe = /# pair \((\d+),(\d+)\) corrected[^\n]*\n#\s+predicted growth rows: ([^\n]*)/g;
let pm;
while ((pm = predRe.exec(predTxt)) !== null) {
  const m = new Map();
  for (const ent of pm[3].trim().split(/\s+/)) {
    const em = ent.match(/^(\d+)\((.+)\)$/);
    if (em) m.set(Number(em[1]), em[2]);
  }
  predRows.set(pm[1] + ',' + pm[2], m);
}
if (predRows.size !== 4) { fail('pre-registration parse: expected 4 pair sections, got ' + predRows.size); }

// ---------- (A) predictor regression: recompute vs published pre-registration ----------
out.push('# (A) predictor regression: corrected union recomputed for k=301..365 vs published pre-registration');
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const recomputed = new Map();
  for (const k of BAND) { const lab = inUnion(k, u); if (lab !== null) recomputed.set(k, lab); }
  const reg = predRows.get(a + ',' + b) || new Map();
  let diff = 0;
  for (const k of BAND) {
    if (recomputed.has(k) !== reg.has(k)) { diff++; fail('pair (' + a + ',' + b + ') regression k=' + k + ': recomputed ' + (recomputed.has(k) ? recomputed.get(k) : 'none') + ' vs registered ' + (reg.has(k) ? reg.get(k) : 'none')); }
    else if (recomputed.has(k) && recomputed.get(k) !== reg.get(k)) { diff++; fail('pair (' + a + ',' + b + ') regression k=' + k + ': label ' + recomputed.get(k) + ' vs registered ' + reg.get(k)); }
  }
  out.push('#   pair (' + a + ',' + b + '): recomputed ' + recomputed.size + ' rows vs registered ' + reg.size + ' rows' + (diff === 0 ? '  -> IDENTICAL (labels included)' : '  -> ' + diff + ' DIFFS'));
}
out.push('');

// ---------- parse measurement outputs (w143 gap chunks + published w139 chunks) ----------
function parseSweep(txt, growthB, growthA, universe, dead, tag) {
  const um = txt.match(/universe rows \(k,side,pat\): (\d+)/);
  if (um) universe[tag] = Number(um[1]); else fail(tag + ': universe row missing');
  for (const f of [30, 34, 42, 44, 82, 84, 88, 90]) {
    const dm = txt.match(new RegExp('#   dead_' + f + ' = (\\d+)'));
    if (dm) dead[f + '@' + tag] = Number(dm[1]); else fail(tag + ': dead_' + f + ' missing');
  }
  for (const [a, b] of PAIRS) {
    for (const [side, map] of [[b, growthB.get(b)], [a, growthA.get(a)]]) {
      const m = txt.match(new RegExp('only-f' + side + ' by k: ([^\\n]*)'));
      if (m && m[1].trim()) {
        for (const ent of m[1].trim().split(/\s+/)) {
          const mm = ent.match(/^k=(\d+):(\d+)$/);
          if (mm) map.set(Number(mm[1]), Number(mm[2]));
        }
      }
    }
  }
}
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map()); // b -> k -> only-b
const growthA = new Map(); for (const [a] of PAIRS) growthA.set(a, new Map());   // a -> k -> only-a
const universe = {}; const dead = {};
const gapFiles = ['w143-setdiff-k335-339.txt', 'w143-setdiff-k345-354.txt'];
const gapPresent = gapFiles.filter(fn => fs.existsSync(path.join(OUT, fn)));
const w139Files = fs.existsSync(W139) ? fs.readdirSync(W139).filter(n => /^w139-setdiff-k\d+-\d+\.txt$/.test(n)).sort() : [];
for (const fn of gapPresent) parseSweep(fs.readFileSync(path.join(OUT, fn), 'utf8'), growth, growthA, universe, dead, fn.replace(/^w143-setdiff-/, '').replace(/\.txt$/, ''));
for (const fn of w139Files) parseSweep(fs.readFileSync(path.join(W139, fn), 'utf8'), growth, growthA, universe, dead, fn.replace(/^w139-setdiff-/, '').replace(/\.txt$/, ''));
const measured = new Set();
for (const [, m] of growth) for (const k of m.keys()) measured.add(k);
for (const [, m] of growthA) for (const k of m.keys()) measured.add(k);
// NOTE: measured rows with NO growth anywhere do not appear in the maps; reconstruct from file names:
const measuredRows = new Set();
for (const fn of gapPresent) { const mm = fn.match(/k(\d+)-(\d+)/); for (let k = Number(mm[1]); k <= Number(mm[2]); k++) measuredRows.add(k); }
for (const fn of w139Files) { const mm = fn.match(/k(\d+)-(\d+)/); for (let k = Number(mm[1]); k <= Number(mm[2]); k++) measuredRows.add(k); }

out.push('# w143gapcheck: w139 gap chunks k=335..339 + k=345..354 measured by w143 background execution');
out.push('#   (published engine w133diff.js + w124.js, diff-level, row-independent, finite complete enumeration)');
out.push('# gap outputs present: ' + (gapPresent.length === 2 ? 'both' : gapPresent.join(', ') || 'NONE'));
out.push('# published w139 outputs found: ' + w139Files.length + ' files');
out.push('# measured rows now covering k=301..365: ' + measuredRows.size + '/65' + (measuredRows.size === 65 ? ' (BAND COMPLETE)' : ''));
out.push('');

// ---------- (B) corrected-union EXACTNESS on the 15 gap rows ----------
out.push('# (B) b-side corrected-union EXACTNESS on the gap rows (both directions):');
if (gapPresent.length < 2) fail('gap outputs missing: ' + gapFiles.filter(f => !gapPresent.includes(f)).join(', '));
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const g = growth.get(b);
  let gNotU = 0, uNotG = 0;
  for (const k of GAP) {
    const inU = inUnion(k, u) !== null;
    const isG = g.has(k);
    if (isG && !inU) { gNotU++; fail('pair (' + a + ',' + b + ') k=' + k + ': growth row not in corrected union'); }
    if (inU && !isG) { uNotG++; fail('pair (' + a + ',' + b + ') k=' + k + ': in-union row without growth'); }
  }
  const rows = GAP.map(k => k + '(' + (inUnion(k, u) ?? 'none') + ')->' + (g.has(k) ? g.get(k) : 0)).join(' ');
  out.push('#   pair (' + a + ',' + b + '): ' + rows + '  -> ' + (gNotU === 0 && uNotG === 0 ? 'EXACT (15 rows)' : 'VIOLATIONS'));
}
out.push('');

// ---------- (C) pre-registered set equality + mechanism labels on the gap rows ----------
out.push('# (C) pre-registered prediction sets (w139/K1637, registered before any k>300 measurement) on the gap rows:');
for (const [a, b] of PAIRS) {
  const reg = predRows.get(a + ',' + b) || new Map();
  const regGap = [...reg.keys()].filter(k => GAP.includes(k)).sort((x, y) => x - y);
  const g = growth.get(b);
  const measGap = GAP.filter(k => g.has(k));
  const setEq = regGap.length === measGap.length && regGap.every(k => measGap.includes(k));
  if (!setEq) fail('pair (' + a + ',' + b + '): measured gap growth rows [' + measGap.join(',') + '] != pre-registered [' + regGap.join(',') + ']');
  let labelBad = 0;
  for (const k of measGap) if (reg.get(k) !== undefined && inUnion(k, bUniqueWindowsCorrected(a, b)) !== reg.get(k)) { labelBad++; fail('pair (' + a + ',' + b + ') k=' + k + ': measured label ' + inUnion(k, bUniqueWindowsCorrected(a, b)) + ' != pre-registered ' + reg.get(k)); }
  out.push('#   pair (' + a + ',' + b + '): pre-registered gap rows [' + regGap.map(k => k + ':' + reg.get(k)).join(' ') + ']' +
    (setEq && labelBad === 0 ? '  -> measured growth rows MATCH the pre-registration (labels included)' : '  -> MISMATCH'));
}
out.push('');

// ---------- (D) a-side containment on the gap rows ----------
out.push('# (D) a-side containment on the gap rows (only-34/44/42/30; only-34 > 0 would falsify');
out.push('#     the K1637 containment-return prediction, 44/42/30 are the persisting b-side containments):');
for (const a of [34, 44, 42, 30]) {
  const ga = growthA.get(a);
  const hits = GAP.filter(k => ga.has(k));
  if (hits.length) fail('a=' + a + ': only-' + a + ' > 0 at gap rows ' + hits.map(k => k + ':' + ga.get(k)).join(' '));
  out.push('#   only-' + a + ': ' + (hits.length ? 'NONZERO at ' + hits.join(',') : '0 at all 15 gap rows'));
}
out.push('');

// ---------- (E) full-band closure k=301..365 ----------
out.push('# (E) full-band closure k=301..365 (w139 50 rows + w143 15 gap rows = 65/65):');
if (measuredRows.size === 65) {
  for (const [a, b] of PAIRS) {
    const reg = predRows.get(a + ',' + b) || new Map();
    const g = growth.get(b);
    const measBand = BAND.filter(k => g.has(k));
    const regBand = [...reg.keys()].sort((x, y) => x - y);
    const setEq = measBand.length === regBand.length && measBand.every(k => regBand.includes(k));
    if (!setEq) fail('pair (' + a + ',' + b + ') band: measured [' + measBand.join(',') + '] != pre-registered [' + regBand.join(',') + ']');
    out.push('#   pair (' + a + ',' + b + '): measured ' + measBand.length + ' growth rows vs pre-registered ' + regBand.length + (setEq ? '  -> EQUAL (both directions, 65/65 rows measured)' : '  -> MISMATCH'));
  }
  const g34 = growthA.get(34);
  const bad34 = BAND.filter(k => g34.has(k));
  if (bad34.length) fail('band: only-34 > 0 at k=' + bad34.join(','));
  out.push('#   only-34 across the band: ' + (bad34.length ? 'NONZERO at ' + bad34.join(',') : '0 at all 65 rows  -> K1637 containment-return prediction HOLDS on the complete band'));
  for (const a of [44, 42, 30]) {
    const ga = growthA.get(a);
    const hits = BAND.filter(k => ga.has(k));
    out.push('#   only-' + a + ' across the band: ' + (hits.length ? 'NONZERO at ' + hits.map(k => k + ':' + ga.get(k)).join(' ') : '0 at all 65 rows (containment persists)'));
  }
} else {
  out.push('#   SKIPPED: measured rows = ' + measuredRows.size + '/65 (needs the published w139 outputs + both gap chunks)');
}
out.push('');

// ---------- (F) chunk-level universe/dead aggregates ----------
out.push('# (F) chunk-level universe and dead aggregates (gap outputs):');
for (const fn of gapPresent) {
  const tag = fn.replace(/^w143-setdiff-/, '').replace(/\.txt$/, '');
  out.push('#   ' + tag + ': universe ' + (universe[tag] ?? '?') + ' rows; dead: ' + [30, 34, 42, 44, 82, 84, 88, 90].map(f => 'd' + f + '=' + (dead[f + '@' + tag] ?? '?')).join(' '));
}
out.push('');
out.push(FAIL === 0 ? 'ALL CHECKS PASS (FAILURES: 0)' : 'FAILURES: ' + FAIL);
process.stdout.write(out.join('\n') + '\n');
