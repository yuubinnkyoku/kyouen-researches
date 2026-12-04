// count_ie_3xm_q4_v2.js â exact count of row-full (3 stones/row) safe configs
// on 3 x m, q = 4, via inclusion-exclusion over cocircular 4-subsets ("atoms").
//
// Method: F = sum over atom sets T of (-1)^{|T|} * N(cells(T)), where N(U) is the
// number of row-full configs containing all cells of U. The sum is organized as
// a DFS over atom sets in increasing atom index; the subtree sum
//   W(U, last) = sum over T' of atoms with idx > last (budget-valid w.r.t. U)
//                of (-1)^{|T'|} * prod(U + cells(T'))
// is by IE exactly the number of row-full configs that contain U as stones and
// contain no atom with idx > last, so 0 <= W <= prod(U) <= C(m,3)^3 < 2^53 for
// m <= 40: exact Number arithmetic (no BigInt). The answer is W(empty, -1).
//
// Budget pruning: an atom adds k_r new cells in row r; if u_r + k_r > 3 no
// config contains U + atom, so the branch contributes 0 and is skipped. This
// is exact, not a heuristic.
//
// Pool construction (complete superset of budget-valid atoms with idx > last):
// every atom has per-row cell counts <= 2 (a circle meets a row line in <= 2
// points), i.e. shape (2,2,0) or (2,1,1). Call row r "tight" if its remaining
// budget b_r = 3 - u_r is <= 1 (u_r >= 2). A budget-valid atom must consume
// <= b_r new cells in each tight row:
//   - b_r = 0: all its row-r cells lie in U -> found via through-lists of U's
//     row-r cells.
//   - b_r = 1 with |Q_r| = 1: either the cell is in U (through-lists) or it is
//     new -> atoms with exactly one row-r cell (list A_r).
//   - b_r = 1 with |Q_r| = 2: at least one cell in U -> through-lists.
//   - |Q_r| = 0: always budget-valid in row r -> atoms with no row-r cell
//     (list B_r), consulted when r is the only tight row.
//   - two tight rows t1, t2 with b = (1,1): atoms with |Q_t1| = |Q_t2| = 1 and
//     the other two cells in the free row (list S_L) cover the case where both
//     single cells are new; all other cases are covered by through-lists.
// Every pooled candidate is re-checked against the budget before recursing.
//
// v2 fixes two bugs of the first draft (shared newM array clobbered by the
// recursion, and root atoms not registered for through-lists); all per-node
// state is now local, and through-lists are built from the row bitmasks.
//
// Calibration: K1658 published F(3,4,m) m=5..15 =
//   0, 0, 64, 976, 7672, 40464, 176142, 616932, 1893812, 5008216, 12101634.
// This file reproduces those values (see README).
//
// Usage: node count_ie_3xm_q4_v2.js <catalogs.json> <m1,m2,...> [pool|naive] [memo|nomemo]
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))['three_row_q4'];
const ms = process.argv[3].split(',').map(Number);
const mode = process.argv[4] || 'pool';
const useMemo = (process.argv[5] || 'memo') === 'memo';

function popcnt(x) { let k = 0; while (x) { k += x & 1; x >>>= 1; } return k; }
const CLZ = (bit) => 31 - Math.clz32(bit); // bit position of a power of two

