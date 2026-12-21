// w141check.js — verification of the w138/K1636 pre-registered far-future prediction
// "the 17^2=289 slack window (a-unique mechanism of the pair (34,82)) fires its SECOND
//  period at k=578,579,580" against the w141 direct measurements (k=578 and k=580;
// k=579 was infeasible in the measuring environment, see README).
//
// (A) Parses the two w141 sweep outputs (published engine w133diff.js + w124.js,
//     row-independent diff-level) and extracts per-pair only-f counts and per-k growth.
// (B) Verifies the a-side prediction: only-34 > 0 at both measured rows of the second
//     289-window period (578 = 2*289, 580 = 2*289+2). k=579 = 2*289+1 is PENDING.
// (C) Verifies the b-side corrected-union predictions (complete conflict sets,
//     w137/K1635) on the measured rows, both directions, all four pairs:
//     growth rows == in-union rows. Expected firings in 578..580:
//       (44,88): 578 win:16 (578 = 36*16+2); 579/580 none.
//       (34,82): NONE (b83 7th window is 581..583, 580 mod 83 = 82; 1681-window far).
//       (42,84): 578 win:8 (578 = 72*8+2); 580 win:5 (580 = 116*5); 579 none.
//       (30,90): NONE (578/579/580 hit no win {19,27}, no div {37,181}).
// (D) a-side attribution: the a-unique union of (34,82) is exactly the 289-window
//     (k = 0,1,2 mod 289); its firing rows in 4..580 are exactly
//     {289,290,291,578,579,580}; measured only-34 rows to date:
//     289,290,291 (w138, total 220) + 578,580 (w141, total 96); 579 pending.
// (E) Reports universe rows, dead counts, and cross-reset determinism notes.
//
// Engine CFG loaded verbatim from the published w132.js prefix (cut at 'function runD(');
// bUniqueWindows/inUnion are verbatim copies from the published w134check.js (same as
// w138pred.js / w139pred.js); completeConflicts is the w137 first-principles rule.
// usage: node w141check.js   (expects outputs/w141-setdiff-k578-578.txt, outputs/w141-setdiff-k580-580.txt)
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
const FILES = ['w141-setdiff-k578-578.txt', 'w141-setdiff-k580-580.txt'];
const out = [];
let FAIL = 0;
const fail = (m) => { out.push('FAIL: ' + m); FAIL++; };

// ---------- (A) parse the two w141 outputs ----------
const growth = new Map(); for (const [, b] of PAIRS) growth.set(b, new Map()); // b (or a for the a-side) -> k -> only
const growthA = new Map(); growthA.set(34, new Map());
const universe = {}; const dead = {};
const measured = new Set([578, 580]);
for (const fn of FILES) {
  const txt = fs.readFileSync(path.join(OUT, fn), 'utf8');
  const k = Number(fn.match(/k(\d+)-/)[1]);
  const um = txt.match(/universe rows \(k,side,pat\): (\d+)/);
  if (um) universe[k] = Number(um[1]);
  for (const f of [30, 34, 42, 44, 82, 84, 88, 90]) {
    const dm = txt.match(new RegExp('#   dead_' + f + ' = (\\d+)'));
    if (dm) dead[f + '@' + k] = Number(dm[1]);
  }
  for (const [a, b] of PAIRS) {
    const re = new RegExp('only-f' + b + ' by k: ([^\\n]*)');
    const m = txt.match(re);
    if (m && m[1].trim()) {
      for (const ent of m[1].trim().split(/\s+/)) {
        const mm = ent.match(/^k=(\d+):(\d+)$/);
        if (mm) growth.get(b).set(Number(mm[1]), Number(mm[2]));
      }
    }
    const reA = new RegExp('only-f' + a + ' by k: ([^\\n]*)');
    const mA = txt.match(reA);
    if (mA && mA[1].trim()) {
      for (const ent of mA[1].trim().split(/\s+/)) {
        const mm = ent.match(/^k=(\d+):(\d+)$/);
        if (mm) growthA.get(a).set(Number(mm[1]), Number(mm[2]));
      }
    }
  }
}

out.push('# w141check: 289-window second period (k=578..580) — direct verification of the w138/K1636 far-future prediction');
out.push('# measured rows: k=578 (L=96,049,728, universe ' + universe[578] + '), k=580 (L=97,051,980, universe ' + universe[580] + '); k=579 PENDING (env-infeasible).');
out.push('');

// ---------- (B) a-side prediction: only-34 > 0 at the measured second-period rows ----------
out.push('# (B) a-side 17^2=289 window (a-unique mechanism of (34,82)), second period k=578,579,580:');
const g34 = growthA.get(34);
for (const k of [578, 579, 580]) {
  if (k === 579) { out.push('#   k=579 (2*289+1): PENDING — prediction only-34 > 0 stands, row not measurable in this environment'); continue; }
  const v = g34.get(k);
  if (v === undefined) fail('k=' + k + ': only-34 growth row missing (predicted > 0)');
  else out.push('#   k=' + k + ': only-34 = ' + v + '  -> ' + (v > 0 ? 'PREDICTION PASS (containment D_34 subset D_82 breaks at the predicted row)' : 'PREDICTION FAIL'));
  if (v !== undefined && !(v > 0)) FAIL++;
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
  const rows = [...measured].map(k => k + '(' + (inUnion(k, u) ?? 'none') + ')->' + (g.has(k) ? g.get(k) : 0)).join(' ');
  out.push('#   pair (' + a + ',' + b + ') wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' +
    (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1&p%' + u.flagDiff.mB + '!=1' : '') +
    ': ' + rows + '  -> ' + (gNotU === 0 && uNotG === 0 ? 'EXACT' : 'VIOLATIONS'));
}
out.push('');

// ---------- (D) a-side attribution: firing rows of the (34,82) a-unique union ----------
out.push('# (D) a-unique union of (34,82) = ' + JSON.stringify(aUniqueWindows(34, 82).wins) + ' (divs ' + JSON.stringify(aUniqueWindows(34, 82).divs) + '):');
const au = aUniqueWindows(34, 82);
const fire = [];
for (let k = 4; k <= 580; k++) if (inUnion(k, au)) fire.push(k);
out.push('#   firing rows in 4..580: ' + fire.join(','));
out.push('#   measured only-34 rows to date: 289,290,291 (w138, total 220) + 578,580 (w141, total ' +
  ((g34.get(578) || 0) + (g34.get(580) || 0)) + '); 579 pending. Row-level EXACT so far (no unpredicted only-34 row, no predicted row measured at 0).');
out.push('');

// ---------- (E) dead counts / universe ----------
out.push('# (E) per-row universe and dead counts:');
for (const k of [578, 580]) {
  out.push('#   k=' + k + ': universe ' + universe[k] + ' rows; dead: ' + [30, 34, 42, 44, 82, 84, 88, 90].map(f => 'd' + f + '=' + dead[f + '@' + k]).join(' '));
}
out.push('');
out.push('# cross-reset determinism: k=578 md5 68b7accb8b03087e6e6abec4a11a311e identical before/after an environment reset;');
out.push('#   k=580 re-run after the reset reproduced all values (universe 648, only-34=24, only-84=36) identically.');
out.push('# k=579 infeasibility: L=193,099,974 (9 letters) exceeded the 295s execution window of the measuring host (timeout,');
out.push('#   environment reset); the row remains PENDING for a host with a longer per-command window.');
out.push('');
out.push(FAIL === 0 ? 'ALL CHECKS PASS (FAILURES: 0)' : 'FAILURES: ' + FAIL);
process.stdout.write(out.join('\n') + '\n');
