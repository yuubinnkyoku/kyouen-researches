// decide_2bm_v4.js -- v3 + resumable chunked execution.
//
// v4 keeps v3's search space, lemmas and counters exactly (same P/C split,
// y-budget, x-line rectangle lemma, Sum2 bucketing, lazy slice enumeration,
// bounded cache); the only additions are chunking:
//
//   [resume] if env RESUME_FILE names an existing state file, the run skips
//   the first state.yielded arrangements (the arrangements() generator is a
//   pure nested-combination enumeration, so re-yielding without processing is
//   negligible) and then continues, adding to the saved counters.  The final
//   report's counters are therefore exactly those of one uninterrupted v3
//   run.  Calibration contract: v4 under any chunk split must reproduce the
//   published v3 report counters and solutions_by_type exactly; verified on
//   (2,6,6) T=20 against cal_2_6_6_T20_v3.json (3-chunk kill/resume, all
//   counters + by_type + witnesses identical).
//
//   [periodic state] every SAVE_INTERVAL_MS the run writes an atomic state
//   file with yielded/processed/pattern_pairs/pair_checks/xline_pruned/
//   colpairs_pruned/solution_count/solutions/type_count, so a sandbox chunk
//   that is killed still leaves resumable progress.
//
//   [witness flush] unchanged from v3 (FLUSH_FILE appends every witness).
//
// Usage: node decide_2bm_v4.js <catalog.json> <T> [maxRecord]
// Env:   RESUME_FILE=<path> SAVE_INTERVAL_MS=<ms> FLUSH_FILE=<path>
'use strict';
const fs = require('fs');
const catFile = process.argv[2];
const T = parseInt(process.argv[3], 10);
const maxRecord = parseInt(process.argv[4] || '200', 10);
const CACHE_LIMIT_MB = parseInt(process.env.CACHE_LIMIT_MB || '500', 10);
const RESUME_FILE = process.env.RESUME_FILE || null;
const SAVE_INTERVAL_MS = parseInt(process.env.SAVE_INTERVAL_MS || '30000', 10);
const cat = JSON.parse(fs.readFileSync(catFile, 'utf8'));
const [a, b, m] = cat.box;
if (a !== 2) throw new Error('x must be 2-valued');
const N = cat.n_points;
const U = 2 * m - 3;              // z-axis Sum2 budget universe [1, U]
const Uy = 2 * b - 3;             // y-axis Sum2 budget universe [1, Uy]
const R = 2 * b;                 // number of rows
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
  return (k - m) + (k - 2 * m);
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
  if (process.memoryUsage().heapUsed > CACHE_LIMIT_MB * 1048576) configCache.clear();
  return out;
}
// ---- admissible size arrangements over R rows -------------------------------
function* arrangements() {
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
// ---- resume state ------------------------------------------------------------
let ST = {
  yielded: 0, processed: 0, patternPairs: 0, pairChecks: 0,
  xlinePruned: 0, colPairsPruned: 0, solutionCount: 0,
  solutions: [], typeCount: {},
};
let resumed = false;
let resumeSkip = 0;
if (RESUME_FILE) {
  try {
    const s = JSON.parse(fs.readFileSync(RESUME_FILE, 'utf8'));
    if (typeof s.yielded === 'number' && typeof s.processed === 'number') {
      ST = {
        yielded: s.yielded, processed: s.processed, patternPairs: s.pattern_pairs,
        pairChecks: s.pair_checks, xlinePruned: s.xline_pruned, colPairsPruned: s.colpairs_pruned,
        solutionCount: s.solution_count, solutions: s.solutions || [], typeCount: s.type_count || {},
      };
      resumeSkip = s.yielded;
      resumed = true;
      console.error('[' + new Date().toISOString() + '] resumed from ' + RESUME_FILE + ': yielded=' + ST.yielded + ' processed=' + ST.processed + ' sols=' + ST.solutionCount);
    }
  } catch (e) { /* no state: fresh start */ }
}
function saveState(force) {
  if (!RESUME_FILE) return;
  const rec = {
    box: cat.box, target: T, yielded: ST.yielded, processed: ST.processed,
    pattern_pairs: ST.patternPairs, pair_checks: ST.pairChecks,
    xline_pruned: ST.xlinePruned, colpairs_pruned: ST.colPairsPruned,
    solution_count: ST.solutionCount, solutions: ST.solutions, type_count: ST.typeCount,
    saved_at: new Date().toISOString(),
  };
  const tmp = RESUME_FILE + '.tmp';
  fs.writeFileSync(tmp, JSON.stringify(rec));
  fs.renameSync(tmp, RESUME_FILE);
  if (force) console.error('[' + new Date().toISOString() + '] state saved: yielded=' + ST.yielded + ' processed=' + ST.processed);
}
// ---- main search ------------------------------------------------------------
const t0 = Date.now();
let lastSave = t0;
let arrangementsTotal = 0; // this chunk's yield counter (incl. resume-skipped)
for (const arr of arrangements()) {
  arrangementsTotal++;
  if (resumed && arrangementsTotal <= resumeSkip) continue; // already done in a previous chunk
  ST.yielded++;
  const sw = arr.slice(b).concat(arr.slice(0, b));
  let cmp = 0;
  for (let i = 0; i < R && cmp === 0; i++) cmp = arr[i] - sw[i];
  if (cmp < 0) continue;
  const sig = arr.slice().sort((x, y) => y - x).join('');
  const p0 = arr.slice(0, b), p1 = arr.slice(b);
  const n0 = p0.reduce((s, v) => s + v, 0), n1 = p1.reduce((s, v) => s + v, 0);
  const cap0 = Uy - minColPairs(n1), cap1 = Uy - minColPairs(n0);
  const c0list = sliceConfigs(p0, cap0);
  ST.patternPairs++;
  ST.processed++;
  if (!ST.typeCount[sig]) ST.typeCount[sig] = 0;
  if (ST.processed % 25 === 0) console.error('prog arr=' + ST.processed + ' chunk_yield=' + arrangementsTotal + ' c0=' + c0list.length + ' c1=lazy' + ' sols=' + ST.solutionCount + ' heap=' + (process.memoryUsage().heapUsed >> 20) + 'MB t=' + ((Date.now() - t0) / 1000 | 0) + 's');
  if (c0list.length === 0) continue;
  const c1list = sliceConfigs(p1, cap1);
  if (c1list.length === 0) continue;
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
        if (c0.colPairs + c1.colPairs > Uy) { ST.colPairsPruned++; continue; }
        ST.pairChecks++;
        if (overlapCount(pts0, c1.pts) > 1) { ST.xlinePruned++; continue; }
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
          if (!ST.typeCount[sig]) ST.typeCount[sig] = 0;
          ST.typeCount[sig]++;
          if (ok) {
            ST.solutionCount++;
            if (ST.solutions.length < maxRecord) ST.solutions.push({ type: sig, witness: gpts });
            if (process.env.FLUSH_FILE) { try { fs.appendFileSync(process.env.FLUSH_FILE, JSON.stringify({ type: sig, witness: gpts }) + '\n'); } catch (e) {} }
          } else {
            throw new Error('INTERNAL ERROR: candidate failed full catalog check: ' + JSON.stringify(gpts));
          }
        }
      }
    }
  }
  const now = Date.now();
  if (now - lastSave >= SAVE_INTERVAL_MS) { lastSave = now; saveState(false); }
}
saveState(true);
const report = {
  box: cat.box, target: T, budget_universe: U, y_budget_universe: Uy,
  catalog_quads: cat.quads.length, p_quads: [P[0].length, P[1].length],
  p_slice_mismatch: pMismatch, c_quads: Cq.length,
  arrangements_total: ST.yielded, arrangements_processed: ST.processed,
  pattern_pairs: ST.patternPairs, pair_checks: ST.pairChecks,
  xline_pruned: ST.xlinePruned, colpairs_pruned: ST.colPairsPruned,
  solutions_found: ST.solutionCount,
  solutions_by_type: ST.typeCount,
  witnesses: ST.solutions.filter(s => s.witness).slice(0, 5).map(s => s.witness),
  complete: true, resumed_chunks: resumed ? 1 : 0, wall_ms: Date.now() - t0,
  depends_on: [
    'K1755 budget theorem (row cap 3 + Sum2 disjoint in [1,2m-3])',
    'K1759 all-3-axis Sum2 lemma (y-column budget 2b-3, x-line rectangle <= 1)',
    'split classification theorem (P/C only, no 3+1)',
    'x-line rectangle lemma (two full x-lines form a cyclic rectangle)'
  ],
};
console.log(JSON.stringify(report, null, 1));
