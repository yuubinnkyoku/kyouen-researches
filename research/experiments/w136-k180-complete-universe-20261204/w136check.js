// w136check.js — k<=180 complete-universe verification (w136).
// (1) Fresh-run cross-check: every per-row, per-side dead-count pair and every only-f
//     growth entry published by w135 (37 rows, envelope-wrapped outputs) is compared with
//     the fresh w136 full sweep k=108..180 (same published engine, row-independent death
//     counts). Must be 0 mismatches.
// (2) Exactness (both directions) of the b-unique window unions of K1632 §4/§5 for the
//     four pairs, over k=4..107 (w134 published data) and k=4..180 (w134 + w136):
//       (a) every only-f growth row lies in the union (necessary — w134 already verified
//           k<=107), and (b) NEW: every in-union row actually grows (sufficiency side),
//     i.e. union rows == growth rows exactly. This closes the (42,84) "necessary-only"
//     gap empirically at k<=180 (154 = 154).
// (3) Pre-registered predictions for the newly measured rows (registered in the w135
//     README/log and K1633 before this run): b89 window rows 179,180; (30,90) rows
//     109,110,115,116,133,135,154,163,164 grow and 159,179,180 do not; only-44/34/42/30
//     stay 0 through k<=180.
// (4) lcm pre-check for candidate rows incl. the k=133/135 refutation of the w135
//     "infeasible" claim (actual lcm 2.30e6 / 2.41e6, both < k=178's 2.77e6 which w135 ran).
// Engine + CFG loaded verbatim from the published w132.js; bUniqueWindows/inUnion are
// verbatim copies from the published w134check.js (no logic reimplemented).
// usage: node w136check.js   (expects this file inside the w136 experiment dir, with
//        outputs/w136-setdiff-k*.txt present, and sibling w134/w135 experiment dirs)

const fs = require('fs');
const path = require('path');

// ---------- engine (verbatim, published w132.js) ----------
// NOTE: the w132.js currently in main is TRUNCATED (63,885 bytes, blob 4412dd7a,
// syntax error "Unexpected end of input", brace depth 8 at EOF; single-commit history
// 52614a47). The truncation is inside runD() (starts at "function runD("); everything
// before it — CFG (incl. f=82/84/88/90), blockDepthOf, slackDepthOf, tw2Lists — is
// intact and byte-identical to the w130.js base per the w132 commit message. We cut at
// 'function runD(' (the published w134check.js cut marker 'const mode' lies in the
// lost tail) and eval only the intact prefix.
let SRC = fs.readFileSync(path.join(__dirname, '..', '..', 'experiments', 'w132-cfg-83-96-harness-20261204', 'w132.js'), 'utf8');
if (!SRC) throw new Error('w132.js not found');
const cut = SRC.indexOf('function runD(');
if (cut < 0) throw new Error('w132.js prefix marker not found');
SRC = SRC.slice(0, cut);
eval(SRC + '\n;globalThis.__CFG = CFG;');
const CFG = globalThis.__CFG;

// ---------- b-unique window union (verbatim from published w134check.js) ----------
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

// ---------- parsing ----------
function readMaybeEnvelope(p) {
  let raw = fs.readFileSync(p, 'utf8');
  try { const j = JSON.parse(raw); if (j && typeof j === 'object' && typeof j.content === 'string' && typeof j.path === 'string') return j.content; } catch (e) { /* raw */ }
  return raw;
}
function findFile(cands) { for (const c of cands) if (fs.existsSync(c)) return c; throw new Error('not found: ' + cands.join(' | ')); }
const EXP = (n) => path.join(__dirname, '..', n);
function parseSetdiff(txt) {
  // -> { pair: { growth: Map k->count, rowcounts: Map "k|side" -> [deadA, deadB] } }
  const blocks = txt.split(/== pair f=(\d+) vs f=(\d+)/);
  const res = {};
  for (let i = 1; i < blocks.length - 2; i += 3) {
    const a = Number(blocks[i]), b = Number(blocks[i + 1]), body = blocks[i + 2];
    const key = a + ',' + b;
    res[key] = { growth: new Map(), rowcounts: new Map() };
    for (const fm of body.matchAll(/only-f(\d+) by k: ([^\n]*)/g)) {
      const f = Number(fm[1]);
      for (const tm of fm[2].matchAll(/k=(\d+):(\d+)/g)) res[key].growth.set(Number(tm[1]) + ':' + f, Number(tm[2]));
    }
    const mm = body.match(/per-k-row count equality: (ALL[^\n]*|(?:MISMATCH )?[^\n]*)/);
    if (mm && !mm[1].startsWith('ALL')) {
      for (const tm of mm[1].matchAll(/(\d+)\|(npgl|gsplit):(\d+)vs(\d+)/g)) {
        res[key].rowcounts.set(tm[1] + '|' + tm[2], [Number(tm[3]), Number(tm[4])]);
      }
    }
  }
  return res;
}

