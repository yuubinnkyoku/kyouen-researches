// w133diff.js — k<=89 universe: direct verification of the w131/w129 FUTURE PREDICTIONS.
// (1) (44,88): w131 predicted that at k>=89 the C89 conflict (g=44|44, p=89=2*44+1) fires
//     for f=44 (window rule: first firing at k=p) while 89 stays an inert f+1-BLOCK for
//     f=88 (window k>=88, b89 fires for 88 instead) -> only-44 > 0 for the FIRST time,
//     reversing the k<=61 inclusion D_44 subset D_88 (only-88 = 71).
// (2) (34,82): w129 predicted a DELAYED SPLIT: D_34 = D_82 holds up to k=81, and the
//     b83 window (f=82 f+1-block, fires at k>=82) splits them -> only-82 > 0.
// (3) (42,84) and (30,90): monotone containments D_42 subset D_84 / D_30 subset D_90 —
//     do they persist (or sharpen) in the extended universe?
// Core functions are the w124.js published engine, loaded verbatim (no logic reimplemented).
// usage: node w133diff.js [kmin=4] [kmax=89]

const fs = require('fs');
const path = require('path');
let SRC = fs.readFileSync(path.join(__dirname, 'w124.js'), 'utf8');
const cut = SRC.indexOf('const mode = process.argv[2];');
if (cut >= 0) SRC = SRC.slice(0, cut);
eval(SRC);

const KMIN = Number(process.argv[2] || 4);
const KMAX = Number(process.argv[3] || 57);
const FLIST = [30, 34, 42, 44, 82, 84, 88, 90];
const PAIRS = [
  { a: 44, b: 88, kind: 'future-prediction', note: 'w131: C89 fires for 44 at k=89 (window k=p), 89 is an inert-until-k>=88 block for 88 -> only-44 > 0 expected, reversing D44 subset D88' },
  { a: 34, b: 82, kind: 'delayed-split', note: 'w129: D_34 = D_82 up to k=81; b83 (f=82 f+1-block) fires at k>=82 -> only-82 > 0 expected' },
  { a: 42, b: 84, kind: 'contrast', note: 'w131: monotone containment D_42 subset D_84 (only-84 = 416/460 at k<=57/61) — persistence check in the extended universe' },
  { a: 30, b: 90, kind: 'contrast', note: 'w131: monotone containment D_30 subset D_90 (only-90 = 86/103 at k<=57/61) — persistence check in the extended universe' },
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
out.push('# w133 k<=' + KMAX + ' universe: w131/w129 future-prediction verification (w127/w129/w131 methodology, k=' + KMIN + '..' + KMAX + ', both sides)');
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
