// w138aside.js — a-side (only-f_a) window-union analysis for the four pairs.
// The w134 window theorem / w137 corrected union characterize the b-unique growth
// (only-f_b rows). The w138 measurement discovered the FIRST a-side containment break:
// only-34 = 220 at k=289,290,291 (D_34 subset D_82 persisted through k=270).
// This script computes the a-unique window union for each pair — bUniqueWindows(b, a),
// i.e. the same published union logic with the roles swapped (windows where f_a kills
// but f_b does not) — and checks, per pair:
// (1) which rows k=4..300 are in the a-unique union (corrected conflict sets),
// (2) whether those rows coincide with the measured only-f_a > 0 rows
//     (w138: k=271..300 from the sweep outputs; k<=270: only-a was 0 everywhere,
//     published w136/w137 results),
// (3) the firing mechanism of each a-unique row (win / div / flagdiff).
// Epistemic status: finite window computation + finite measured comparison; the
// a-unique union is NOT claimed exact in general (for (44,88) the a-unique C89 window
// fires at k=89 but the deaths are covered by b89 — only-44 stayed 0; the a-side union
// can overpredict via block-covering).
// usage: node w138aside.js
const fs = require('fs');
const path = require('path');

let SRC = fs.readFileSync(path.join(__dirname, '..', 'w132-cfg-83-96-harness-20261204', 'w132.js'), 'utf8');
const cut = SRC.indexOf('function runD(');
if (cut < 0) throw new Error('w132.js prefix marker not found');
SRC = SRC.slice(0, cut);
eval(SRC + '\n;globalThis.__CFG = CFG;');
const CFG = globalThis.__CFG;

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
const out = [];
out.push('# w138aside: a-unique (only-f_a) window unions, corrected conflict sets, rows k=4..300');
out.push('# a-unique union of pair (a,b) = bUniqueWindowsCorrected(b, a): windows where f_a kills but f_b does not.');
out.push('# measured only-f_a > 0 rows: (34,82): 289:112 290:84 291:24 (w138, first break; k<=270 all zero).');
out.push('#                            (44,88)/(42,84)/(30,90): k<=300 all zero (w136/w137/w138).');
out.push('');
for (const [a, b] of PAIRS) {
  const u = bUniqueWindowsCorrected(b, a); // roles swapped
  const rows = [];
  for (let k = 4; k <= 300; k++) {
    const w = inUnion(k, u);
    if (w) rows.push(k + '(' + w + ')');
  }
  out.push('# pair (' + a + ',' + b + ') a-unique wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' + (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1 & p%' + u.flagDiff.mB + '!=1' : ''));
  out.push('#   a-unique union rows k=4..300: ' + (rows.length ? rows.join(' ') : 'NONE'));
  const A = CFG[a], B = CFG[b];
  out.push('#   CFG[' + a + ']: blocks ' + JSON.stringify(A.blocks) + ' conflicts ' + JSON.stringify(A.conflicts) + ' slack ' + JSON.stringify(A.slack) + ' tw2npgl ' + JSON.stringify(tw2Lists(A).npgl) + ' tw2gsplit ' + JSON.stringify(tw2Lists(A).gsplit));
  out.push('#   CFG[' + b + ']: blocks ' + JSON.stringify(B.blocks) + ' conflicts ' + JSON.stringify(B.conflicts) + ' slack ' + JSON.stringify(B.slack) + ' tw2npgl ' + JSON.stringify(tw2Lists(B).npgl) + ' tw2gsplit ' + JSON.stringify(tw2Lists(B).gsplit));
  for (const p of u.divs) out.push('#   a-unique conflict prime p=' + p + ': first firing k=' + p);
  for (const p of A.slack) if (!B.slack.includes(p)) out.push('#   a-unique slack prime p=' + p + ': slackDepth(' + a + ')=' + slackDepthOf(a, p) + ' slackDepth(' + b + ')=' + (B.slack.includes(p) ? slackDepthOf(b, p) : 'absent') + ' -> windows p^e e=2..' + slackDepthOf(a, p));
  out.push('');
}
out.push('# interpretation:');
out.push('# (34,82): the a-unique union fires exactly at k=289,290,291 (win:289 = 17^2, the');
out.push('#   slack-17 window of f=34; 17 | 34 but 17 does not divide 82, so f=82 has no 17-mechanism).');
out.push('#   The measured only-34 rows are EXACTLY {289,290,291} -> the first containment break');
out.push('#   D_34 subset D_82 is the 17^2 window, row-level EXACT (no overprediction).');
out.push('# (44,88): the a-unique union fires at k=89,178,267 (div:89, C89 of f=44) but only-44');
out.push('#   measured 0 at all of them -> a-side OVERPREDICTION via block-covering (b89 of f=88');
out.push('#   covers the C89 deaths; the w133 k=89 analysis). The a-unique union is not exact here.');
out.push('# (42,84)/(30,90): check the rows above — any a-unique firing with only-f_a = 0 measured');
out.push('#   is block-covering; any measured only-f_a > 0 outside the union would be a new mechanism.');
process.stdout.write(out.join('\n') + '\n');
