// kc2_rho_invariance.js — rho-mirror piece invariance theorem (claim 42, amend 60).
//
// rho: x -> s-x is an involution of the board [0,s]. It maps the counted
// configuration (rows A, B and the third-row structure weighted by cnt2)
// bijectively to another one, transforming piece labels as:
//   group/sub-pattern positions: 12 <-> 23, 13 -> 13  (pair sums u -> 2s-u)
//   (Zc, Sc) -> (rhoSZ(Sc), rhoZS(Zc)) with Z1<->S1, Z2<->S2, nZ<->nS
// The per-pair weight is preserved by the mirror identity W(2s-u) = W(u)
// for u in [1, 2s-1] (both sides equal ceil(u/2) on the respective domains),
// and the indicator cases map onto each other:
//   (Z & !S): [s<=sum<=2s-1]  <->  (!Z' & S'): [sum'<=s]   via sum' = 2s-sum
//   (!Z & S): [sum<=s]        <->  (Z' & !S'): [s<=sum'<=2s-1]
//   (!Z & !S): [sum=s]        <->  [sum'=s]
// Hence piece(g;j,Zc,Sc) = piece(rho g; rho j, rhoSZ(Sc), rhoZS(Zc)) for both
// v102 and v112: the 61 non-empty labels collapse to 31 rho-orbits
// (30 pairs + the fixed point 13;13,nZ,nS).
// sigma (A<->B) does NOT preserve pieces: it maps N(1,0,2)-type configs to
// N(0,1,2)-type (profile asymmetry) — only the unweighted pair counts of
// claim 40's 4-class collapse are sigma-invariant.
//
// This script verifies: (1) W mirror identity, (2) indicator case mapping,
// (3) piece equality under rho for all 61 labels x all s=2..SMAX (both
// v102, v112), (4) prints the 31 orbits, (5) a sigma counterexample.
'use strict';
const fl = Math.floor;
const SMAX = Number(process.env.SMAX || 150);

// ---- enumeration (same fast engine as kc2_period12_derive.js) ----
function enumFast(s, wantPieces) {
  const W = (sum) => fl((sum - 1) / 2) - Math.max(0, sum - s) + 1;
  const c102 = (sum, Z, S) => (Z && S) ? W(sum) : ((Z && !S) ? ((sum >= s && sum <= 2*s-1) ? 1 : 0) : ((!Z && S) ? ((sum <= s) ? 1 : 0) : ((sum === s) ? 1 : 0)));
  const c112 = (C1, C2, Z, S) => c102(C1, Z, S) + c102(C2, Z, S);
  let n102 = 0, n112 = 0;
  const pieces = wantPieces ? {} : null;
  const addPiece = (k, v102, v112) => { const e = pieces[k] || (pieces[k] = { v102: 0, v112: 0 }); e.v102 += v102; e.v112 += v112; };
  const SUBS = {
    '12': { lo: (X, Y) => Math.max(0, Y - s), hi: (X, Y) => fl((X - 1) / 2), bp: (X, Y) => [0, Y - s] },
    '13': { lo: (X, Y) => Math.max(fl(X / 2) + 1, Y - s), hi: (X, Y) => Math.min(fl((Y - 1) / 2), X), bp: (X, Y) => [X, Y - s] },
    '23': { lo: (X, Y) => Math.max(fl(Y / 2) + 1, Y - s), hi: (X, Y) => Math.min(s, X), bp: (X, Y) => [X, s] },
  };
  const EX = { '12': { '12': 0, '13': -1, '23': 0 }, '13': { '12': -1, '13': 1, '23': 1 }, '23': { '12': -1, '13': -1, '23': 2 } };
  const GROUPS = { '12': a => [a[1] + a[2], [a[0] + a[1], a[0] + a[2]]], '13': a => [a[0] + a[2], [a[0] + a[1], a[1] + a[2]]], '23': a => [a[0] + a[1], [a[0] + a[2], a[1] + a[2]]] };
  for (let a1 = 0; a1 <= s; a1++) for (let a2 = a1 + 1; a2 <= s; a2++) for (let a3 = a2 + 1; a3 <= s; a3++) {
    const a = [a1, a2, a3];
    for (const g in GROUPS) {
      const [tA, [C1, C2]] = GROUPS[g](a);
      for (const j in SUBS) {
        const sub = SUBS[j];
        const lo = sub.lo(C1, C2), hi = sub.hi(C1, C2);
        if (hi < lo) continue;
        let [bp1, bp3] = sub.bp(C1, C2);
        const cuts = [lo - 1];
        for (const bp of [bp1, bp3]) if (bp >= lo && bp <= hi) { cuts.push(bp - 1, bp); }
        cuts.sort((x, y) => x - y);
        cuts.push(hi);
        const exI = EX[g][j];
        const exVal = exI >= 0 ? a[exI] : -1;
        for (let ci = 0; ci + 1 < cuts.length; ci++) {
          const L = cuts[ci] + 1, R = cuts[ci + 1];
          if (R < L) continue;
          const t0 = L;
          const b1 = (j === '12') ? t0 : C1 - t0;
          const b3 = (j === '12' || j === '13') ? C2 - t0 : t0;
          const Z = (a1 === 0 || b1 === 0), S = (a3 === s || b3 === s);
          let len = R - L + 1;
          if (exVal >= L && exVal <= R) len--;
          if (len <= 0) continue;
          const v102 = len * c102(tA, Z, S);
          const v112 = len * c112(C1, C2, Z, S);
          n102 += v102; n112 += v112;
          if (wantPieces) {
            const Zc = a1 === 0 ? 'Z1' : (b1 === 0 ? 'Z2' : 'nZ');
            const Sc = a3 === s ? 'S1' : (b3 === s ? 'S2' : 'nS');
            addPiece(g + ';' + j + ',' + Zc + ',' + Sc, v102, v112);
          }
        }
      }
    }
  }
  return { n102, n112, pieces };
}

