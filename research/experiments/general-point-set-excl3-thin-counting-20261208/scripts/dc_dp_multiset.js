#!/usr/bin/env node
'use strict';
//
// dc_dp_multiset.js --- JS (BigInt) implementation of the multiset-canonical
// column-state DP for counting DC blocks. Language cross-check against
// dc_dp_multiset.py (Python native ints). Counts are BigInt => EXACT for
// all T (no float64 2^53 barrier).
//
// State: (c0, cL, n0, n1, n2, n3): edge column counts c0/cL (0..3) and
// n_j = number of interior columns currently at count j (cap 3).
// Interior columns are exchangeable; a row transition chooses delta0/deltaL
// for the edge columns and k_j interior columns at level j to increment,
// with multiplicity C(n0,k0)*C(n1,k1)*C(n2,k2) (k3 = 0: cap).
// Edge rows (i=0, R-1) popcount exactly 3; interior rows popcount 1..3.
// Final: c0==3, cL==3, n0==0 (all interior cols >= 1), tot==T.
//
// Usage: node dc_dp_multiset.js Tmin Tmax
// Calibration: T=8:9, ..., T=15:164027347192 (matches published + packed DP).

const T1 = parseInt(process.argv[2], 10);
const T2 = parseInt(process.argv[3], 10);

function masksOf(S, k) {
  const out = [];
  const rec = (start, left, cur) => {
    if (left === 0) { out.push(cur); return; }
    for (let j = start; j <= S - left; j++) rec(j + 1, left - 1, cur | (1 << j));
  };
  rec(0, k, 0);
  return out;
}
// We don't need masks; combinatorial multiplicities only.
function comb(n, k) {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0; i < k; i++) r = r * BigInt(n - i) / BigInt(i + 1);
  return r;
}
const combCache = new Map();
function Cb(n, k) {
  const key = n * 8 + k;
  let v = combCache.get(key);
  if (v === undefined) { v = comb(n, k); combCache.set(key, v); }
  return v;
}

function countBlocksMultiset(T) {
  const lo = Math.max(3, 2 + Math.max(1, Math.ceil((T - 6) / 3)));
  const hi = T - 4;
  const byRS = {};
  let total = 0n;
  for (let R = lo; R <= hi; R++) {
    for (let S = lo; S <= hi; S++) {
      // pack state into int: c0(2b) cL(2b) n0(5b) n1(5b) n2(5b) n3(5b)
      const NS = S + 1; // n values <= S-2 < 32
      const pack = (c0, cL, n0, n1, n2, n3) =>
        c0 | (cL << 2) | (n0 << 4) | (n1 << 9) | (n2 << 14) | (n3 << 19);
      let cur = new Map();
      cur.set(pack(0, 0, S - 2, 0, 0, 0), 1n);
      for (let i = 0; i < R; i++) {
        const edge = (i === 0 || i === R - 1);
        const nxt = new Map();
        for (const [s, c] of cur) {
          const c0 = s & 3, cL = (s >>> 2) & 3;
          const n0 = (s >>> 4) & 31, n1 = (s >>> 9) & 31, n2 = (s >>> 14) & 31, n3 = (s >>> 19) & 31;
          const tot = c0 + cL + n1 + 2 * n2 + 3 * n3;
          for (let d0 = 0; d0 <= 1; d0++) {
            if (d0 && c0 === 3) continue;
            for (let dL = 0; dL <= 1; dL++) {
              if (dL && cL === 3) continue;
              const base = d0 + dL;
              for (let q = 0; q <= 3 - base; q++) {
                const pop = base + q;
                if (edge ? pop !== 3 : (pop < 1 || pop > 3)) continue;
                if (tot + pop > T) continue;
                const k0max = Math.min(q, n0);
                for (let k0 = 0; k0 <= k0max; k0++) {
                  const k1max = Math.min(q - k0, n1);
                  for (let k1 = 0; k1 <= k1max; k1++) {
                    const k2 = q - k0 - k1;
                    if (k2 > n2) continue;
                    const mult = Cb(n0, k0) * Cb(n1, k1) * Cb(n2, k2);
                    if (mult === 0n) continue;
                    const s2 = pack(c0 + d0, cL + dL,
                      n0 - k0, n1 - k1 + k0, n2 - k2 + k1, n3 + k2);
                    const v = nxt.get(s2);
                    const nv = (v === undefined ? 0n : v) + c * mult;
                    nxt.set(s2, nv);
                  }
                }
              }
            }
          }
        }
        cur = nxt;
        if (cur.size === 0) break;
      }
      let cRS = 0n;
      for (const [s, c] of cur) {
        const c0 = s & 3, cL = (s >>> 2) & 3;
        const n0 = (s >>> 4) & 31, n1 = (s >>> 9) & 31, n2 = (s >>> 14) & 31, n3 = (s >>> 19) & 31;
        if (c0 !== 3 || cL !== 3 || n0 !== 0) continue;
        const tot = c0 + cL + n1 + 2 * n2 + 3 * n3;
        if (tot !== T) continue;
        cRS += c;
      }
      if (cRS > 0n) {
        const kk = (R + 2) + ',' + (S + 2);
        byRS[kk] = (byRS[kk] || 0n) + cRS;
        total += cRS;
      }
    }
  }
  return { blocks: total, byRS };
}

const out = {};
for (let T = T1; T <= T2; T++) {
  const t0 = Date.now();
  const r = countBlocksMultiset(T);
  r.ms = Date.now() - t0;
  r.m = T + 2;
  r.N = r.blocks * 2n;
  out[T] = r;
  console.error(`T=${T}: blocks=${r.blocks} N(${T + 2})=${r.N} (${r.ms}ms)`);
}
// serialize BigInts as strings
console.log(JSON.stringify(out, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
