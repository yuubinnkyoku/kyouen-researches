// count_full_4xm.js — three exact counting systems for full-row (capacity, 28-stone)
// maximal safe configurations on the 4 x m board, q=8.
//
// Fact base (proved elsewhere + independently re-derived from scratch in catalog_exact.py):
//  - Lines with >= 8 points are horizontal rows only (non-horizontal meet 4 rows in <= 4 pts).
//  - The only circles through >= 8 grid points of 4 x m (m <= 24 verified from scratch here;
//    proved for m <= 72 by K0317's complete chord census) are the local family
//    C_s = {(s+1,0),(s+2,0),(s,1),(s+3,1),(s,2),(s+3,2),(s+1,3),(s+2,3)},  s = 0..m-4.
//    Each has exactly 8 points, so safety needs >= 1 empty per circle (t = n-q+1 = 1).
//  - A safe config has <= 7 stones per row; a 28-stone safe config has exactly 7 stones
//    per row, i.e. E_r = row-r empties with |E_r| = m-7, and it is automatically maximal
//    (adding any stone gives 8 stones in a row).
//  - Safe <=> every catalog circle contains at least one empty cell.
//
// System 1 (exact, all m): inclusion-exclusion over circle subsets.
//   F(m) = sum_{T subset of circles} (-1)^{|T|} prod_r C(m - |U_r(T)|, m-7)
//   U_0(T) = {s+1,s+2 : s in T} (rows 0,3), U_1(T) = {s,s+3 : s in T} (rows 1,2).
//   |U_0(T)| = |T v (T+1)|, |U_1(T)| = |T v (T+3)| (integer-set dilations).
//   G-DP over positions p=0..L-1 (L=m-3) with state (bits=(t_p,t_{p-1},t_{p-2}), b, c),
//   sign (-1)^{|T|} folded into DP values.
//   F(m) = sum over final states of value * C(m-b',m-7)^2 * C(m-c',m-7)^2
//   with b' = b + t_{L-1}, c' = c + t_{L-1}+t_{L-2}+t_{L-3}.
//
// System 2 (exact, m <= 16): mask-pair counting over per-row hit masks (2^(m-3) space)
//   with superset-sum (SOS) convolution.
// System 3 (exact, m <= 10): direct quadruple enumeration with per-circle checks.
//
// All arithmetic in BigInt.  Usage: node count_full_4xm.js <mode> <m1,m2,...>
//   mode in {ie, mask, brute, all}
'use strict';

function binom(n, k) {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0n; i < k; i++) r = (r * BigInt(n - Number(i))) / (i + 1n);
  return r;
}

// ---------- System 1 ----------
function F_ie(m) {
  if (m < 8) return 0n;
  const L = m - 3, k = m - 7;
  const BMAX = L + 1, CMAX = L + 3;
  const strideB = CMAX + 1, strideBits = (BMAX + 1) * strideB;
  let dp = new Map();
  dp.set(0, 1n);
  for (let p = 0; p < L; p++) {
    const ndp = new Map();
    for (const [key, val] of dp) {
      const bits = Math.floor(key / strideBits);
      let rest = key - bits * strideBits;
      const b = Math.floor(rest / strideB), c = rest - b * strideB;
      const t1 = bits & 1, t3 = (bits >> 2) & 1;
      { // t = 0
        const nb = ((bits << 1) & 7);
        const nbb = b + (t1 ? 1 : 0), ncc = c + (t3 ? 1 : 0);
        const nk = nb * strideBits + nbb * strideB + ncc;
        ndp.set(nk, (ndp.get(nk) || 0n) + val);
      }
      { // t = 1 (sign flip)
        const nb = ((bits << 1) | 1) & 7;
        const nbb = b + 1, ncc = c + 1;
        const nk = nb * strideBits + nbb * strideB + ncc;
        ndp.set(nk, (ndp.get(nk) || 0n) - val);
      }
    }
    dp = ndp;
  }
  let F = 0n;
  for (const [key, val] of dp) {
    if (val === 0n) continue;
    const bits = Math.floor(key / strideBits);
    let rest = key - bits * strideBits;
    const b = Math.floor(rest / strideB), c = rest - b * strideB;
    const t1 = bits & 1, t2 = (bits >> 1) & 1, t3 = (bits >> 2) & 1;
    const bb = b + t1, cc = c + t1 + t2 + t3;
    F += val * binom(m - bb, k) * binom(m - bb, k) * binom(m - cc, k) * binom(m - cc, k);
  }
  return F;
}

