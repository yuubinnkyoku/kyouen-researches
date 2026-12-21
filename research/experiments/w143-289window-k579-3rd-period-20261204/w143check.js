// w143check.js — verification of the w138/K1636 pre-registered far-future predictions
// "the 17^2=289 slack window (a-unique mechanism of the pair (34,82)) fires its SECOND
//  period at k=578,579,580 and its THIRD period at k=867,868,869" against the w143
// direct measurements (k=579 — the row that was PENDING in w141 because it exceeded
// the measuring host's 295s per-command window — plus the third-period rows
// k=867,868,869 measured in the same session).
//
// (A) Parses the w143 sweep outputs (published engine w133diff.js + w124.js,
//     row-independent diff-level) and extracts per-pair only-f counts and per-k growth.
// (B) Verifies the a-side prediction: only-34 > 0 at k=579 (2nd period completion)
//     and at k=867,868,869 (3rd period).
// (C) Verifies the b-side corrected-union predictions (complete conflict sets,
//     w137/K1635) on all measured rows, both directions, all four pairs:
//     growth rows == in-union rows. Expected firings:
//       k=579: NONE for all four pairs (the "purest" row: 579 = 2*289+1 hits no
//              b-side mechanism; 579 = 3*193, 193%8=1 & 193%16=1 so no (44,88) flagdiff).
//       k=867: (44,88) div:17 (867 = 51*17); (42,84) win:5 (867 = 173*5+2); others none.
//       k=868, 869: NONE for all four pairs.
// (D) a-side attribution: the a-unique union of (34,82) is exactly the 289-window
//     (k = 0,1,2 mod 289); its firing rows in 4..869 are exactly
//     {289,290,291,578,579,580,867,868,869}; measured only-34 rows to date:
//     289,290,291 (w138, total 220) + 578,580 (w141, total 96) + 579,867,868,869 (w143).
// (E) b-side containment persistence: only-44 = only-42 = only-30 = 0 at every
//     measured row (the three b-side containments survive both far-future periods).
// (F) Reports universe rows and dead counts per measured row.
//
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js (same as
// w138pred.js / w139pred.js / w141check.js); completeConflicts is the w137 first-principles
// rule. NOTE (w142): the w132.js tw2Lists npgl d<=57 cap is INERT for these four pairs
// (v2(f) <= 3 for f in {30,34,42,44,82,84,88,90}, so 2^depth2 <= 32 < 64; w142 regression
// 16/16 byte-identical) — the corrected union here is unaffected by the w142 fix.
// usage: node w143check.js   (expects outputs/w143-setdiff-k579-579.txt and, if present,
//                              outputs/w143-setdiff-k867-867.txt, k868, k869)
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
// a-unique union: role-swap of bUniqueWindows (f_a kills, f_b does not) — verbatim w138aside.js logic
function aUniqueWindows(a, b) { return bUniqueWindowsCorrected(b, a); }

const PAIRS = [[44, 88], [34, 82], [42, 84], [30, 90]];
const OUT = path.join(__dirname, 'outputs');
const PRESENT = fs.readdirSync(OUT).filter(n => /^w143-setdiff-k\d+-\d+\.txt$/.test(n)).sort((x, y) => Number(x.match(/k(\d+)-/)[1]) - Number(y.match(/k(\d+)-/)[1]));
const FILES = PRESENT.length ? PRESENT : ['w143-setdiff-k579-579.txt'];
const out = [];
let FAIL = 0;
const fail = (m) => { out.push('FAIL: ' + m); FAIL++; };

// ---------- (0) calibration: k=580 re-run must be byte-identical to the published w141 output ----------
const CALIB = path.join(OUT, 'w143-calib-k580-580.txt');
if (fs.existsSync(CALIB)) {
  const crypto = require('crypto');
  const md5 = crypto.createHash('md5').update(fs.readFileSync(CALIB)).digest('hex');
  const PUB = '488e6b0b5e6b0c5e415c6de73d20e80e'; // published w141-setdiff-k580-580.txt (blob 53070649653568f7bb854c3d616d20b8598fa13)
  out.push('# (0) cross-host determinism calibration: this-host re-run of k=580 (published engine, unchanged)');
  out.push('#     md5 ' + md5 + (md5 === PUB ? ' == published w141 md5  -> BYTE-IDENTICAL (3rd host)' : ' != published ' + PUB + ' -> MISMATCH'));
  out.push('');
  if (md5 !== PUB) fail('calibration k=580 md5 mismatch vs published w141 output');
}

// ---------- (A) parse the w143 outputs ----------
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map()); // b -> k -> only-b
const growthA = new Map(); for (const [a] of PAIRS) growthA.set(a, new Map());   // a -> k -> only-a
const universe = {}; const dead = {};
const measured = new Set();
const Lof = { 579: 193099974, 867: 649461030, 868: 325856748, 869: 653971164 };
for (const fn of FILES) {
  const txt = fs.readFileSync(path.join(OUT, fn), 'utf8');
  const k = Number(fn.match(/k(\d+)-/)[1]);
  measured.add(k);
  const um = txt.match(/universe rows \(k,side,pat\): (\d+)/);
  if (um) universe[k] = Number(um[1]); else fail(fn + ': universe row missing');
  for (const f of [30, 34, 42, 44, 82, 84, 88, 90]) {
    const dm = txt.match(new RegExp('#   dead_' + f + ' = (\\d+)'));
    if (dm) dead[f + '@' + k] = Number(dm[1]); else fail(fn + ': dead_' + f + ' missing');
  }
  for (const [a, b] of PAIRS) {
    for (const pair of [[b, growth.get(b)], [a, growthA.get(a)]]) {
      const side = pair[0], map = pair[1];
      const re = new RegExp('only-f' + side + ' by k: ([^\\n]*)');
      const m = txt.match(re);
      if (m && m[1].trim()) {
        for (const ent of m[1].trim().split(/\s+/)) {
          const mm = ent.match(/^k=(\d+):(\d+)$/);
          if (mm) map.set(Number(mm[1]), Number(mm[2]));
        }
      }
    }
  }
}

