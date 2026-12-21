// count_allfull.js — EXACT COUNT of maximal safe configurations at the
// ALL-FULL level Sigma = 4(q-1) = 24 for q=7 on the 4 x m board, via
// inclusion-exclusion over violating catalog circles.
//
// LEMMA (proved, see README): for q >= 5 on 4 x m, a configuration with
// every row holding exactly q-1 = 6 stones is maximal safe
//   <=>  every catalog circle (>= 7 board points) holds <= 6 stones.
// Maximality is automatic: every empty cell's row has exactly 6 stones,
// so it is row-blocked.  Safety: rows have 6 < 7 stones; non-horizontal
// lines meet the 4 rows in <= 4 < 7 points; so only catalog circles can
// violate.  Hence
//   N(m,24) = #{(r0,r1,r2,r3) : each a 6-subset of [0,m), every catalog
//              circle C has |C cap S| <= 6}.
//
// Circle generation VERBATIM from the published search_mu7_census.js
// (same generateCircles, >= 7 filter).  Catalog fact (calib-verified):
// exactly m-3 circles, each 8 points, 2 per row.
//
// Method: split each circle's points into OUTER part (rows 0,3) and INNER
// part (rows 1,2).  For a tuple, outer_t + inner_t = |C_t cap S|.
// Violation on t <=> outer_t + inner_t >= 7, which needs outer_t >= 3 and
// inner_t >= 3 (each <= 4).  Inclusion-exclusion over subsets S of circles:
//   N = sum_{S subseteq circles} (-1)^{|S|} V(S),
//   V(S) = sum_{alpha,beta in {3,4}^S, alpha_t+beta_t >= 7 (all t in S)}
//          A(S,alpha) * B(S,beta),
// where A(S,alpha) = #{(r0,r3) ordered pairs of 6-subsets with outer_t =
// alpha_t for all t in S} and B(S,beta) likewise for (r1,r2) inner parts.
// A is built by scanning all C(m,6)^2 outer pairs once and, for each pair,
// inserting +1 at every subset of its binding set W = {t : outer_t >= 3}
// (pairs binding nowhere only contribute to V(empty set) = total).
// All arithmetic is exact (BigInt).
//
//   node count_allfull.js <m>            — IE count
//   node count_allfull.js brute <m>     — direct quadruple enumeration
//   node count_allfull.js mitm <m>       — meet-in-the-middle on full
//                                          outer/inner vectors (distinct
//                                          vector hash, m <= 10)
'use strict';

function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= 99) out.push({ mask, points });
  }
  return out;
}

// catalog split: per circle, column sets of its points in rows {0,3} (outer)
// and rows {1,2} (inner)
function buildSplit(m) {
  const circles = generateCircles(m);
  const NC = circles.length;
  const outCols = [], inCols = [];   // per circle: [{row,cols}...]
  for (const c of circles) {
    const oc = [[], []], ic = [[], []];  // [row0,row3], [row1,row2]
    for (const k of c.points) {
      const y = (k / m) | 0, x = k % m;
      if (y === 0) oc[0].push(x); else if (y === 3) oc[1].push(x);
      else if (y === 1) ic[0].push(x); else ic[1].push(x);
    }
    outCols.push(oc); inCols.push(ic);
  }
  return { circles, NC, outCols, inCols };
}

function subsets6(m) {
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, 6, 0);
  return out;
}

// per-row overlap vector of a 6-subset against a side's column sets:
// ov[t] = |r ∩ cols(side, t, rowIdx)|  (rowIdx = which row of the side)
function rowOverlaps(m, r, cols, rowIdx) {
  const ov = new Uint8Array(cols.length);
  for (let t = 0; t < cols.length; t++) {
    let c = 0;
    for (const x of cols[t][rowIdx]) if ((r >> x) & 1) c++;
    ov[t] = c;
  }
  return ov;
}

