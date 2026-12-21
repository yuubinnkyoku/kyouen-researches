#!/usr/bin/env node
// w127diff.js — f=62..69 set-level predictions in the k<=61 universe (w125 methodology).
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
const FLIST = [5, 25, 32, 34, 38, 39, 57, 58, 62, 63, 64, 65, 66, 67, 68, 69];
const PAIRS = [
  { a: 34, b: 62, kind: 'invariant', note: '2p-family 2·17 vs 2·31 (w127 NEW: 2p+1=63 composite, no f+1-block, no split predicted at any k<=61)' },
  { a: 32, b: 64, kind: 'invariant', note: '2-power family (w127 NEW: 128/256-cyl windows empty at k<=61)' },
  { a: 39, b: 57, kind: 'invariant', note: '3p-family 3·13 vs 3·19 (w124 count-level 1267, set-level check NEW)' },
  { a: 39, b: 69, kind: 'contrast', note: '3p-family break at p=23 (w124 README prediction: C(47) fires, 2p+1=47 prime)' },
  { a: 5, b: 65, kind: 'invariant', note: 'product 5->65=5·13 (w127 NEW: 13-slack 169-cyl empty, C(131) window empty)' },
  { a: 25, b: 65, kind: 'invariant', note: 'product 25->65 (w127 NEW: same MW conditions)' },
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
out.push('# w127 f=62..69 set-level predictions, w125 methodology (k=' + KMIN + '..' + KMAX + ', both sides)');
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