out.push('# w143check: 289-window 2nd-period completion (k=579) + 3rd period (k=867..869) — direct verification');
out.push('#   of the w138/K1636 far-future prediction (published engine, diff-level, row-independent)');
out.push('# measured rows this session: ' + [...measured].sort((x, y) => x - y).join(', ') +
  ' (L: ' + [...measured].sort((x, y) => x - y).map(k => k + '=' + (Lof[k] || '?')).join(', ') + ')');
out.push('# prior measured rows of the same windows: 289,290,291 (w138, only-34=220 total), 578,580 (w141, only-34=96 total)');
out.push('');

// ---------- (B) a-side prediction: only-34 > 0 at every measured 289-window row ----------
out.push('# (B) a-side 17^2=289 window (a-unique mechanism of (34,82)), periods 2 (579) and 3 (867,868,869):');
const g34 = growthA.get(34);
for (const k of [...measured].sort((x, y) => x - y)) {
  if (![579, 867, 868, 869].includes(k)) { fail('k=' + k + ': not a predicted 289-window row'); continue; }
  const v = g34.get(k);
  if (v === undefined) { fail('k=' + k + ': only-34 growth row missing (predicted > 0)'); }
  else {
    out.push('#   k=' + k + ': only-34 = ' + v + '  -> ' + (v > 0 ? 'PREDICTION PASS (containment D_34 subset D_82 breaks at the predicted row)' : 'PREDICTION FAIL'));
    if (!(v > 0)) FAIL++;
  }
}
out.push('');

// ---------- (C) b-side corrected-union EXACTNESS on the measured rows ----------
out.push('# (C) b-side corrected-union predictions on the measured rows (both directions):');
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(a, b);
  const g = growth.get(b);
  let gNotU = 0, uNotG = 0;
  for (const k of measured) {
    const inU = inUnion(k, u) !== null;
    const isG = g.has(k);
    if (isG && !inU) { gNotU++; fail('pair (' + a + ',' + b + ') k=' + k + ': growth row not in corrected union'); }
    if (inU && !isG) { uNotG++; fail('pair (' + a + ',' + b + ') k=' + k + ': in-union row without growth'); }
  }
  const rows = [...measured].sort((x, y) => x - y).map(k => k + '(' + (inUnion(k, u) ?? 'none') + ')->' + (g.has(k) ? g.get(k) : 0)).join(' ');
  out.push('#   pair (' + a + ',' + b + ') wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' +
    (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1&p%' + u.flagDiff.mB + '!=1' : '') +
    ': ' + rows + '  -> ' + (gNotU === 0 && uNotG === 0 ? 'EXACT' : 'VIOLATIONS'));
}
out.push('');

// ---------- (D) a-side attribution: firing rows of the (34,82) a-unique union ----------
const au = aUniqueWindows(34, 82);
out.push('# (D) a-unique union of (34,82) = ' + JSON.stringify(au.wins) + ' (divs ' + JSON.stringify(au.divs) + '):');
const fire = [];
for (let k = 4; k <= 869; k++) if (inUnion(k, au)) fire.push(k);
out.push('#   firing rows in 4..869: ' + fire.join(','));
const predictedWindowRows = new Set(fire);
const measuredOnly34 = [...g34.keys()].sort((x, y) => x - y);
for (const k of measuredOnly34) if (!predictedWindowRows.has(k)) fail('measured only-34 row k=' + k + ' is not a firing row of the a-unique union');
out.push('#   measured only-34 rows: 289,290,291 (w138) + 578,580 (w141) + ' + measuredOnly34.join(',') + ' (w143) — every measured only-34 row is a predicted firing row');
out.push('');

// ---------- (E) b-side containment persistence ----------
out.push('# (E) b-side containment persistence (only-44 / only-42 / only-30 = 0 at every measured row;');
out.push('#     the pair (34,82) is excluded — its a-side break only-34 > 0 is the predicted window mechanism, see (B)):');
for (const a of [44, 42, 30]) {
  const ga = growthA.get(a);
  const hits = [...measured].filter(k => ga.has(k));
  if (hits.length) { fail('pair a=' + a + ': only-' + a + ' > 0 at measured rows ' + hits.join(',')); }
  out.push('#   only-' + a + ': ' + (hits.length ? 'NONZERO at ' + hits.map(k => k + ':' + ga.get(k)).join(' ') : '0 at all ' + measured.size + ' measured rows  -> containment D_' + a + ' subset D_b persists'));
}
out.push('');

// ---------- (F) dead counts / universe ----------
out.push('# (F) per-row universe and dead counts:');
for (const k of [...measured].sort((x, y) => x - y)) {
  out.push('#   k=' + k + ': universe ' + universe[k] + ' rows; dead: ' + [30, 34, 42, 44, 82, 84, 88, 90].map(f => 'd' + f + '=' + dead[f + '@' + k]).join(' '));
}
out.push('');
out.push(FAIL === 0 ? 'ALL CHECKS PASS (FAILURES: 0)' : 'FAILURES: ' + FAIL);
process.stdout.write(out.join('\n') + '\n');
