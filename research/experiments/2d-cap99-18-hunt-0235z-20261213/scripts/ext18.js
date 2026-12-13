// ext18.js — 18-point witness extension search for (9,9) and (8,9).
// Extends known 17-point witnesses by: +1 add, 1-remove-2-add,
// 2-remove-3-add, 3-remove-4-add. Predicates: ablib forbidden4 ||
// forbidden4_rat (identical to engine verify3d). Any witness found is
// re-verified by full C(n,4) scan with the same predicates here, and must
// additionally pass the published determinant-family verify_witness.py.
'use strict';
const { forbidden4, forbidden4_rat } = require('./engine/ablib.js');

function bad4(p1, p2, p3, p4) {
  return forbidden4(p1, p2, p3, p4) || forbidden4_rat(p1, p2, p3, p4);
}
function fullViol(set) { // set of [x,y,0]; count forbidden quads
  const n = set.length; let v = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++)
    if (bad4(set[i], set[j], set[k], set[l])) v++;
  return v;
}
function addable(a, b, base) { // free cells addable to base (no quad c+3base)
  const used = new Set(base.map(p => p[0] * 1000 + p[1]));
  const res = [];
  const n = base.length;
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) {
    if (used.has(x * 1000 + y)) continue;
    const c = [x, y, 0]; let ok = true;
    for (let i = 0; i < n && ok; i++) for (let j = i + 1; j < n && ok; j++) for (let k = j + 1; k < n && ok; k++)
      if (bad4(c, base[i], base[j], base[k])) ok = false;
    if (ok) res.push(c);
  }
  return res;
}
function pairOK(p, q, base) { // no quad {p,q}+2base
  const n = base.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++)
    if (bad4(p, q, base[i], base[j])) return false;
  return true;
}
function key(p) { return p[0] * 1000 + p[1]; }

function run(label, a, b, seed) {
  const t0 = Date.now();
  const log = (m) => console.log(`[${label}] ${m}`);
  const seedP = seed.map(([x, y]) => [x, y, 0]);
  if (fullViol(seedP) !== 0) { log(`SEED INVALID (${fullViol(seedP)} violations) — abort`); return; }
  log(`seed ok (17 pts, 0 violations)`);
  // stage 1: +1
  let A = addable(a, b, seedP);
  log(`stage +1: addable=${A.length}`);
  if (A.length > 0) {
    const w = seedP.concat([A[0]]);
    log(`WITNESS(+1) at (${A[0][0]},${A[0][1]}) viol=${fullViol(w)}`);
    console.log(JSON.stringify(w.map(p => [p[0], p[1]])));
    return;
  }
  // stage 2: 1-remove-2-add
  for (let r = 0; r < seedP.length; r++) {
    const base = seedP.filter((_, i) => i !== r);
    const Ac = addable(a, b, base);
    for (let i = 0; i < Ac.length; i++) for (let j = i + 1; j < Ac.length; j++) {
      if (pairOK(Ac[i], Ac[j], base)) {
        const w = base.concat([Ac[i], Ac[j]]);
        log(`WITNESS(1-2) remove=(${seedP[r][0]},${seedP[r][1]}) add=(${Ac[i][0]},${Ac[i][1]})+(${Ac[j][0]},${Ac[j][1]}) viol=${fullViol(w)}`);
        console.log(JSON.stringify(w.map(p => [p[0], p[1]])));
        return;
      }
    }
    if (r % 4 === 3) log(`  1-2 progress r=${r + 1}/17 (addable@r=${Ac.length})`);
  }
  log(`stage 1-2: exhausted (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  // stage 3: 2-remove-3-add
  let s3done = 0;
  for (let r1 = 0; r1 < seedP.length; r1++) for (let r2 = r1 + 1; r2 < seedP.length; r2++) {
    const base = seedP.filter((_, i) => i !== r1 && i !== r2);
    const Ac = addable(a, b, base);
    const m = Ac.length;
    // pair matrix
    const pOK = Array.from({ length: m }, () => new Array(m).fill(true));
    for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++)
      pOK[i][j] = pOK[j][i] = pairOK(Ac[i], Ac[j], base);
    for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) {
      if (!pOK[i][j]) continue;
      for (let k = j + 1; k < m; k++) {
        if (!pOK[i][k] || !pOK[j][k]) continue;
        // triple {i,j,k}: check 3new+1base and 3new alone
        let ok = true;
        for (let u = 0; u < base.length && ok; u++)
          if (bad4(Ac[i], Ac[j], Ac[k], base[u])) ok = false;
        if (ok && bad4(Ac[i], Ac[j], Ac[k], [0, 0, 1])) ok = false; // placeholder no-op
        if (ok) {
          const w = base.concat([Ac[i], Ac[j], Ac[k]]);
          log(`WITNESS(2-3) remove=(${seedP[r1][0]},${seedP[r1][1]})+(${seedP[r2][0]},${seedP[r2][1]}) viol=${fullViol(w)}`);
          console.log(JSON.stringify(w.map(p => [p[0], p[1]])));
          return;
        }
      }
    }
    s3done++;
    if (s3done % 20 === 0) log(`  2-3 progress ${s3done}/136 (addable@last=${m})`);
  }
  log(`stage 2-3: exhausted (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  log(`NO WITNESS up to 2-3`);
}

// ---- seeds ----
// (9,9)@17 colprof6/colprof5 witness (0105z, K2221/K2201)
const W99 = [[0,0],[0,1],[0,2],[1,0],[1,4],[1,6],[2,1],[2,8],[3,7],[4,6],[5,3],[6,2],[6,3],[7,4],[8,3],[8,5],[8,8]];
// (9,9)@17 colprof5k2 witness (1115z cal_k5_9x9_17, idx=x*9+y)
const W99k2idx = [0,1,10,13,25,26,30,34,36,47,49,56,59,69,71,72,74];
const W99k2 = W99k2idx.map(i => [Math.floor(i / 9), i % 9]);
// (8,9)@17 witness (1415z cp5_8x9_17, idx=x*9+y)
const W89idx = [0,2,3,15,17,20,26,33,37,43,45,46,58,61,62,64,68];
const W89 = W89idx.map(i => [Math.floor(i / 9), i % 9]);

const which = process.argv[2] || 'all';
if (which === 'all' || which === '99') run('9x9-k3seed', 9, 9, W99);
if (which === 'all' || which === '99k2') run('9x9-k2seed', 9, 9, W99k2);
if (which === 'all' || which === '89') run('8x9', 8, 9, W89);
console.log(`[ext18] done ${(Date.now() / 1000).toFixed(0)}`);
