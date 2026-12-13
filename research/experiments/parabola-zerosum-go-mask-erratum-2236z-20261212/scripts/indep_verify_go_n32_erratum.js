// Independent third-system verification for the Go-solver n=32 mask erratum.
// Self-contained: no dependency on any published engine, verifier, or instance file.
//
// Board: parabola points (t, t^2), t in [-n, n]. Kyouen (4 concyclic) <=> sum of t's = 0
// (circle x^2+y^2+Dx+Ey+F=0 restricted to y=x^2 gives a monic quartic with no x^3 term).
// No 4 distinct parabola points are collinear (a line meets a parabola in <= 2 points).
// s(n) = minimum size of a maximal (saturated) zero-sum-free set T:
//   (S)  safety:      no 4-subset of T sums to 0
//   (P)  saturation:  every u in [-n,n] \ T has a triple {a,b,c} in T with a+b+c+u = 0
//
// Checks:
//   [1] W9  = {-20,-10,-7,-4,-3,-1,1,19,32}   (2121z lane, s(32)=9 claim)      -> safe + saturated?
//   [2] W10 = {-27,-12,-8,-7,-6,-4,0,6,30,32} (Go lane minimal32.json, s(32)<=10) -> safe + saturated?
//   [3] geometric cross-predicate (Bareiss 4x4 determinant, exact integer-valued float64):
//       all 4-subsets of each witness non-concyclic; all covering quadruples concyclic.
//   [4] instance completeness: count of zero-sum 4-subsets of [-32,32] == 7116
//       (matches go_search2.json "forbidden": 7116 -> instance generation was sound).
//   [5] Go mask semantics simulation: uint64(1) << uint(p) with p >= 64 gives 0 (Go spec:
//       shifts behave as if shifted n times by 1). W9 contains t=+32 = idx 64, whose bit is
//       always 0. The corrupted mask records only the other 8 points; corrupted saturated()
//       then demands point idx 64 be blocked by a triple of those 8 points (sum -32).
//       Enumerate the distinct triple sums of the 8 recorded points and test -32 membership.
//   [6] pigeonhole: k=8 needs 65-8=57 <= C(8,3)=56, false -> s(32) >= 9.
'use strict';

const n = 32;
const W9 = [-20, -10, -7, -4, -3, -1, 1, 19, 32];
const W10 = [-27, -12, -8, -7, -6, -4, 0, 6, 30, 32];

// ---- exact integer Bareiss determinant (values far below 2^53) ----
function det4(rows) {
  const a = rows.map(r => r.slice());
  let prev = 1, sign = 1;
  for (let k = 0; k < 3; k++) {
    if (a[k][k] === 0) {
      let sw = -1;
      for (let i = k + 1; i < 4; i++) if (a[i][k] !== 0) { sw = i; break; }
      if (sw < 0) return 0;
      [a[k], a[sw]] = [a[sw], a[k]]; sign = -sign;
    }
    for (let i = k + 1; i < 4; i++)
      for (let j = k + 1; j < 4; j++)
        a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) / prev;
    prev = a[k][k];
  }
  return sign * a[3][3];
}
const concyclic = (ts) => det4(ts.map(t => [t * t + t ** 4, t, t * t, 1])) === 0;

// ---- safety + saturation, zero-sum predicate with geometric cross-check ----
function verify(name, T) {
  const S = new Set(T);
  let zeroSumQuads = 0, concyclicQuads = 0;
  const m = T.length;
  for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++)
    for (let k = j + 1; k < m; k++) for (let l = k + 1; l < m; l++) {
      if (T[i] + T[j] + T[k] + T[l] === 0) zeroSumQuads++;
      if (concyclic([T[i], T[j], T[k], T[l]])) concyclicQuads++;
    }
  const triples = [];
  for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) for (let k = j + 1; k < m; k++)
    triples.push([T[i], T[j], T[k]]);
  const sumMap = new Map();
  for (const tr of triples) {
    const s = tr[0] + tr[1] + tr[2];
    if (!sumMap.has(s)) sumMap.set(s, tr);
  }
  const uncovered = [], geoBad = [];
  for (let u = -n; u <= n; u++) {
    if (S.has(u)) continue;
    const tr = sumMap.get(-u);
    if (!tr) { uncovered.push(u); continue; }
    if (!concyclic([...tr, u])) geoBad.push(u);
  }
  const safe = zeroSumQuads === 0 && concyclicQuads === 0;
  const saturated = uncovered.length === 0;
  console.log(`[${name}] size=${m} zeroSumQuads=${zeroSumQuads} concyclicQuads=${concyclicQuads} ` +
    `outsidePoints=${2 * n + 1 - m} uncovered=${uncovered.length} geoCoverMismatch=${geoBad.length}`);
  console.log(`[${name}] SAFE=${safe} SATURATED=${saturated} -> ` +
    (safe && saturated ? `valid maximal zero-sum-free set, s(${n}) <= ${m}` : 'INVALID'));
  return safe && saturated;
}

