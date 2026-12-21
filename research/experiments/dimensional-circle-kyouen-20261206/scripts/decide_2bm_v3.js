// decide_2bm_v3.js -- v2 + two pure optimizations that do not change the search
// space, plus the v2f witness-flush mechanism:
//
//   [lazy slice enumeration] v2 always enumerated BOTH slice config lists
//   before pairing; when the slice-0 list is empty (the common case for tight
//   budgets) the slice-1 enumeration -- often 10^5 configs and the dominant
//   cost -- is wasted.  v3 enumerates slice-0 first and skips the arrangement
//   if it is empty (an empty list contributes no pair checks, so this cannot
//   change any report counter except wall_ms), then enumerates slice-1 and
//   skips if that is empty.  All counters (arrangements_total/processed,
//   pattern_pairs, pair_checks, xline/colpairs pruned, solutions_*) are
//   unchanged by construction; calibration against v2 reports must match.
//
//   [bounded config cache] v2's configCache grew monotonically across
//   arrangements and OOM-killed runs near the sandbox memcg (~950MB).  v3
//   clears the cache whenever heapUsed exceeds CACHE_LIMIT_MB (default 500).
//   sliceConfigs is a pure function, so clearing is always sound.
//
//   [witness flush (from v2f)] if FLUSH_FILE is set, every discovered witness
//   is appended to that file immediately, surviving environment resets.
//
// Everything else is byte-identical to v2 (same lemmas, same depends_on).
//
// (original v2 header continues below for the record)
// B(2,b,m), upgrading the published decide_2bm.js with three additional
// universal constraints so that previously infeasible cases (e.g. (2,6,8)
// T=24, whose {2^12} type made the v1 slice-pair loop ~10^14 iterations)
// become tractable:
//
//   [Y-budget, from K1759 all-3-axis Sum2 lemma] For every axis-parallel line
//   family, the within-line pair-sum sets are pairwise disjoint across lines
//   and contained in [1, 2L-3] (L = line length).  For y-lines (fixed (x,z),
//   y in [0,b-1]) this gives  sum_z C(c_z, 2)  <= 2b-3  where c_z counts the
//   chosen points of BOTH slices in column z.  Each slice's DFS therefore
//   tracks column counts (cap 3: four points on a y-line are collinear) and
//   prunes  colPairs(slice) <= (2b-3) - minColPairs(other slice size).
//
//   [X-line rectangle lemma] Two fully-chosen x-lines (fixed (y,z), x in
//   {0,1}) form an axis-parallel rectangle, which is concyclic, hence
//   forbidden.  So any safe set has |pts0 cap pts1| <= 1 (slice-local ids).
//
//   [Sum2 mask bucketing] Slice-1 configs are bucketed by their Sum2 mask;
//   slice-0 configs only iterate compatible buckets (mask AND = 0), replacing
//   v1's full c0 x c1 scan.
//
// Everything else (arrangement enumeration with the z-axis budget, x-swap
// quotient, P-safe slice enumeration, catalog-exact C-quad adjacency, and the
// full-catalog final check of every candidate) is unchanged from v1; v2 is
// sound iff v1 is, and the prunes only remove configurations that no safe
// set can contain.
//
// Usage: node decide_2bm_v3.js <catalog.json> <T> [maxRecord] [--count-only]
// Output: JSON report on stdout (count-only mode reports config counts only).
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const maxRecord = parseInt(process.argv[4] || '200', 10);
const countOnly = process.argv.includes('--count-only');
const CACHE_LIMIT_MB = parseInt(process.env.CACHE_LIMIT_MB || '500', 10);
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;
const U = 2 * m - 3;              // z-axis Sum2 budget universe [1, U]
const Uy = 2 * b - 3;             // y-axis Sum2 budget universe [1, Uy]
const R = 2 * b;                 // number of rows
const unpack = (p) => [p % 2, ((p >> 1) % b), Math.floor(p / (2 * b))];
const locOf = (p) => ((p >> 1) % b) + b * Math.floor(p / (2 * b));
// ---- split catalog into P0, P1, C -----------------------------------------
const P = [[], []];
const Cq = [];
let bad = 0;
for (const q of cat.quads) {
  const xs = q.map(p => p % 2);
  const n0 = xs.filter(v => v === 0).length;
  if (n0 === 4) P[0].push(q.map(locOf).sort((x, y) => x - y));
  else if (n0 === 0) P[1].push(q.map(locOf).sort((x, y) => x - y));
  else if (n0 === 2) {
    const l0 = q.filter(p => p % 2 === 0).map(locOf).sort((x, y) => x - y);
    const l1 = q.filter(p => p % 2 === 1).map(locOf).sort((x, y) => x - y);
    Cq.push({ p0: l0, p1: l1 });
  } else { bad++; }
}
if (bad > 0) throw new Error('catalog has non-P non-C splits: ' + bad);
const key4 = (q) => q.join(',');
const set0 = new Set(P[0].map(key4)), set1 = new Set(P[1].map(key4));
let pMismatch = 0;
for (const k of set0) if (!set1.has(k)) pMismatch++;
for (const k of set1) if (!set0.has(k)) pMismatch++;
// ---- C adjacency -----------------------------------------------------------
const pk = (u, v) => u + ',' + v;
const cAdj = new Map();
for (const q of Cq) {
  const k = pk(q.p0[0], q.p0[1]);
  if (!cAdj.has(k)) cAdj.set(k, []);
  cAdj.get(k).push(pk(q.p1[0], q.p1[1]));
}
// ---- z-subsets per size ----------------------------------------------------
const subsets = { 0: [[]], 1: [], 2: [], 3: [] };
for (let s = 1; s <= 3; s++) {
  const rec = (start, cur) => {
    if (cur.length === s) { subsets[s].push(cur.slice()); return; }
    for (let z = start; z < m; z++) { cur.push(z); rec(z + 1, cur); cur.pop(); }
  };
  rec(0, []);
}
const pairSumsOf = (sub) => {
  const o = [];
  for (let i = 0; i < sub.length; i++) for (let j = i + 1; j < sub.length; j++) o.push(sub[i] + sub[j]);
  return o;
};
// ---- min colPairs for k points over m columns with column cap 3 ------------
function minColPairs(k) {
  if (k <= m) return 0;
  if (k <= 2 * m) return k - m;
  return (k - m) + (k - 2 * m); // j twos then j' threes: (k-m) + (k-2m)
}
// ---- slice config enumeration (cached by pattern+cap) ----------------------
const configCache = new Map();
function sliceConfigs(pattern, cap) {
  const ckey = pattern.join('') + '|' + cap;
  if (configCache.has(ckey)) return configCache.get(ckey);
  const Pq = P[0];
  const NP = b * m;
  const byPoint = Array.from({ length: NP }, () => []);
  Pq.forEach((q, i) => q.forEach(p => byPoint[p].push(i)));
  const out = [];
  const quadCount = new Uint8Array(Pq.length);
  const pts = [];
  const col = new Int8Array(m);
  let colPairs = 0;
  function dfs(y, sumMask) {
    if (y === b) {
      out.push({ sumMask, colPairs, pts: pts.slice().sort((x, y) => x - y) });
      return;
    }
    for (const sub of subsets[pattern[y]]) {
      const ps = pairSumsOf(sub);
      let mm = sumMask, ok = true;
      for (const s of ps) { if (mm & (1 << s)) { ok = false; break; } mm |= (1 << s); }
      if (!ok) continue;
      const locals = [];
      let cpDelta = 0, colOk = true;
      for (const z of sub) {
        if (col[z] === 3) { colOk = false; break; }
        cpDelta += col[z];
        locals.push(y + b * z);
      }
      if (!colOk) continue;
      if (colPairs + cpDelta > cap) continue;
      let badQ = false; const touched = [];
      for (const p of locals) for (const qi of byPoint[p]) {
        quadCount[qi]++; touched.push(qi);
        if (quadCount[qi] === 4) badQ = true;
      }
      if (!badQ) {
        for (const z of sub) col[z]++;
        colPairs += cpDelta;
        for (const p of locals) pts.push(p);
        dfs(y + 1, mm);
        for (const p of locals) pts.pop();
        colPairs -= cpDelta;
        for (const z of sub) col[z]--;
      }
      for (const qi of touched) quadCount[qi]--;
    }
  }
  dfs(0, 0);
  configCache.set(ckey, out);
  if (process.memoryUsage().heapUsed > CACHE_LIMIT_MB * 1048576) configCache.clear(); // bounded cache: pure fn, safe to drop
  return out;
}
// ---- admissible size arrangements over R rows -------------------------------
function* arrangements() {
  const sizes = new Array(R).fill(0);
  for (let t3 = 0; t3 <= R; t3++) {
    for (let t2 = 0; t2 + t3 <= R; t2++) {
      for (let t1 = 0; t3 + t2 + t1 <= R; t1++) {
        if (3 * t3 + 2 * t2 + t1 !== T) continue;
        if (3 * t3 + t2 > U) continue;
        const idx = [];
        for (let i = 0; i < R; i++) idx.push(i);
        const combos = (n, k) => {
          const res = [];
          const rec = (start, cur) => {
            if (cur.length === k) { res.push(cur.slice()); return; }
            for (let i = start; i < n; i++) { cur.push(i); rec(i + 1, cur); cur.pop(); }
          };
          rec(0, []);
          return res;
        };
        for (const rows3 of combos(R, t3)) {
          const r3 = new Set(rows3);
          const rest = idx.filter(i => !r3.has(i));
          for (const rows2 of combos(rest.length, t2)) {
            const r2 = new Set(rows2.map(i => rest[i]));
            const rest2 = rest.filter(i => !r2.has(i));
            for (const rows1 of combos(rest2.length, t1)) {
              const r1 = new Set(rows1.map(i => rest2[i]));
              const arr = new Array(R).fill(0);
              for (const i of r3) arr[i] = 3;
              for (const i of r2) arr[i] = 2;
              for (const i of r1) arr[i] = 1;
              yield arr;
            }
          }
        }
      }
    }
  }
}
// ---- full-catalog safety check of a candidate global point set --------------
function safeFull(gpts) {
  const inS = new Uint8Array(N);
  for (const p of gpts) inS[p] = 1;
  for (const q of cat.quads) {
    let n = 0;
    for (const p of q) n += inS[p];
    if (n >= 4) return false;
  }
  return true;
}
// ---- x-line overlap count (sorted local id arrays) --------------------------
function overlapCount(A, B) {
  let i = 0, j = 0, c = 0;
  while (i < A.length && j < B.length) {
    if (A[i] === B[j]) { c++; if (c > 1) return c; i++; j++; }
    else if (A[i] < B[j]) i++;
    else j++;
  }
  return c;
}
// ---- main search ------------------------------------------------------------
const t0 = Date.now();
let arrangementsTotal = 0, arrangementsProcessed = 0;
let patternPairs = 0, pairChecks = 0, solutions = [], solutionCount = 0;
let xlinePruned = 0, colPairsPruned = 0;
const typeCount = new Map();
const countReport = [];
for (const arr of arrangements()) {
  arrangementsTotal++;
  const sw = arr.slice(b).concat(arr.slice(0, b));
  let cmp = 0;
  for (let i = 0; i < R && cmp === 0; i++) cmp = arr[i] - sw[i];
  if (cmp < 0) continue;
  const sig = arr.slice().sort((x, y) => y - x).join('');
  const p0 = arr.slice(0, b), p1 = arr.slice(b);
  const n0 = p0.reduce((s, v) => s + v, 0), n1 = p1.reduce((s, v) => s + v, 0);
  const cap0 = Uy - minColPairs(n1), cap1 = Uy - minColPairs(n0);
  const c0list = sliceConfigs(p0, cap0);
  patternPairs++;
  arrangementsProcessed++;
  if (!typeCount.has(sig)) typeCount.set(sig, 0);
  if (arrangementsProcessed % 25 === 0) console.error('prog arr=' + arrangementsProcessed + '/' + arrangementsTotal + ' c0=' + c0list.length + ' c1=lazy' + ' sols=' + solutionCount + ' heap=' + (process.memoryUsage().heapUsed >> 20) + 'MB t=' + ((Date.now() - t0) / 1000 | 0) + 's');
  if (c0list.length === 0) {
    if (countOnly) countReport.push({ type: sig, c0: 0, c1: -1, surviving_pairs: 0 });
    continue;
  }
  const c1list = sliceConfigs(p1, cap1);
  if (c1list.length === 0) {
    if (countOnly) countReport.push({ type: sig, c0: c0list.length, c1: 0, surviving_pairs: 0 });
    continue;
  }
  if (countOnly) {
    // estimate compatible pair volume via mask buckets
    const buckets = new Map();
    for (const c of c1list) {
      if (!buckets.has(c.sumMask)) buckets.set(c.sumMask, []);
      buckets.get(c.sumMask).push(c);
    }
    let vol = 0;
    for (const c0 of c0list) {
      for (const [mk, lst] of buckets) {
        if (c0.sumMask & mk) continue;
        for (const c1 of lst) {
          if (c0.colPairs + c1.colPairs > Uy) { colPairsPruned++; continue; }
          if (overlapCount(c0.pts, c1.pts) > 1) { xlinePruned++; continue; }
          vol++;
        }
      }
    }
    countReport.push({ type: sig, c0: c0list.length, c1: c1list.length, surviving_pairs: vol });
    console.error('count type=' + sig + ' c0=' + c0list.length + ' c1=' + c1list.length + ' surviving=' + vol + ' t=' + ((Date.now() - t0) / 1000 | 0) + 's');
    continue;
  }
  // bucket c1 by sumMask
  const buckets = new Map();
  for (const c of c1list) {
    if (!buckets.has(c.sumMask)) buckets.set(c.sumMask, []);
    buckets.get(c.sumMask).push(c);
  }
  for (const c0 of c0list) {
    const F = new Set();
    const pts0 = c0.pts;
    for (let u = 0; u < pts0.length; u++) for (let v = u + 1; v < pts0.length; v++) {
      const lst = cAdj.get(pk(pts0[u], pts0[v]));
      if (lst) for (const s1 of lst) F.add(s1);
    }
    for (const [mk, lst] of buckets) {
      if (c0.sumMask & mk) continue;
      for (const c1 of lst) {
        if (c0.colPairs + c1.colPairs > Uy) { colPairsPruned++; continue; }
        pairChecks++;
        if (overlapCount(pts0, c1.pts) > 1) { xlinePruned++; continue; }
        const pts1 = c1.pts;
        let conflict = false;
        for (let u = 0; u < pts1.length && !conflict; u++) for (let v = u + 1; v < pts1.length && !conflict; v++) {
          if (F.has(pk(pts1[u], pts1[v]))) conflict = true;
        }
        if (!conflict) {
          const gpts = [];
          for (const u of pts0) gpts.push(2 * u);
          for (const u of pts1) gpts.push(2 * u + 1);
          gpts.sort((x, y) => x - y);
          const ok = safeFull(gpts);
          typeCount.set(sig, typeCount.get(sig) + 1);
          if (ok) {
            solutionCount++;
            if (solutions.length < maxRecord) solutions.push({ type: sig, witness: gpts });
            if (process.env.FLUSH_FILE) { try { fs.appendFileSync(process.env.FLUSH_FILE, JSON.stringify({ type: sig, witness: gpts }) + '\n'); } catch (e) {} }
          } else {
            throw new Error('INTERNAL ERROR: candidate failed full catalog check: ' + JSON.stringify(gpts));
          }
        }
      }
    }
  }
}
const report = {
  box: cat.box, target: T, budget_universe: U, y_budget_universe: Uy,
  catalog_quads: cat.quads.length, p_quads: [P[0].length, P[1].length],
  p_slice_mismatch: pMismatch, c_quads: Cq.length,
  arrangements_total: arrangementsTotal, arrangements_processed: arrangementsProcessed,
  pattern_pairs: patternPairs, pair_checks: pairChecks,
  xline_pruned: xlinePruned, colpairs_pruned: colPairsPruned,
  solutions_found: solutionCount,
  solutions_by_type: Object.fromEntries(typeCount),
  witnesses: solutions.filter(s => s.witness).slice(0, 5).map(s => s.witness),
  complete: true, wall_ms: Date.now() - t0,
  depends_on: [
    'K1755 budget theorem (row cap 3 + Sum2 disjoint in [1,2m-3])',
    'K1759 all-3-axis Sum2 lemma (y-column budget 2b-3, x-line rectangle <= 1)',
    'split classification theorem (P/C only, no 3+1)',
    'x-line rectangle lemma (two full x-lines form a cyclic rectangle)'
  ],
};
if (countOnly) report.count_mode = countReport;
console.log(JSON.stringify(report, null, 1));
