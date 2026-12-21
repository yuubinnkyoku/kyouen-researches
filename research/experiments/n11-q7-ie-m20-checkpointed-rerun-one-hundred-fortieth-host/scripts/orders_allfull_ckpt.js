// orders_allfull.js — INCLUSION-EXCLUSION ORDER HISTOGRAM for the ALL-FULL
// level Sigma = 4(q-1) = 24, q=7, on the 4 x m board.  Derived directly from
// count_allfull.js (same generateCircles / buildSplit / subsets6 /
// rowOverlaps / buildSide, all verbatim); the only change is that the final
// IE loop accumulates, next to the signed count N, the UNSIGNED order
// histogram
//   S[k] = sum over subsets Smask with popcount(Smask) = k of V(S),
// i.e. the total weight of |S|-th order IE terms (k >= 1).  By the
// Bonferroni inequalities the partial sums T - S_1 + ... +- S_k bracket N.
// S is indexed 0..NC (S[0] = 0 by construction, the empty set is excluded),
// terms with popcount > NC would be dropped (dropped_orders counts them;
// it is 0 for every m run so far since max binding order is small).
//
// Output JSON: {mode:"orders", m, NC, rows, total_tuples, subsets_used,
//               dropped_orders, N, S:[strings], ms}.  N must equal the
// count_allfull.js IE count; bonferroni_check.py asserts this and the
// Bonferroni bracketing against the closed form S_1 = (m-3) V_1(m).
//
// KEY-PACKING FIX (2026-12-05, found via the m=20 Bonferroni violation):
//   the old key packing `(Smask << NC) | packed` relied on JavaScript's
//   32-bit shift; at NC=17 (m=20) Smask bits >= 2^15 are truncated and
//   distinct Smasks merge, corrupting V(S). NC<=16 (m<=19) was exactly
//   safe (the pattern fits in 32 bits and `>>> NC` recovers it), so all
//   published results for m<=19 are unaffected. The fixed keys use
//   Number arithmetic: key = Smask * 2^NC + packed (safe for NC<=26).
//
//   node orders_allfull.js <m>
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
    if (points.length >= 7) out.push({ mask, points });
  }
  return out;
}

// catalog split: per circle, column sets of its points in rows {0,3} (outer)
// and rows {1,2} (inner)
function buildSplit(m) {
  const circles = generateCircles(m);
  const NC = circles.length;
  const POW = 2 ** NC;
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
  const m = parseInt(process.argv[2]);
  const { circles, NC, outCols, inCols } = buildSplit(m);
  const POW = 2 ** NC;   // minimal repair: POW was local to buildSplit and
                        // not returned; the published file cannot run without it
  for (let t = 0; t < NC; t++) {
    const nOut = outCols[t][0].length + outCols[t][1].length;
    const nIn = inCols[t][0].length + inCols[t][1].length;
    if (nOut !== 4 || nIn !== 4 || circles[t].points.length !== 8)
      throw new Error(`circle ${t}: unexpected split ${nOut}/${nIn}`);
  }
  const rows = subsets6(m);
  const T = BigInt(rows.length) ** 4n;
  const t0 = Date.now();
  // side tables: identical to count_allfull.js IE mode (verbatim)
  const buildSide = (cols, rowIdxA, rowIdxB) => {
    const ovA = rows.map(r => rowOverlaps(m, r, cols, rowIdxA));
    const ovB = rows.map(r => rowOverlaps(m, r, cols, rowIdxB));
    const table = new Map();
    for (let a = 0; a < rows.length; a++) {
      const A = ovA[a];
      for (let b = 0; b < rows.length; b++) {
        const B = ovB[b];
        let Wmask = 0, Wlist = [];
        for (let t = 0; t < NC; t++) {
          const s = A[t] + B[t];
          if (s >= 3) { Wmask |= 1 << t; Wlist.push([t, s]); }
        }
        if (!Wmask) continue;
        const k = Wlist.length;
        for (let sub = 0; sub < (1 << k); sub++) {
          let Smask = 0, packed = 0;
          for (let i = 0; i < k; i++) if ((sub >> i) & 1) {
            const [t, s] = Wlist[i];
            Smask |= 1 << t;
            if (s >= 4) packed |= 1 << t;
          }
          const key = Smask * POW + packed;
          table.set(key, (table.get(key) || 0n) + 1n);
        }
      }
    }
    return table;
  };
  const A = buildSide(outCols, 0, 1);
  const B = buildSide(inCols, 0, 1);
  const byS_A = new Map(), byS_B = new Map();
  for (const [key, cnt] of A) {
    const Smask = Math.floor(key / POW);
    if (!byS_A.has(Smask)) byS_A.set(Smask, []);
    byS_A.get(Smask).push([key % POW, cnt]);
  }
  for (const [key, cnt] of B) {
    const Smask = Math.floor(key / POW);
    if (!byS_B.has(Smask)) byS_B.set(Smask, []);
    byS_B.get(Smask).push([key % POW, cnt]);
  }
  let N = T;
  let nS = 0;
  let dropped = 0;
  const S = new Array(NC + 1).fill(0n);
  for (const [Smask, listA] of byS_A) {
    if (Smask === 0) continue;
    const listB = byS_B.get(Smask);
    if (!listB) continue;
    nS++;
    const k = popcount(Smask);
    const sign = (k & 1) ? -1n : 1n;
    let V = 0n;
    for (const [pa, ca] of listA) {
      for (const [pb, cb] of listB) {
        if ((pa | pb) !== Smask) continue;
        V += ca * cb;
      }
    }
    N += sign * V;
    if (k <= NC) S[k] += V; else dropped++;
  }
  console.log(JSON.stringify({ mode: 'orders', m, NC, rows: rows.length,
    total_tuples: T.toString(), subsets_used: nS, dropped_orders: dropped,
    N: N.toString(), S: S.map(x => x.toString()), ms: Date.now() - t0 }));
}
function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

