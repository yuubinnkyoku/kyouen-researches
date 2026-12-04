#!/usr/bin/env node
// w129diff.js — f=70..82 set-level predictions in the k<=57/k<=61 universes (w127 methodology).
// Extends the CFG-independent D_f measurement past the w128 harness frontier (f=69).
// Structural predictions from the w122-w128 classification rules, tested as set identities:
//   (34,74) 2p-family clean (2p+1=75 composite -> no f+1 block)          -> set identity
//   (34,82) 2p+1=83 prime BUT the b83 window needs k>=81 (beyond universe) -> set identity (delayed split)
//   (27,81) 3-power family: gcd(27,n)=gcd(81,n) for every unit-group order n
//           realizable at k<=61 (no p<=61 with 27|p-1; 81-cylinder unrealizable) -> set identity
//   (4,76)  identical realizable profile (blocks {3,5}, flag mod 8, no conflict, slack 19 unrealizable)
//   (26,78) contrast: f=78 = f=26 profile + b7-block (D_3=D_7=1) + b79 (unfiring) -> only-78 expected
//   (45,75) contrast: slack depths swap (3:2/5:3 at 45 vs 3:... vs 75's 3:2/5:3)
//   (72,36) contrast: f=72 = f=36 blocks + C(17) collision fires
//   (55,77) contrast: different conflict/slack mixtures
// PF-prime predictions: dead_71 = dead_73 = dead_79 = 0 (2f+1 composite: 143/147/159).
// Closes the K1623 open item ("パターン集合単位の直接 diff は未実施"): the f-collapse
// claims (count equality per k-row + killer-source equality) are upgraded to SET-level
// identity (or documented symmetric difference) of the dead pattern sets
//   D_f = { (k, side, pat) : realized pattern class contains no f-th power }.
// Core functions (splitD, nsDK, lcmArr, coprimeClasses, patternN, patternG,
// gcdSmall, primePowerFactorsNum) are the w124.js published engine, loaded verbatim
// from w124.js with only the argv tail stripped — no logic is reimplemented.
// The f-th power image parts are cached per (p, a, f); membership is checked per
// prime-power part of M exactly as in w124.js powImageData.member (CRT product).
//
// Invariant pairs (K1618/K1620/K1623 product-type + 2p-family):
//   (5,25) (9,27) (16,32) (10,50) (18,54) (34,38) (34,58)
//   (34,58) is set-identical at k<=57 (2p-family, b59 window empty) and splits
//   at k<=61 exactly when the b59 window k in {59,60,61} activates (w126).
// Contrast pairs (K1623 non-invariant, conditions (i)/(ii) fail):
//   (15,45) (22,44) (24,48)
//
// usage: node w129diff.js [kmin=4] [kmax=57]   (kmax=61 for the boundary universe)

const fs = require('fs');
const path = require('path');
let SRC = fs.readFileSync(path.join(__dirname, 'w124.js'), 'utf8');
SRC = SRC.replace(/const mode = process\.argv\[2\];[\s\S]*$/, '');
eval(SRC);

const KMIN = Number(process.argv[2] || 4);
const KMAX = Number(process.argv[3] || 57);
const FLIST = [4, 26, 27, 34, 36, 45, 55, 68, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82];
const PAIRS = [
  { a: 34, b: 74, kind: 'invariant', note: '2p-family clean (w129 NEW: 2p+1=75 composite, no f+1 block, no split at any k<=61)' },
  { a: 34, b: 82, kind: 'invariant', note: '2p-family delayed split (w129 NEW: 2p+1=83 prime but the b83 window needs k>=81, beyond the k<=61 universe)' },
  { a: 27, b: 81, kind: 'invariant', note: '3-power family (w129 NEW: gcd(27,n)=gcd(81,n) for all realizable unit-group orders at k<=61; slack depth 5 vs 4 differs only at the unrealizable 81-cylinder)' },
  { a: 4, b: 76, kind: 'invariant', note: 'identical realizable profile (w129 NEW: blocks {3,5}, flag mod 8, no conflicts, slack 19 unrealizable)' },
  { a: 26, b: 78, kind: 'contrast', note: 'f=78 = f=26 + b7-block + b79-unfiring (w129 NEW: only-78 expected from the b7 killer source)' },
  { a: 45, b: 75, kind: 'contrast', note: 'slack-depth swap 3:3/5:2 vs 3:2/5:3 (w129 NEW)' },
  { a: 36, b: 72, kind: 'contrast', note: 'f=72 = f=36 blocks + C(17) collision (w129 NEW)' },
  { a: 4, b: 68, kind: 'invariant', note: 'identical realizable profile (w129 NEW: f=68 = f=4 profile + slack 17 unrealizable; count equality 6208 observed at k<=57)' },
  { a: 68, b: 76, kind: 'invariant', note: 'identical realizable profile (w129 NEW: both are the f=4 profile + one unrealizable slack prime)' },
  { a: 55, b: 77, kind: 'contrast', note: 'conflicts {3,11,23}/slack {5,11} vs conflicts {3,23}/slack {7,11} (w129 NEW)' },
];

// cached f-th power image part sets, per (p, a, f)
const partCache = new Map();
function partSet(p, a, f) {
  const key = p + ',' + a + ',' + f;
  if (partCache.has(key)) return partCache.get(key);
  const pa = Math.pow(p, a);
  const set = new Set();
  for (let x = 1; x < pa; x++) if (gcdSmall(x, pa) === 1) {
    let y = 1;
    for (let i = 0; i < f; i++) y = (y * x) % pa;
    set.add(y);
  }
  partCache.set(key, set);
  return set;
}

