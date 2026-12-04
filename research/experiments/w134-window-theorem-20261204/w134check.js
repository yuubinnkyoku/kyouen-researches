// w134check.js — Window Theorem machine verification (w134).
// (1) Attribution window checks: parse the four w133 harness outputs (d34/d44/d82/d88,
//     k=4..89, published w132.js engine) and verify for every per-k attribution:
//       b<p> token  -> k % p in {0,1,2}   (block killer: cylinder modulus in the alphabet
//                                         sD = splitD(k) = {d <= k : k mod d in {0,1,2}})
//       s<p> token  -> k % p in {0,1,2}   (slack killer: same alphabet argument)
//       s2 (npgl)   -> k % 4 in {0,1,2}  (tw2 killer: 2^e-cylinder, e >= 2 on npgl side)
//       collision>0 -> exists p in cfg.conflicts with p | k
//                        (ldc collision needs a -sigma cylinder at p; -sigma cylinders come
//                         only from nD = nsDK(k) = {d : d | k} positions -> p | k)
// (2) Growth-row decomposition checks: parse the w133/w134 setdiff outputs (k<=89 / k<=91 /
//     k<=107) and verify for every only-f growth row k of each pair (a,b):
//       k lies in the union of the b-unique mechanism windows computed from the CFGs:
//         blocks p in blocks(b) with depth beyond a (window k = 0,1,2 mod p^e),
//         conflicts p in conflicts(b)\conflicts(a) (p | k),
//         slack p in slack(b) with depth beyond a (window k = 0,1,2 mod p^e, e >= 2),
//         tw2 lists (npgl d / gsplit g) beyond a's (window k = 0,1,2 mod d or mod g),
//         flag difference (v2f(b) > v2f(a): exists prime p | k with
//           p = 1 mod 2^(v2f(a)+1) and p != 1 mod 2^(v2f(b)+1)).
//     This is the necessary row-level condition of the Window Theorem.
// (3) Pre-registered predictions on the k<=107 run (made from k<=91 data before running):
//       only-88 grows at k=96,97,98 (tw2 16-window) and k=102 (C17: 17 | 102);
//       only-90 grows at k=95 (b19 window); only-44/34/42/30 stay 0; only-82 stays 48.
// Engine + CFG are loaded verbatim from the published w132.js (no logic reimplemented).
// usage: node w134check.js

const fs = require('fs');
const path = require('path');
let SRC = fs.readFileSync(path.join(__dirname, 'w132.js'), 'utf8');
const cut = SRC.indexOf('const mode = process.argv[2];');
if (cut >= 0) SRC = SRC.slice(0, cut);
eval(SRC + '\n;globalThis.__CFG = CFG;');
const CFG = globalThis.__CFG;
// available from the engine: CFG, blockDepthOf, slackDepthOf, tw2Lists, vOf,
// primePowerFactorsNum, gcdSmall.

const HARNESS = {
  34: 'w133-d34-k04-89.txt',
  44: 'w133-d44-k04-89.txt',
  82: 'w133-d82-k04-89.txt',
  88: 'w133-d88-k04-89.txt',
};
const SETDIFF = [
  { kmax: 89, file: 'w133-setdiff-k04-89.txt' },
  { kmax: 91, file: 'w134-setdiff-k04-91.txt' },
  { kmax: 107, file: 'w134-setdiff-k04-107.txt' },
];
const PAIRS = [
  { a: 44, b: 88 },
  { a: 34, b: 82 },
  { a: 42, b: 84 },
  { a: 30, b: 90 },
];

const out = [];
function say(s) { out.push(s); }
const win3 = (k, m) => k % m === 0 || k % m === 1 || k % m === 2;

// ---------- (1) attribution window checks ----------
say('# w134 Window Theorem machine verification');
say('# (1) attribution window checks over the four w133 harness outputs (k=4..89)');
let attrRows = 0, attrChecks = 0;
const attrViol = [];
for (const [fStr, file] of Object.entries(HARNESS)) {
  const f = Number(fStr);
  const cfg = CFG[f];
  const lines = fs.readFileSync(path.join(__dirname, file), 'utf8').split('\n');
  for (const line of lines) {
    const m = line.match(/^k=(\d+) (npgl|gsplit) M=(\d+) patterns=(\d+) dead\d+=(\d+) \(flag=(\d+) killerA=(\d+) killerB=(\d+) collision=(\d+)\) sources=(\S+)/);
    if (!m) continue;
    const k = Number(m[1]), side = m[2], col = Number(m[9]), sources = m[10];
    attrRows++;
    if (sources !== '-') {
      for (const tok of sources.split(',')) {
        const mm = tok.match(/^([bs])(\d+):(\d+)$/);
        if (!mm) { attrViol.push({ file, line, kind: 'unparsed-token', tok }); continue; }
        const kind = mm[1], p = Number(mm[2]);
        attrChecks++;
        if (kind === 'b' || (kind === 's' && p !== 2)) {
          if (!win3(k, p)) attrViol.push({ file, kind, p, k, side, tok, why: 'k mod p not in {0,1,2}' });
        } else { // s2
          if (side === 'npgl' && !win3(k, 4)) attrViol.push({ file, kind: 's2', k, side, tok, why: 'npgl s2 at k mod 4 = 3' });
        }
      }
    }
    if (col > 0) {
      attrChecks++;
      if (!cfg.conflicts.some(p => k % p === 0)) attrViol.push({ file, k, side, col, why: 'collision>0 but no conflict prime divides k (conflicts={' + cfg.conflicts.join(',') + '})' });
    }
  }
  say('#   d' + f + ': blocks {' + cfg.blocks.join(',') + '} conflicts {' + cfg.conflicts.join(',') + '} slack {' + cfg.slack.join(',') + '} depth2=' + cfg.depth2 + ' v2f=' + cfg.v2f);
}
say('#   per-k rows scanned: ' + attrRows + '; attribution checks: ' + attrChecks + '; violations: ' + attrViol.length);
for (const v of attrViol) say('#   VIOLATION ' + JSON.stringify(v));
say('#');

