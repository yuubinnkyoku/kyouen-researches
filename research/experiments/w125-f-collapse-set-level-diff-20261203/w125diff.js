#!/usr/bin/env node
// w125diff.js — pattern-set-level direct diff for f-collapse pairs (k=4..57, both sides).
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
// usage: node w125diff.js [kmin=4] [kmax=57]   (kmax=61 for the w126 boundary universe)

const fs = require('fs');
const path = require('path');
let SRC = fs.readFileSync(path.join(__dirname, 'w124.js'), 'utf8');
SRC = SRC.replace(/const mode = process\.argv\[2\];[\s\S]*$/, '');
eval(SRC);

const KMIN = Number(process.argv[2] || 4);
const KMAX = Number(process.argv[3] || 57);
const FLIST = [5, 9, 10, 15, 16, 18, 22, 24, 25, 27, 32, 34, 38, 44, 45, 48, 50, 54, 58];
const PAIRS = [
  { a: 5, b: 25, kind: 'invariant', note: 'product 5->25 (w119/K1617)' },
  { a: 9, b: 27, kind: 'invariant', note: 'product 9->27 (w119/K1617)' },
  { a: 16, b: 32, kind: 'invariant', note: 'product 16->32 (w120/K1618 MW)' },
  { a: 10, b: 50, kind: 'invariant', note: 'product 10->50 (w124/K1623 NEW)' },
  { a: 18, b: 54, kind: 'invariant', note: 'product 18->54 (w124/K1623 NEW)' },
  { a: 34, b: 38, kind: 'invariant', note: '2p-family 2·17 vs 2·19 (w120/K1620)' },
  { a: 34, b: 58, kind: 'invariant', note: '2p-family 2·17 vs 2·29 (w126 NEW: b59 window empty at k<=57, fires at k=59..61)' },
  { a: 15, b: 45, kind: 'contrast', note: '15->45 non-invariant (27-cyl window k=27..29,54..56)' },
  { a: 22, b: 44, kind: 'contrast', note: '22->44 non-invariant (16-cyl window + flag v2 1->2)' },
  { a: 24, b: 48, kind: 'contrast', note: '24->48 non-invariant (64-cyl window k=32..34)' },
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
out.push('# w125 pattern-set-level f-collapse direct diff (k=' + KMIN + '..' + KMAX + ', both sides)');
out.push('# universe rows (k,side,pat): ' + universeRows + ' (w124 published realized-pattern convention)');
out.push('# dead set D_f = { (k,side,pat) : class contains no f-th power }; key = "k|side|pat"');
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