function compute(m) {
  const circles = CAT[String(m)].circles;
  const Q = [];
  const qMask = [];
  for (const c of circles) {
    const pts = [];
    for (let r = 0; r < 3; r++) for (const x of c[r]) pts.push([r, x]);
    const n = pts.length;
    for (let a = 0; a < n - 3; a++)
      for (let b = a + 1; b < n - 2; b++)
        for (let cc = b + 1; cc < n - 1; cc++)
          for (let dd = cc + 1; dd < n; dd++) {
            const rows = [[], [], []];
            const mk = [0, 0, 0];
            for (const p of [pts[a], pts[b], pts[cc], pts[dd]]) { rows[p[0]].push(p[1]); mk[p[0]] |= 1 << p[1]; }
            Q.push(rows);
            qMask.push(mk);
          }
  }
  // order atoms by (min packed cell, max packed cell) â any total order works;
  // this groups atoms of the same circle together and keeps indices stable.
  const packed = qMask.map(mk => {
    let mn = 1e9, mx = -1;
    for (let r = 0; r < 3; r++) for (let x = 0; x < m; x++) if ((mk[r] >> x) & 1) { const p = r * 8192 + x; if (p < mn) mn = p; if (p > mx) mx = p; }
    return [mn, mx];
  });
  const order = packed.map((_, i) => i).sort((i, j) => packed[i][0] - packed[j][0] || packed[i][1] - packed[j][1]);
  const Qm = order.map(i => qMask[i]);
  const N = Qm.length;

  // through[r][x]: atoms containing cell (r, x)
  const through = [0, 1, 2].map(() => Array.from({ length: m }, () => []));
  const A = [[], [], []]; // atoms with at most 1 cell in row r (0 or 1)
  const B = [[], [], []]; // atoms with 0 cells in row r
  const S = [[], [], []]; // atoms with |Q_L| = 2, |Q_{L+1}| = 1, |Q_{L+2}| = 1
  for (let i = 0; i < N; i++) {
    const mk = Qm[i];
    const cnt = [popcnt(mk[0]), popcnt(mk[1]), popcnt(mk[2])];
    for (let r = 0; r < 3; r++) {
      let mm = mk[r];
      while (mm) { const bit = mm & -mm; mm ^= bit; through[r][CLZ(bit)].push(i); }
      if (cnt[r] <= 1) A[r].push(i);
      if (cnt[r] === 0) B[r].push(i);
    }
    for (let L = 0; L < 3; L++) {
      const o1 = (L + 1) % 3, o2 = (L + 2) % 3;
      if (cnt[L] === 2 && cnt[o1] === 1 && cnt[o2] === 1) S[L].push(i);
    }
  }

  const binom = (n, k) => { if (k < 0 || k > n || n < 0) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; };
  const prod = Array.from({ length: 4 }, () => Array.from({ length: 4 }, () => new Array(4).fill(0)));
  for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++) for (let c = 0; c <= 3; c++)
    prod[a][b][c] = binom(m - a, 3 - a) * binom(m - b, 3 - b) * binom(m - c, 3 - c);

  const memo = new Map();
  const MEMO_CAP = 3000000; // bounded memory: stop inserting past this many
  let nodeCount = 0, memoHits = 0;
  const stampC = new Int32Array(N);
  let nodeStamp = 0;
  const uMask = [0, 0, 0];
  const uSz = [0, 0, 0];

  function dfs(last) {
    nodeCount++;
    const s0 = uSz[0], s1 = uSz[1], s2 = uSz[2];
    const b0 = 3 - s0, b1 = 3 - s1, b2 = 3 - s2;
    let W = prod[s0][s1][s2];

    if (b0 > 1 && b1 > 1 && b2 > 1) {
      // no tight row (this is the root: every atom adds a 2 in some row,
      // so any node below the root has a tight row)
      for (let ci = last + 1; ci < N; ci++) {
        const qm = Qm[ci];
        const nm0 = qm[0] & ~uMask[0], nm1 = qm[1] & ~uMask[1], nm2 = qm[2] & ~uMask[2];
        const k0 = popcnt(nm0), k1 = popcnt(nm1), k2 = popcnt(nm2);
        if (s0 + k0 > 3 || s1 + k1 > 3 || s2 + k2 > 3) continue;
        uMask[0] |= nm0; uMask[1] |= nm1; uMask[2] |= nm2;
        uSz[0] = s0 + k0; uSz[1] = s1 + k1; uSz[2] = s2 + k2;
        W -= dfs(ci);
        uMask[0] &= ~nm0; uMask[1] &= ~nm1; uMask[2] &= ~nm2;
        uSz[0] = s0; uSz[1] = s1; uSz[2] = s2;
      }
      return W;
    }

    const key = uMask[0] + ',' + uMask[1] + ',' + uMask[2] + ',' + last;
    if (useMemo) {
      const hit = memo.get(key);
      if (hit !== undefined) { memoHits++; return hit; }
    }

    nodeStamp++;
    const sc = nodeStamp;
    const pool = [];
    const pushC = (ci) => { if (ci > last && stampC[ci] !== sc) { stampC[ci] = sc; pool.push(ci); } };

    if (mode === 'naive') {
      for (let ci = last + 1; ci < N; ci++) pool.push(ci);
    } else {
      // through-lists of tight rows (cells of U in those rows)
      for (let r = 0; r < 3; r++) {
        if (3 - uSz[r] > 1) continue; // not tight
        let mm = uMask[r];
        while (mm) { const bit = mm & -mm; mm ^= bit; const tl = through[r][CLZ(bit)]; for (let i = 0; i < tl.length; i++) pushC(tl[i]); }
      }
      const tightRows = [];
      for (let r = 0; r < 3; r++) if (3 - uSz[r] <= 1) tightRows.push(r);
      if (tightRows.length === 1) {
        const t = tightRows[0];
        const list = (3 - uSz[t] === 1) ? A[t] : B[t];
        for (const ci of list) pushC(ci);
      } else if (tightRows.length === 2) {
        const t1 = tightRows[0], t2 = tightRows[1], L = 3 - t1 - t2;
        const c1 = 3 - uSz[t1], c2 = 3 - uSz[t2];
        if (c1 === 1 && c2 === 1) {
          for (const ci of S[L]) pushC(ci);
        } else {
          for (const ci of S[L]) {
            if (ci <= last || stampC[ci] === sc) continue;
            const qm = Qm[ci];
            // S[L] atoms have exactly one cell in t1 and one in t2
            let ok = true;
            if (c1 === 0) { const q = qm[t1]; const bit = q & -q; if (!((uMask[t1] & bit))) ok = false; }
            if (ok && c2 === 0) { const q = qm[t2]; const bit = q & -q; if (!((uMask[t2] & bit))) ok = false; }
            if (ok) { stampC[ci] = sc; pool.push(ci); }
          }
        }
      }
      // three tight rows: through-lists already cover everything
      // (an atom must share a U cell in every tight row)
    }

    for (const ci of pool) {
      const qm = Qm[ci];
      const nm0 = qm[0] & ~uMask[0], nm1 = qm[1] & ~uMask[1], nm2 = qm[2] & ~uMask[2];
      const k0 = popcnt(nm0), k1 = popcnt(nm1), k2 = popcnt(nm2);
      if (k0 + k1 + k2 === 0) {
        // atom ci is contained in U: every row-full config containing U contains
        // ci, so none avoids all atoms with idx > last â the subtree sum is 0.
        if (useMemo && memo.size < MEMO_CAP) memo.set(key, 0);
        return 0;
      }
      if (s0 + k0 > 3 || s1 + k1 > 3 || s2 + k2 > 3) continue;
      uMask[0] |= nm0; uMask[1] |= nm1; uMask[2] |= nm2;
      uSz[0] = s0 + k0; uSz[1] = s1 + k1; uSz[2] = s2 + k2;
      W -= dfs(ci);
      uMask[0] &= ~nm0; uMask[1] &= ~nm1; uMask[2] &= ~nm2;
      uSz[0] = s0; uSz[1] = s1; uSz[2] = s2;
    }

    if (useMemo && memo.size < MEMO_CAP) memo.set(key, W);
    return W;
  }

  const F = dfs(-1);
  return { m, N, circles: circles.length, F: F.toString(), nodes: nodeCount, memoHits, memoSize: memo.size, mode, useMemo };
}

const out = [];
for (const m of ms) {
  const t0 = Date.now();
  const r = compute(m);
  r.ms = Date.now() - t0;
  out.push(r);
  console.error(JSON.stringify(r));
}
console.log(JSON.stringify(out));