// dead sets per f: Map f -> Set of "k|side|pat"
const deadSets = new Map();
for (const f of FLIST) deadSets.set(f, new Set());
// per-k-row dead counts per f (for the 108-row comparison)
const perRow = new Map();
for (const f of FLIST) perRow.set(f, new Map());
let universeRows = 0;

for (let k = KMIN; k <= KMAX; k++) {
  const sD = splitD(k), nD = nsDK(k);
  const L = lcmArr([...new Set([...sD, ...nD])]);
  for (const side of ['npgl', 'gsplit']) {
    const M = side === 'npgl' ? L : 2 * L;
    const ppf = primePowerFactorsNum(M);
    const partsByF = new Map();
    for (const f of FLIST) partsByF.set(f, ppf.map(({ p, a }) => ({ pa: Math.pow(p, a), set: partSet(p, a, f) })));
    const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
    // classification pass + per-f membership marking
    const pats = new Set();
    const hasF = new Map(); // f -> Map pat -> bool (true once an f-power is seen in the class)
    for (const f of FLIST) hasF.set(f, new Map());
    for (let r = 1; r <= M; r++) {
      if (gcdSmall(r, M) !== 1) continue;
      const pat = patOf(r);
      pats.add(pat);
      for (const f of FLIST) {
        const m = hasF.get(f);
        if (m.get(pat)) continue;
        let ok = true;
        for (const { pa, set } of partsByF.get(f)) {
          if (!set.has(((r % pa) + pa) % pa)) { ok = false; break; }
        }
        if (ok) m.set(pat, true);
      }
    }
    for (const pat of pats) {
      universeRows++;
      for (const f of FLIST) {
        if (!hasF.get(f).get(pat)) {
          deadSets.get(f).add(k + '|' + side + '|' + pat);
          const rk = k + '|' + side;
          perRow.get(f).set(rk, (perRow.get(f).get(rk) || 0) + 1);
        }
      }
    }
  }
}

const out = [];
out.push('# w129 f=70..82 set-level predictions, w127 methodology (k=' + KMIN + '..' + KMAX + ', both sides)');
out.push('# universe rows (k,side,pat): ' + universeRows + ' (w124 published realized-pattern convention)');
out.push('# dead set D_f = { (k,side,pat) : class contains no f-th power }; key = "k|side|pat"');
out.push('');
out.push('# singleton dead counts (diff-level, no witness battery):');
for (const f of FLIST) out.push('#   dead_' + f + ' = ' + deadSets.get(f).size);
out.push('');
for (const pr of PAIRS) {
  const A = deadSets.get(pr.a), B = deadSets.get(pr.b);
  const inter = new Set([...A].filter(x => B.has(x)));
  const onlyA = [...A].filter(x => !B.has(x));
  const onlyB = [...B].filter(x => !A.has(x));
  const rowMismatch = [];
  const rows = new Set([...perRow.get(pr.a).keys(), ...perRow.get(pr.b).keys()]);
  for (const rk of [...rows].sort()) {
    const ca = perRow.get(pr.a).get(rk) || 0, cb = perRow.get(pr.b).get(rk) || 0;
    if (ca !== cb) rowMismatch.push(rk + ':' + ca + 'vs' + cb);
  }
  out.push('== pair f=' + pr.a + ' vs f=' + pr.b + ' [' + pr.kind + '] ' + pr.note);
  out.push('   |D_' + pr.a + '|=' + A.size + '  |D_' + pr.b + '|=' + B.size + '  |D_a∩D_b|=' + inter.size +
    '  only-' + pr.a + '=' + onlyA.length + '  only-' + pr.b + '=' + onlyB.length);
  out.push('   SET-IDENTITY: ' + (onlyA.length === 0 && onlyB.length === 0 ? 'YES (D_' + pr.a + ' = D_' + pr.b + ' as sets)' : 'NO'));
  out.push('   per-k-row count equality: ' + (rowMismatch.length === 0 ? 'ALL ' + rows.size + ' ROWS EQUAL' : 'MISMATCH ' + rowMismatch.join(' ')));
  if (onlyA.length || onlyB.length) {
    const classify = (keys, tag) => {
      const byK = new Map(), byKside = new Map();
      for (const key of keys) {
        const [kk, ss] = key.split('|');
        byK.set(kk, (byK.get(kk) || 0) + 1);
        byKside.set(kk + ' ' + ss, (byKside.get(kk + ' ' + ss) || 0) + 1);
      }
      out.push('   ' + tag + ' by k: ' + [...byK.entries()].sort((x, y) => Number(x[0]) - Number(y[0])).map(([kk, c]) => 'k=' + kk + ':' + c).join(' '));
      out.push('   ' + tag + ' by k,side: ' + [...byKside.entries()].sort((x, y) => Number(x[0].split(' ')[0]) - Number(y[0].split(' ')[0])).map(([kk, c]) => kk + ':' + c).join(' '));
      out.push('   ' + tag + ' sample keys (<=20): ' + keys.slice(0, 20).join(' ; '));
    };
    if (onlyA.length) classify(onlyA, 'only-f' + pr.a);
    if (onlyB.length) classify(onlyB, 'only-f' + pr.b);
  }
  out.push('');
}
process.stdout.write(out.join('\n') + '\n');