// ---------- System 2 ----------
function popcount(x) { let n = 0; while (x) { n += x & 1; x >>= 1; } return n; }

function F_mask(m) {
  if (m < 8) return 0n;
  const L = m - 3;
  const full = (1 << L) - 1;
  const k = m - 7;
  const subsets = [];
  for (let mask = 0; mask < (1 << m); mask++) if (popcount(mask) === k) subsets.push(mask);
  const hitX = new Map(), hitY = new Map();
  for (const A of subsets) {
    let hm = 0;
    for (let s = 0; s < L; s++) if (((A >> (s + 1)) & 1) || ((A >> (s + 2)) & 1)) hm |= (1 << s);
    hitX.set(hm, (hitX.get(hm) || 0n) + 1n);
    let hm2 = 0;
    for (let s = 0; s < L; s++) if (((A >> s) & 1) || ((A >> (s + 3)) & 1)) hm2 |= (1 << s);
    hitY.set(hm2, (hitY.get(hm2) || 0n) + 1n);
  }
  const size = 1 << L;
  const cntXX = new Array(size).fill(0n), cntYY = new Array(size).fill(0n);
  const xE = [...hitX.entries()], yE = [...hitY.entries()];
  for (const [a, ca] of xE) for (const [b, cb] of xE) cntXX[a | b] += ca * cb;
  for (const [a, ca] of yE) for (const [b, cb] of yE) cntYY[a | b] += ca * cb;
  const YYsup = cntYY.slice();
  for (let i = 0; i < L; i++)
    for (let V = 0; V < size; V++)
      if (((V >> i) & 1) === 0) YYsup[V] += YYsup[V | (1 << i)];
  let F = 0n;
  for (let U = 0; U < size; U++) {
    if (cntXX[U] === 0n) continue;
    F += cntXX[U] * YYsup[full & ~U];
  }
  return F;
}

// ---------- System 3 ----------
function F_brute(m) {
  if (m < 8) return 0n;
  const L = m - 3, k = m - 7;
  const subsets = [];
  for (let mask = 0; mask < (1 << m); mask++) if (popcount(mask) === k) subsets.push(mask);
  const hitX = subsets.map(A => {
    let hm = 0;
    for (let s = 0; s < L; s++) if (((A >> (s + 1)) & 1) || ((A >> (s + 2)) & 1)) hm |= (1 << s);
    return hm;
  });
  const hitY = subsets.map(B => {
    let hm = 0;
    for (let s = 0; s < L; s++) if (((B >> s) & 1) || ((B >> (s + 3)) & 1)) hm |= (1 << s);
    return hm;
  });
  const full = (1 << L) - 1;
  let count = 0n;
  for (let i = 0; i < subsets.length; i++) {
    const h0 = hitX[i];
    for (let j = 0; j < subsets.length; j++) {
      const h01 = h0 | hitY[j];
      for (let jj = 0; jj < subsets.length; jj++) {
        const h012 = h01 | hitY[jj];
        if (h012 === full) { count += BigInt(subsets.length); continue; }
        const need = full & ~h012;
        for (let kk = 0; kk < subsets.length; kk++) if ((hitX[kk] & need) === need) count++;
      }
    }
  }
  return count;
}

const mode = process.argv[2] || 'ie';
const ms = process.argv[3] ? process.argv[3].split(',').map(Number) : [];
const out = {};
for (const m of ms) {
  if (mode === 'ie') out[m] = F_ie(m).toString();
  else if (mode === 'mask') out[m] = F_mask(m).toString();
  else if (mode === 'brute') out[m] = F_brute(m).toString();
  else if (mode === 'all') {
    const ie = F_ie(m).toString();
    const r = { ie };
    if (m <= 16) { const mk = F_mask(m).toString(); r.mask = mk; r.match_mask = mk === ie; }
    if (m <= 10) { const br = F_brute(m).toString(); r.brute = br; r.match_brute = br === ie; }
    out[m] = r;
  }
}
console.log(JSON.stringify(out));
