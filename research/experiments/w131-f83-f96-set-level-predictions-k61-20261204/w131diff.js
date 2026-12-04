#!/usr/bin/env node
// w131diff.js — f=83..96 set-level predictions in the k<=57/k<=61 universes (w127/w129 methodology).
// Extends the CFG-independent D_f measurement past the w129 frontier (f=82).
// Structural predictions from the w122-w130 classification rules, tested as set identities:
//   (34,86),(34,94) 2p-family clean (2p+1 = 173 prime with window k>=87 beyond the universe / 189 composite)
//   (65,85),(65,95) 5q-family: conflicts {3,11}, slack {5,q} with q^2-window unrealizable -> set identity
//   (48,96) 2^a*3-family: identical blocks {3,5,7,13,17}, no conflicts, no slack; b97 (f=96) inert
//   (44,88) contrast: p=89 is a CONFLICT for 44 (window k>=45, FIRES) but a BLOCK for 88
//           (window k>=88, inert) -> only-44 expected (first measured block/conflict role asymmetry)
//   (42,84) contrast: {5,13,29} are collisions for 42 but killer-blocks for 84; flag mod 4 vs 8
//   (30,90) contrast: f=90 = f=30 profile + b19 (d=18|90) + C37 (g=18|90)
//   (87,93) contrast: C59 (g=29) fires only for 87
// PF-window primes: dead_83 = dead_89 = 0 (all windows beyond the k<=61 universe; 2f+1=167/179 prime
//   but their conflict windows need k>=84/90). NOTE: this is a WINDOW observation, not the K1619 PF rule.
// Core functions are the w124.js published engine, loaded verbatim (no logic reimplemented).
// usage: node w131diff.js [kmin=4] [kmax=57]   (kmax=61 for the boundary universe)

const fs = require('fs');
const path = require('path');
let SRC = fs.readFileSync(path.join(__dirname, 'w124.js'), 'utf8');
const cut = SRC.indexOf('const mode = process.argv[2];');
if (cut >= 0) SRC = SRC.slice(0, cut);
eval(SRC);

const KMIN = Number(process.argv[2] || 4);
const KMAX = Number(process.argv[3] || 57);
const FLIST = [4, 30, 34, 42, 44, 46, 48, 52, 65, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96];
const PAIRS = [
  { a: 34, b: 86, kind: 'invariant', note: '2p-family clean (w131 NEW: 2p+1=173 prime but the window needs k>=87, beyond the k<=61 universe)' },
  { a: 34, b: 94, kind: 'invariant', note: '2p-family clean (w131 NEW: 2p+1=189 composite, no f+1 block)' },
  { a: 65, b: 85, kind: 'invariant', note: '5q-family (w131 NEW: conflicts {3,11}, slack {5,17} vs {5,13}, both q^2-windows unrealizable)' },
  { a: 65, b: 95, kind: 'invariant', note: '5q-family (w131 NEW: conflicts {3,11}, slack {5,19}, q^2-window unrealizable)' },
  { a: 48, b: 96, kind: 'invariant', note: '2^a*3-family (w131 NEW: identical blocks {3,5,7,13,17}, no conflicts, no slack, b97 inert at k<=61)' },
  { a: 44, b: 88, kind: 'contrast', note: 'block/conflict role asymmetry for p=89 (w131 NEW: C89 fires for 44 at k>=45; b89 inert for 88) -> only-44 expected' },
  { a: 42, b: 84, kind: 'contrast', note: 'killer/collision role swap for 5,13,29 (w131 NEW: f=42 collisions {5,13,29} vs f=84 blocks {3,5,7,13,29,43}; flag mod 4 vs 8)' },
  { a: 30, b: 90, kind: 'contrast', note: 'f=90 = f=30 + b19 (d=18|90) + C37 (g=18|90) (w131 NEW)' },
  { a: 87, b: 93, kind: 'contrast', note: 'C59 fires only for 87 (w131 NEW: g=29|87 gives conflict 59; 93 has conflicts {3,7} only)' },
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
out.push('# w131 f=83..96 set-level predictions, w127/w129 methodology (k=' + KMIN + '..' + KMAX + ', both sides)');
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