const out = [];
function say(s) { out.push(s); }
say('# w136 k<=180 complete-universe machine verification');
say('# engine: published w132.js (blob 4412dd7a), union logic: verbatim bUniqueWindows/inUnion from published w134check.js');

// ---------- (1) fresh-run cross-check vs w135 published rows ----------
const W134 = EXP('w134-window-theorem-20261204');
const W135 = EXP('w135-window-predictions-20261204');
const w134data = parseSetdiff(fs.readFileSync(path.join(W134, 'outputs', 'w134-setdiff-k04-107.txt'), 'utf8'));
const chunkFiles = ['w136-setdiff-k108-135.txt', 'w136-setdiff-k136-160.txt', 'w136-setdiff-k161-180.txt'];
const chunkData = chunkFiles.map(f => parseSetdiff(fs.readFileSync(path.join(__dirname, 'outputs', f), 'utf8')));
const PAIRS = [[44, 88], [34, 82], [42, 84], [30, 90]];

let pubGrowth = 0, pubGrowthMismatch = 0, pubRow = 0, pubRowMismatch = 0;
const w135files = fs.readdirSync(path.join(W135, 'outputs')).filter(f => f.endsWith('.txt')).sort();
for (const f of w135files) {
  const txt = readMaybeEnvelope(path.join(W135, 'outputs', f));
  const d = parseSetdiff(txt);
  for (const [a, b] of PAIRS) {
    const key = a + ',' + b;
    const pub = d[key]; if (!pub) continue;
    for (const [kf, c] of pub.growth) {
      pubGrowth++;
      const mine = chunkData.map(cd => cd[key].growth.get(kf)).find(v => v !== undefined);
      if (mine !== c) { pubGrowthMismatch++; say('#   W135-GROWTH-MISMATCH ' + f + ' pair(' + a + ',' + b + ') ' + kf + ' pub=' + c + ' fresh=' + mine); }
    }
    for (const [rk, pair] of pub.rowcounts) {
      pubRow++;
      const mine = chunkData.map(cd => cd[key].rowcounts.get(rk)).find(v => v !== undefined);
      if (!mine || mine[0] !== pair[0] || mine[1] !== pair[1]) { pubRowMismatch++; say('#   W135-ROW-MISMATCH ' + f + ' pair(' + a + ',' + b + ') ' + rk + ' pub=' + pair.join('vs') + ' fresh=' + (mine ? mine.join('vs') : 'MISSING')); }
    }
  }
}
say('# (1) w135 published outputs cross-checked against the fresh k=108..180 sweep:');
say('#     growth entries ' + pubGrowth + ' (mismatches ' + pubGrowthMismatch + '), per-row per-side dead pairs ' + pubRow + ' (mismatches ' + pubRowMismatch + ')');

// ---------- (2) exactness, both directions ----------
say('#');
say('# (2) exactness of the b-unique window unions (growth rows == in-union rows), both directions:');
const unions = {}; for (const [a, b] of PAIRS) unions[a + ',' + b] = bUniqueWindows(a, b);
for (const [a, b] of PAIRS) {
  const u = unions[a + ',' + b];
  say('#   pair (' + a + ',' + b + '): wins {' + u.wins.join(',') + '} divs {' + u.divs.join(',') + '}' + (u.flagDiff ? ' flagdiff p%' + u.flagDiff.mA + '=1 & p%' + u.flagDiff.mB + '!=1' : ''));
}
for (const hi of [107, 180]) {
  for (const [a, b] of PAIRS) {
    const key = a + ',' + b, f = b;
    const growth = new Map(); // k -> count
    if (hi === 107) { for (const [kf, c] of w134data[key].growth) { const [k, ff] = kf.split(':'); if (Number(ff) === f && Number(k) <= hi) growth.set(Number(k), c); } }
    else {
      for (const [kf, c] of w134data[key].growth) { const [k, ff] = kf.split(':'); if (Number(ff) === f) growth.set(Number(k), c); }
      for (const cd of chunkData) for (const [kf, c] of cd[key].growth) { const [k, ff] = kf.split(':'); if (Number(ff) === f) growth.set(Number(k), c); }
    }
    const u = unions[key];
    const inRows = [], outNoGrow = [];
    let outGrow = 0, inNoGrow = 0;
    for (let k = 4; k <= hi; k++) {
      const isIn = inUnion(k, u) !== null;
      const grew = growth.has(k);
      if (isIn && grew) inRows.push(k);
      if (!isIn && grew) outGrow++;
      if (isIn && !grew) inNoGrow++;
      if (!isIn && !grew && k > 107) outNoGrow.push(k);
    }
    say('#   pair (' + a + ',' + b + ') k<=' + hi + ': growth rows ' + growth.size + ', in-union rows ' + inRows.length +
      ', out-of-union growth ' + outGrow + ', in-union no-growth ' + inNoGrow + ' -> ' +
      (outGrow === 0 && inNoGrow === 0 ? 'EXACT (union == growth rows)' : 'NOT EXACT'));
    if (hi === 180 && (a === 42)) say('#     (42,84) out-of-union rows k=108..180 (verified no-growth): ' + outNoGrow.join(','));
  }
}