// ---- [4] instance completeness ----
function countZeroSumQuads(n) {
  let c = 0;
  for (let a = -n; a <= n; a++) for (let b = a + 1; b <= n; b++)
    for (let d = b + 1; d <= n; d++) {
      const e = -(a + b + d);
      if (e > d && e <= n) c++;
    }
  return c;
}

// ---- [5] Go mask semantics simulation on W9 ----
function goMaskSimulation() {
  // Go: uint64(1) << uint(p) == 0 for p >= 64 (shift n times by 1).
  const idx = (t) => t + n; // 0..64
  const recorded = W9.filter(t => idx(t) < 64); // what the corrupted mask can hold
  const sums = new Set();
  for (let i = 0; i < recorded.length; i++)
    for (let j = i + 1; j < recorded.length; j++)
      for (let k = j + 1; k < recorded.length; k++)
        sums.add(recorded[i] + recorded[j] + recorded[k]);
  // corrupted saturated(): point idx 64 (t=+32) is never seen as selected (bit always 0),
  // so it is treated as an outside point and must be blocked by a triple of the mask.
  const blocked32 = sums.has(-32);
  console.log(`[go-mask-sim] W9 idx set = [${W9.map(idx).join(',')}] (m=65, needs bits 0..64)`);
  console.log(`[go-mask-sim] uint64(1)<<64 == 0 -> recorded points = ${recorded.length} ` +
    `(t=+32 lost), distinct triple sums = ${sums.size}, contains -32? ${blocked32}`);
  console.log(`[go-mask-sim] corrupted saturated(W9) = ${blocked32 ? 'true' : 'FALSE'} ` +
    `-> the genuine 9-point witness is REJECTED by the corrupted board`);
  // also: quads containing idx 64 collapse to 2-bit triple masks (over-strict canAdd)
  let collapsed = 0;
  for (let a = -n; a <= n; a++) for (let b = a + 1; b <= n; b++)
    for (let d = b + 1; d <= n; d++) {
      const e = -(a + b + d);
      if (e > d && e <= n && (idx(a) === 64 || idx(b) === 64 || idx(d) === 64 || idx(e) === 64)) collapsed++;
    }
  console.log(`[go-mask-sim] zero-sum quads touching idx 64 (t=+32): ${collapsed} ` +
    `(their triple masks lose the idx-64 bit -> over-strict canAdd pruning)`);
}

console.log('=== [1][2][3] witness verification (independent predicates) ===');
const ok9 = verify('W9 2121z', W9);
const ok10 = verify('W10 Go-lane', W10);
console.log('');
console.log('=== [4] instance completeness ===');
const q = countZeroSumQuads(n);
console.log(`zero-sum 4-subsets of [-${n},${n}]: ${q} (go_search2.json n32 "forbidden": 7116, match=${q === 7116})`);
console.log('');
console.log('=== [5] Go uint64 mask semantics ===');
goMaskSimulation();
console.log('');
console.log('=== [6] pigeonhole lower bound ===');
const need = 2 * n + 1 - 8, avail = 56;
console.log(`k=8: outside points ${2 * n + 1}-8 = ${need} > C(8,3) = ${avail} -> impossible -> s(32) >= 9`);
console.log('');
const verdict = ok9 && q === 7116;
console.log(`VERDICT: ${verdict ? 's(32) = 9 CONFIRMED by third independent system; Go n=32 k=9 UNSAT claim is refuted (mask-width bug)' : 'CHECK FAILED'}`);