// ---- rho / sigma label actions ----
const rhoG = { '12': '23', '13': '13', '23': '12' };
const rhoZS = { 'Z1': 'S1', 'Z2': 'S2', 'nZ': 'nS' }; // Z-coordinate -> S-coordinate
const rhoSZ = { 'S1': 'Z1', 'S2': 'Z2', 'nS': 'nZ' }; // S-coordinate -> Z-coordinate
function rho(lab) { const [gj, Zc, Sc] = lab.split(','); const [g, j] = gj.split(';'); return rhoG[g] + ';' + rhoG[j] + ',' + rhoSZ[Sc] + ',' + rhoZS[Zc]; }
function sigma(lab) { const [gj, Zc, Sc] = lab.split(','); const [g, j] = gj.split(';'); return j + ';' + g + ',' + ({ 'Z1': 'Z2', 'Z2': 'Z1', 'nZ': 'nZ' })[Zc] + ',' + ({ 'S1': 'S2', 'S2': 'S1', 'nS': 'nS' })[Sc]; }

console.log('# kc2_rho_invariance — SMAX=' + SMAX + ' — ' + new Date().toISOString());
console.log('# claim 42 (amend 60): rho-mirror piece invariance — 61 labels -> 31 orbits');

// [1] W mirror identity: W(2s-u) = W(u) for u in [1, 2s-1]
let ok = true;
for (let s = 1; s <= 200; s++) {
  const W = (u) => fl((u - 1) / 2) - Math.max(0, u - s) + 1;
  for (let u = 1; u <= 2 * s - 1; u++) if (W(u) !== W(2 * s - u)) { ok = false; console.log('W MIRROR FAIL s=' + s + ' u=' + u); }
}
console.log('[1] W(2s-u) = W(u) for all s<=200, u in [1,2s-1]: ' + (ok ? 'ALL MATCH' : 'FAIL'));

// [2] indicator case mapping under sum' = 2s-sum (sum in [1, 2s-1])
ok = true;
for (let s = 1; s <= 200; s++) for (let sum = 1; sum <= 2 * s - 1; sum++) {
  const sum2 = 2 * s - sum;
  const a = (sum >= s && sum <= 2 * s - 1) ? 1 : 0;   // (Z & !S) indicator on old sums
  const b = (sum2 <= s) ? 1 : 0;                        // (!Z' & S') indicator on new sums
  if (a !== b) { ok = false; }
  const c = (sum <= s) ? 1 : 0;                         // (!Z & S)
  const d = (sum2 >= s && sum2 <= 2 * s - 1) ? 1 : 0;   // (Z' & !S')
  if (c !== d) { ok = false; }
  const e = (sum === s) ? 1 : 0, f = (sum2 === s) ? 1 : 0;
  if (e !== f) { ok = false; }
}
console.log('[2] indicator case mapping (sum -> 2s-sum): ' + (ok ? 'ALL MATCH' : 'FAIL'));

// [3] piece-level rho equality, all labels, all s
console.log('[3] exact enumeration s=2..' + SMAX + ' (piece-level)');
const data = [];
const t0 = Date.now();
for (let s = 2; s <= SMAX; s++) { data.push(enumFast(s, true)); if (s % 50 === 0) console.log('    s=' + s + ' (' + (Date.now() - t0) + 'ms)'); }
const all = new Set();
for (const d of data) for (const k in d.pieces) all.add(k);
const labels = [...all].sort();
console.log('    labels: ' + labels.length + ' (of 81 a-priori)');
const get = (s, k, f) => { const p = data[s - 2].pieces[k]; return p ? p[f] : 0; };
let rhoOK = true, tested = 0;
for (const l of labels) {
  const lr = rho(l);
  for (let s = 2; s <= SMAX; s++) {
    tested++;
    if (get(s, l, 'v102') !== get(s, lr, 'v102') || get(s, l, 'v112') !== get(s, lr, 'v112')) {
      rhoOK = false; console.log('RHO MISMATCH ' + l + ' vs ' + lr + ' s=' + s); break;
    }
  }
}
console.log('[3] piece rho-equality, 61 labels x s=2..' + SMAX + ' (v102+v112, ' + tested + ' pair-tests): ' + (rhoOK ? 'ALL MATCH' : 'FAIL'));

// [4] orbits
const seen = new Set(); const orbits = [];
for (const l of labels) { if (seen.has(l)) continue; const lr = rho(l); orbits.push(lr === l ? [l] : [l, lr].sort()); seen.add(l); seen.add(lr); }
console.log('[4] rho-orbits: ' + orbits.length + ' (' + orbits.filter(o => o.length === 1).length + ' fixed + ' + orbits.filter(o => o.length === 2).length + ' pairs)');
for (const o of orbits) console.log('    ' + o.join('  ==  '));

// [5] sigma counterexample (non-invariance, expected)
let sigFail = 0, sigTot = 0;
for (const l of labels) {
  const ls = sigma(l);
  for (let s = 2; s <= SMAX; s++) {
    sigTot++;
    if (get(s, l, 'v102') !== get(s, ls, 'v102')) sigFail++;
  }
}
console.log('[5] sigma pair-tests: ' + sigTot + ', mismatches: ' + sigFail + ' (sigma NOT piece-invariant: profile (1,0,2) asymmetry; only unweighted pair counts of the 4-class collapse are sigma-invariant)');
console.log('# done');