// ==== 140th-host checkpoint append (generated; prefix is the published
// orders_allfull_repaired.js minus its trailing "main();" call) ====
// Usage:
//   node orders_allfull_ckpt.js side <m> <A|B> <stateDir> <budgetMs>
//     -> processes rows a=nextA.. while under budget, writes one partial
//        part_<side>_<NNNN>.json and updates state_<side>.json
//   node orders_allfull_ckpt.js ie <m> <stateDir>
//     -> merges all partials of both sides and runs the published IE loop,
//        printing the same JSON line as orders_allfull_repaired.js
// The per-(a,b) inner block and the final IE loop are copied verbatim from
// the published script; only the a-loop is chunked and the table is
// serialized per chunk instead of held in memory across sides.
const CKPT_fs = require('fs');
const CKPT_path = require('path');

function CKPT_main() {
  const mode = process.argv[2];
  const m = parseInt(process.argv[3]);
  const { circles, NC, outCols, inCols } = buildSplit(m);
  const POW = 2 ** NC;
  for (let t = 0; t < NC; t++) {
    const nOut = outCols[t][0].length + outCols[t][1].length;
    const nIn = inCols[t][0].length + inCols[t][1].length;
    if (nOut !== 4 || nIn !== 4 || circles[t].points.length !== 8)
      throw new Error(`circle ${t}: unexpected split ${nOut}/${nIn}`);
  }
  const rows = subsets6(m);
  const T = BigInt(rows.length) ** 4n;

  if (mode === 'side') {
    const side = process.argv[4];
    const stateDir = process.argv[5];
    const budgetMs = parseInt(process.argv[6]);
    if (side !== 'A' && side !== 'B') throw new Error('side must be A or B');
    CKPT_fs.mkdirSync(stateDir, { recursive: true });
    const cols = side === 'A' ? outCols : inCols;
    const ovA = rows.map(r => rowOverlaps(m, r, cols, 0));
    const ovB = rows.map(r => rowOverlaps(m, r, cols, 1));
    const stateFile = CKPT_path.join(stateDir, 'state_' + side + '.json');
    let nextA = 0, partIdx = 0;
    if (CKPT_fs.existsSync(stateFile)) {
      const st = JSON.parse(CKPT_fs.readFileSync(stateFile, 'utf8'));
      nextA = st.nextA; partIdx = st.partIdx;
      if (st.m !== m) throw new Error('state m mismatch');
    }
    const t0 = Date.now();
    const table = new Map();
    let a = nextA;
    for (; a < rows.length; a++) {
      if (a > nextA && Date.now() - t0 > budgetMs) break;
      const AA = ovA[a];
      for (let b = 0; b < rows.length; b++) {
        const BB = ovB[b];
        let Wmask = 0, Wlist = [];
        for (let t = 0; t < NC; t++) {
          const s = AA[t] + BB[t];
          if (s >= 3) { Wmask |= 1 << t; Wlist.push([t, s]); }
        }
        if (!Wmask) continue;
        const k = Wlist.length;
        for (let sub = 0; sub < (1 << k); sub++) {
          let Smask = 0, packed = 0;
          for (let i = 0; i < k; i++) if ((sub >> i) & 1) {
            const [t, s] = Wlist[i];
            Smask |= 1 << t;
            if (s >= 4) packed |= 1 << t;
          }
          const key = Smask * POW + packed;
          table.set(key, (table.get(key) || 0n) + 1n);
        }
      }
    }
    const entries = [];
    for (const [kk, vv] of table) entries.push([kk, vv.toString()]);
    const partFile = CKPT_path.join(stateDir,
      'part_' + side + '_' + String(partIdx).padStart(4, '0') + '.json');
    CKPT_fs.writeFileSync(partFile, JSON.stringify(
      { m, side, a0: nextA, a1: a, entries }));
    CKPT_fs.writeFileSync(stateFile, JSON.stringify(
      { m, side, nextA: a, partIdx: partIdx + 1, rows: rows.length,
        done: a >= rows.length }));
    console.log(JSON.stringify({ ckpt: 'side', m, side, a0: nextA, a1: a,
      rows: rows.length, entries: entries.length, ms: Date.now() - t0 }));
    return;
  }

  if (mode === 'ie') {
    const stateDir = process.argv[4];
    const t0 = Date.now();
    const readSide = (side) => {
      const table = new Map();
      const st = JSON.parse(CKPT_fs.readFileSync(
        CKPT_path.join(stateDir, 'state_' + side + '.json'), 'utf8'));
      if (!st.done || st.nextA !== st.rows) throw new Error('side ' + side + ' incomplete');
      if (st.m !== m) throw new Error('state m mismatch');
      let parts = 0, ents = 0;
      for (let i = 0; i < st.partIdx; i++) {
        const pf = CKPT_path.join(stateDir,
          'part_' + side + '_' + String(i).padStart(4, '0') + '.json');
        const p = JSON.parse(CKPT_fs.readFileSync(pf, 'utf8'));
        if (p.m !== m || p.side !== side) throw new Error('partial mismatch ' + pf);
        for (const [kk, cs] of p.entries) {
          const v = BigInt(cs);
          table.set(kk, (table.get(kk) || 0n) + v);
        }
        parts++; ents += p.entries.length;
      }
      return { table, parts, ents };
    };
    const RA = readSide('A');
    const RB = readSide('B');
    const A = RA.table, B = RB.table;
    const byS_A = new Map(), byS_B = new Map();
    for (const [key, cnt] of A) {
      const Smask = Math.floor(key / POW);
      if (!byS_A.has(Smask)) byS_A.set(Smask, []);
      byS_A.get(Smask).push([key % POW, cnt]);
    }
    for (const [key, cnt] of B) {
      const Smask = Math.floor(key / POW);
      if (!byS_B.has(Smask)) byS_B.set(Smask, []);
      byS_B.get(Smask).push([key % POW, cnt]);
    }
    let N = T;
    let nS = 0;
    let dropped = 0;
    const S = new Array(NC + 1).fill(0n);
    for (const [Smask, listA] of byS_A) {
      if (Smask === 0) continue;
      const listB = byS_B.get(Smask);
      if (!listB) continue;
      nS++;
      const k = popcount(Smask);
      const sign = (k & 1) ? -1n : 1n;
      let V = 0n;
      for (const [pa, ca] of listA) {
        for (const [pb, cb] of listB) {
          if ((pa | pb) !== Smask) continue;
          V += ca * cb;
        }
      }
      N += sign * V;
      if (k <= NC) S[k] += V; else dropped++;
    }
    console.log(JSON.stringify({ mode: 'orders', m, NC, rows: rows.length,
      total_tuples: T.toString(), subsets_used: nS, dropped_orders: dropped,
      N: N.toString(), S: S.map(x => x.toString()), ms: Date.now() - t0,
      ckpt_parts_A: RA.parts, ckpt_entries_A: RA.ents,
      ckpt_parts_B: RB.parts, ckpt_entries_B: RB.ents }));
    return;
  }

  throw new Error('mode must be side or ie');
}
CKPT_main();