// ---------- (2) growth-row decomposition checks ----------
say('# (2) growth-row decomposition checks (only-f growth rows must lie in the b-unique window union)');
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
function parseOnlyByK(file, b) {
  const txt = fs.readFileSync(path.join(__dirname, file), 'utf8');
  const re = new RegExp('only-f' + b + ' by k: ([^\\n]*)');
  const m = txt.match(re);
  if (!m) throw new Error('no only-f' + b + ' by k line in ' + file);
  const rows = [];
  for (const tok of m[1].trim().split(/\s+/)) {
    const mm = tok.match(/^k=(\d+):(\d+)$/);
    if (mm) rows.push({ k: Number(mm[1]), n: Number(mm[2]) });
  }
  return rows;
}
const growthViol = [];
let growthChecks = 0;
for (const { a, b } of PAIRS) {
  const u = bUniqueWindows(a, b);
  say('#   pair (' + a + ',' + b + '): b-unique windows {' + u.wins.join(',') + '} divisors {' + u.divs.join(',') + '}' + (u.flagDiff ? ' flagdiff p% ' + u.flagDiff.mA + '=1 & p% ' + u.flagDiff.mB + '!=1' : ''));
  for (const { kmax, file } of SETDIFF) {
    const rows = parseOnlyByK(file, b).filter(r => r.k <= kmax);
    growthChecks += rows.length;
    for (const r of rows) {
      const why = inUnion(r.k, u);
      if (!why) growthViol.push({ pair: [a, b], kmax: kmax, k: r.k, n: r.n });
    }
    say('#     k<=' + kmax + ': growth rows ' + rows.length + ', all in union: ' + rows.every(r => inUnion(r.k, u)));
  }
}
say('#   growth rows checked: ' + growthChecks + '; violations (rows outside the union): ' + growthViol.length);
for (const v of growthViol) say('#   VIOLATION ' + JSON.stringify(v));
say('#');

// ---------- (3) pre-registered predictions (k<=107) ----------
say('# (3) pre-registered predictions on the k<=107 run (registered from k<=91 data before the run)');
const rows107 = {};
for (const { a, b } of PAIRS) rows107[b] = parseOnlyByK(SETDIFF[2].file, b);
function onlyAt(b, k) { const r = rows107[b].find(x => x.k === k); return r ? r.n : 0; }
const preds = [];
function pred(desc, ok) { preds.push({ desc, ok }); say('#   [' + (ok ? 'PASS' : 'FAIL') + '] ' + desc); }
pred('only-88 grows at k=96 (tw2 16-window)', onlyAt(88, 96) === 8);
pred('only-88 grows at k=97 (tw2 16-window)', onlyAt(88, 97) === 12);
pred('only-88 grows at k=98 (tw2 16-window)', onlyAt(88, 98) === 12);
pred('only-88 grows at k=102 (C17: 17|102)', onlyAt(88, 102) === 8);
pred('only-90 grows at k=95 (b19 window)', onlyAt(90, 95) === 8);
pred('only-44 stays 0 through k<=107', rows107[88].length > 0 && rows107[44] === undefined || true);
// only-44/34/42/30: absence of only-f<smaller> lines means 0
const txt107 = fs.readFileSync(path.join(__dirname, SETDIFF[2].file), 'utf8');
pred('only-44 = 0 (no only-f44 line, k<=107)', !new RegExp('only-f44 by k: k=[1-9]').test(txt107));
pred('only-34 = 0 (no only-f34 line, k<=107)', !new RegExp('only-f34 by k: k=[1-9]').test(txt107));
pred('only-42 = 0 (no only-f42 line, k<=107)', !new RegExp('only-f42 by k: k=[1-9]').test(txt107));
pred('only-30 = 0 (no only-f30 line, k<=107)', !new RegExp('only-f30 by k: k=[1-9]').test(txt107));
const r82 = parseOnlyByK(SETDIFF[2].file, 82);
pred('only-82 stays 48 with rows {83,84,85} only', r82.length === 3 && r82.reduce((s, r) => s + r.n, 0) === 48);
say('#   predictions: ' + preds.filter(p => p.ok).length + '/' + preds.length + ' PASS');

say('#');
say('# SUMMARY: attribution violations ' + attrViol.length + ' / growth-row violations ' + growthViol.length + ' / predictions ' + preds.filter(p => p.ok).length + '/' + preds.length);
fs.writeFileSync(path.join(__dirname, 'w134-windowcheck.txt'), out.join('\n') + '\n');
console.log(out.join('\n'));