function main() {
  const mode = process.argv[2];
  const m = parseInt(process.argv[3]);
  const { circles, NC, outCols, inCols } = buildSplit(m);
  // sanity: every circle has exactly 2 points per row (8 total), so each
  // side has 4 points; assert loudly otherwise.
  for (let t = 0; t < NC; t++) {
    const nOut = outCols[t][0].length + outCols[t][1].length;
    const nIn = inCols[t][0].length + inCols[t][1].length;
    if (nOut !== 4 || nIn !== 4 || circles[t].points.length !== 8)
      throw new Error(`circle ${t}: unexpected split ${nOut}/${nIn}`);
  }
  const rows = subsets6(m);
  const T = BigInt(rows.length) ** 4n;

  if (mode === 'brute') {
    // direct quadruple enumeration with per-circle popcount check
    // precompute per-row-pair (outer) and (inner) combined vectors
    const ovs = rows.map(r => rowOverlaps(m, r, outCols, 0));
    const ovs3 = rows.map(r => rowOverlaps(m, r, outCols, 1));
    const ivs = rows.map(r => rowOverlaps(m, r, inCols, 0));
    const ivs2 = rows.map(r => rowOverlaps(m, r, inCols, 1));
    let n = 0n;
    for (let a = 0; a < rows.length; a++) {
      const A0 = ovs[a];
      for (let b = 0; b < rows.length; b++) {
        const A3 = ovs3[b];
        for (let c = 0; c < rows.length; c++) {
          const B1 = ivs[c];
          for (let d = 0; d < rows.length; d++) {
            const B2 = ivs2[d];
            let ok = true;
            for (let t = 0; t < NC; t++) {
              if (A0[t] + A3[t] + B1[t] + B2[t] >= 7) { ok = false; break; }
            }
            if (ok) n++;
          }
        }
      }
    }
    console.log(JSON.stringify({ mode, m, NC, count: n.toString() }));
    return;
  }

  if (mode === 'mitm') {
    // meet in the middle on FULL outer/inner vectors
    const key = (v) => v.join(',');
    const outerMap = new Map();
    for (const r0 of rows) { const A0 = rowOverlaps(m, r0, outCols, 0);
      for (const r3 of rows) { const A3 = rowOverlaps(m, r3, outCols, 1);
        const v = [];
        for (let t = 0; t < NC; t++) v.push(A0[t] + A3[t]);
        const k = key(v);
        outerMap.set(k, (outerMap.get(k) || 0n) + 1n);
      } }
    const innerList = [];
    const innerMap = new Map();
    for (const r1 of rows) { const B1 = rowOverlaps(m, r1, inCols, 0);
      for (const r2 of rows) { const B2 = rowOverlaps(m, r2, inCols, 1);
        const v = [];
        for (let t = 0; t < NC; t++) v.push(B1[t] + B2[t]);
        const k = key(v);
        innerMap.set(k, (innerMap.get(k) || 0n) + 1n);
      } }
    const innerKeys = [...innerMap.keys()].map(k => k.split(',').map(Number));
    let n = 0n;
    for (const [ok, cnt] of outerMap) {
      const ov = ok.split(',').map(Number);
      for (const iv of innerKeys) {
        let ok2 = true;
        for (let t = 0; t < NC; t++) if (ov[t] + iv[t] >= 7) { ok2 = false; break; }
        if (ok2) n += cnt * innerMap.get(iv.join(','));
      }
    }
    console.log(JSON.stringify({ mode, m, NC, distinct_outer: outerMap.size, distinct_inner: innerKeys.length, count: n.toString() }));
    return;
  }

  // ---- inclusion-exclusion ----
  const t0 = Date.now();
  // side tables: A[S_mask][packed alpha] -> count   (alpha_t in {3,4} on S)
  // packed key: (S_mask << NC) | packedAlpha, packedAlpha bit t = alpha_t - 3
  const buildSide = (cols, rowIdxA, rowIdxB) => {
    const ovA = rows.map(r => rowOverlaps(m, r, cols, rowIdxA));
    const ovB = rows.map(r => rowOverlaps(m, r, cols, rowIdxB));
    const table = new Map();
    for (let a = 0; a < rows.length; a++) {
      const A = ovA[a];
      for (let b = 0; b < rows.length; b++) {
        const B = ovB[b];
        // binding set W and packed values
        let Wmask = 0, Wlist = [];
        for (let t = 0; t < NC; t++) {
          const s = A[t] + B[t];
          if (s >= 3) { Wmask |= 1 << t; Wlist.push([t, s]); }
        }
        if (!Wmask) continue;
        // enumerate subsets of Wlist
        const k = Wlist.length;
        for (let sub = 0; sub < (1 << k); sub++) {
          let Smask = 0, packed = 0;
          for (let i = 0; i < k; i++) if ((sub >> i) & 1) {
            const [t, s] = Wlist[i];
            Smask |= 1 << t;
            if (s >= 4) packed |= 1 << t;   // alpha_t - 3 in {0,1}
          }
          const key = (Smask << NC) | packed;
          table.set(key, (table.get(key) || 0n) + 1n);
        }
      }
    }
    return table;
  };
  const A = buildSide(outCols, 0, 1);
  const B = buildSide(inCols, 0, 1);
  // group keys by S_mask
  const byS_A = new Map(), byS_B = new Map();
  for (const [key, cnt] of A) {
    const Smask = key >>> NC;
    if (!byS_A.has(Smask)) byS_A.set(Smask, []);
    byS_A.get(Smask).push([key & ((1 << NC) - 1), cnt]);
  }
  for (const [key, cnt] of B) {
    const Smask = key >>> NC;
    if (!byS_B.has(Smask)) byS_B.set(Smask, []);
    byS_B.get(Smask).push([key & ((1 << NC) - 1), cnt]);
  }
  let N = T;
  let nS = 0;
  for (const [Smask, listA] of byS_A) {
    if (Smask === 0) continue;
    const listB = byS_B.get(Smask);
    if (!listB) continue;
    nS++;
    const sign = (popcount(Smask) & 1) ? -1n : 1n;
    // V(S) = sum over alpha,beta with alpha_t + beta_t >= 7 on all t in S
    // alpha_t in {3,4} (packed bit 0 -> 3, 1 -> 4), same for beta.
    // violation pairs: (3,4),(4,3),(4,4) -> NOT (3,3).
    let V = 0n;
    for (const [pa, ca] of listA) {
      for (const [pb, cb] of listB) {
        // violation on every t in S <=> alpha_t=4 or beta_t=4 on every t
        // (pairs (3,4),(4,3),(4,4) violate; (3,3) does not)
        if ((pa | pb) !== Smask) continue;
        V += ca * cb;
      }
    }
    N += sign * V;
  }
  console.log(JSON.stringify({ mode: 'ie', m, NC, rows: rows.length, total_tuples: T.toString(),
    tableA: A.size, tableB: B.size, subsets_used: nS, count: N.toString(), ms: Date.now() - t0 }));
}
function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
main();