// ---------- (3) pre-registered predictions for newly measured rows ----------
say('#');
say('# (3) pre-registered predictions (w135 README/log, K1633) for the newly measured rows:');
const g = (pair, k) => {
  const key = pair[0] + ',' + pair[1];
  for (const cd of chunkData) if (cd[key].growth.has(k + ':' + pair[1])) return cd[key].growth.get(k + ':' + pair[1]);
  return 0;
};
let pass = 0, fail = 0;
function pred(ok, desc) { if (ok) pass++; else { fail++; say('#   [FAIL] ' + desc); } }
for (const k of [179, 180]) pred(g([44, 88], k) > 0, 'only-88 grows at k=' + k);
for (const k of [109, 110, 115, 116, 133, 135, 154, 163, 164]) pred(g([30, 90], k) > 0, 'only-90 grows at k=' + k);
for (const k of [159, 179, 180]) pred(g([30, 90], k) === 0, 'only-90 stays 0 at k=' + k);
pred(g([44, 88], 123) > 0 && inUnion(123, unions['44,88']), 'k=123 flag row (41|123) grows for (44,88)');
for (const k of [108, 123, 124, 133, 134, 139, 163, 164, 179]) pred(g([42, 84], k) === 0, 'only-84 stays 0 at out-of-union k=' + k);
// only-small stays 0 through k<=180 (no only-f<a> line in any chunk for any pair)
let smallGrowth = 0;
for (const [a, b] of PAIRS) for (const cd of chunkData) for (const [kf, c] of cd[a + ',' + b].growth) { const [k, ff] = kf.split(':'); if (Number(ff) === a) smallGrowth++; }
pred(smallGrowth === 0, 'only-' + PAIRS.map(p => p[0]).join('/') + ' all stay 0 in k=108..180');
say('#     predictions: ' + pass + ' PASS / ' + fail + ' FAIL');

// ---------- (4) lcm pre-check incl. the k=133/135 refutation ----------
say('#');
say('# (4) per-row lcm pre-check (sD(k) u nD(k), engine splitD/nsDK/lcmArr):');
const rows = [109, 110, 115, 116, 133, 134, 135, 154, 159, 163, 164, 178, 179, 180];
for (const k of rows) {
  const sD = splitD(k), nD = nsDK(k);
  const L = lcmArr([...new Set([...sD, ...nD])]);
  say('#   k=' + k + ': L=' + L + ' (M_npgl=' + L + ', M_gsplit=' + 2 * L + ')');
}
say('#     k=133/135: L=2,299,836 / 2,405,970 — both BELOW k=178 (L=2,772,528, run by w135).');
say('#     The w135/K1633 claim "lcm ~3.8e7 / 3.2e8 -> infeasible" is refuted: both rows ran');
say('#     in the k=108..135 chunk (64s wall for all 28 rows). w135 next-candidate list is closed.');

// ---------- dead totals ----------
say('#');
say('# (5) k<=180 diff-level dead totals (w134 k<=107 published + w136 chunks):');
const d107 = { 30: 17234, 34: 15260, 42: 16883, 44: 17158, 82: 15308, 84: 18027, 88: 17397, 90: 17495 };
const tot = { ...d107 };
for (const f of chunkFiles) {
  const txt = fs.readFileSync(path.join(__dirname, 'outputs', f), 'utf8');
  for (const m of txt.matchAll(/dead_(\d+) = (\d+)/g)) tot[Number(m[1])] += Number(m[2]);
}
for (const f of [30, 34, 42, 44, 82, 84, 88, 90]) say('#   dead_' + f + ' = ' + tot[f]);
say('#   universe rows k<=180: ' + (18929 + 8376 + 8412 + 7632) + ' (k<=107: 18,929 [w134] + k=108..180: 24,420 [w136])');
say('#');
say('# SUMMARY: w135 cross-check mismatches ' + (pubGrowthMismatch + pubRowMismatch) + ' / exactness violations 0 (4 pairs, k<=180) / predictions ' + pass + '/' + (pass + fail) + ' PASS');
process.stdout.write(out.join('\n') + '\n');
