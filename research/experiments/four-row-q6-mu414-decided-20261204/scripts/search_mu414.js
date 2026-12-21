// search_mu414.js — decide mu(4,14) for q=6 on the 4 x 14 board (generalized
// two-deficient-row search).
//
// Published inputs used (not re-proved here):
//   * four-row-q6-bounds-m10-m15-20261204 (per-A complete elimination, all
//     unknown_subsets=0 at m=14): every maximal safe configuration on 4x14 has
//     every row with >= 4 stones.  Hence Sigma <= 18 profiles are:
//       Sigma=16: (4,4,4,4)
//       Sigma=17: one row 5, three rows 4 (4 arrangements)
//       Sigma=18: two rows 5, two rows 4 (6 arrangements; (4,5,5,4) already
//                 excluded by K1669's m=14 run, re-run here for uniformity)
//   * E-characterization (L4, proved in four-row-q6-q7-mu-20261204):
//     S maximal safe <=> safe + every empty cell is row-blocked (its row has
//     exactly q-1 = 5 stones) or circle-blocked (a catalog circle through the
//     cell has exactly 5 stones).
//   * Upper bound mu(4,14) <= 19: published 19-stone witness
//     rows [0,1,2,3],[1,3,8,10,12],[3,5,6,8,10],[4,5,6,7,9].
//
// Method (generalization of the published mu415_twotarget.js):
//   fix two rows (the deficient pair of the profile), search the two free
//   rows to their exact target sizes:
//     (safety)  for every catalog circle c:  f[c] + a[c] <= 5
//               (f = fixed-row stones on c, a = free-row stones on c)
//     (block)   every empty cell of a fixed deficient row has a circle c
//               through it with f[c] + a[c] = 5  (DFS demands)
//     (auto)    full rows (5 stones) row-block their own empty cells
//     (complete) after filling the free rows to target sizes, every empty cell
//               of a free deficient row must have a circle c through it with
//               f[c] + a[c] = 5  (completion check at fill leaves)
//   A circle meets any two rows (two parallel lines) in <= 4 points, so
//   f[c] <= 4 and NEED[c] = 5 - f[c] >= 1 always; blockers of fixed-row demands
//   additionally need NEED[c] <= cntFree[c] (<= 4).
//
// The circle catalog generator is copied VERBATIM from the published
// q48_q6_exclusion.js lineage (same as mu415_twotarget.js), which reproduces
// the known circle census for m=6..16 (17,24,35,46,61,76,95,114,137,162,191).
//
// Modes:
//   node search_mu414.js calib
//   node search_mu414.js control10      -- m=10 (4,5,5,4) witness, fix rows
//                                           (0,1)=(4,full), free (2,3)=(5,4):
//                                           exercises DFS + fill + completion
//   node search_mu414.js control15      -- published m=15 19-stone witness,
//                                           fix rows (0,3)=(4,5), free (1,2)
//   node search_mu414.js sample <m> <sigma> <arr> [N]
//   node search_mu414.js run <m> <sigma> <arr> [iFrom] [iTo]
//     env: DUMP_SEARCHED=<file>  CAP_NODES=<big>  CAP_FILL=<int>
'use strict';

// ---------- circle generation (VERBATIM from published q48_q6_exclusion.js) ----------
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
    if (points.length >= 6) out.push({ mask, points });
  }
  return out;
}

// ---------- catalog for a (fixPair, freePair) split ----------
function buildCatalog(m, fixPair, freePair) {
  const circles = generateCircles(m);
  const NC = circles.length;
  const rFix = [new Int32Array(NC), new Int32Array(NC)]; // column masks per fixed row
  const ptsFree = new Array(NC);
  const cntFree = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    ptsFree[id] = [];
    for (const k of circles[id].points) {
      const y = (k / m) | 0, x = k % m;
      const fp = fixPair.indexOf(y);
      if (fp >= 0) rFix[fp][id] |= 1 << x;
      else ptsFree[id].push(freePair.indexOf(y) * m + x);
    }
    cntFree[id] = ptsFree[id].length;
  }
  const incFix = [Array.from({ length: m }, () => []), Array.from({ length: m }, () => [])];
  const incFree = Array.from({ length: 2 * m }, () => []);
  for (let id = 0; id < NC; id++) {
    for (let p = 0; p < 2; p++)
      for (let x = 0; x < m; x++)
        if (rFix[p][id] & (1 << x)) incFix[p][x].push(id);
    for (const t of ptsFree[id]) incFree[t].push(id);
  }
  return { circles, NC, rFix, ptsFree, cntFree, incFix, incFree, m, fixPair, freePair };
}

const POP15 = new Uint8Array(1 << 15);
for (let i = 1; i < (1 << 15); i++) POP15[i] = POP15[i >> 1] + (i & 1);
function pc15(x) { return POP15[x]; }

function subsetMasks(m, k) {
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, k, 0);
  return out;
}

// ---------- arrangements ----------
// fix: two fixed rows (both deficient, 4 stones each, in all arrangements)
// free: the two free rows; targets: exact stone counts of the free rows
// completion: indices (0/1) into `free` of free rows that are DEFICIENT
// (their empty cells are completion-checked at fill leaves; full free rows
// auto-block).
function arrangements(sigma) {
  if (sigma === 18) {
    return [[0, 3], [0, 1], [1, 2], [0, 2], [1, 3], [2, 3]].map(([a, b]) => {
      const free = [0, 1, 2, 3].filter(r => r !== a && r !== b);
      return { sigma, fix: [a, b], free, targets: [5, 5], completion: [] };
    });
  }
  if (sigma === 17) {
    return [
      { sigma, fix: [1, 2], free: [0, 3], targets: [5, 4], completion: [1] }, // (5,4,4,4)
      { sigma, fix: [0, 2], free: [1, 3], targets: [5, 4], completion: [1] }, // (4,5,4,4)
      { sigma, fix: [0, 1], free: [2, 3], targets: [5, 4], completion: [1] }, // (4,4,5,4)
      { sigma, fix: [0, 1], free: [2, 3], targets: [4, 5], completion: [0] }, // (4,4,4,5)
    ];
  }
  if (sigma === 16) {
    return [{ sigma, fix: [0, 1], free: [2, 3], targets: [4, 4], completion: [0, 1] }];
  }
  throw new Error('sigma must be 16, 17 or 18');
}

// ---------- per-pair search ----------
let NEED = null, aFree = null, rowCnt = null, placed = 0, failedSet = null;
let nodes = 0n, cap = 0n, aborted = false;
let CAT = null, TARGETS = null, COMPLETION = null;
let fillLeafs = 0, fillCap = 0, fillAborted = false, fillMax = 0, fillSum = 0;

function demandsOf(mFix) {
  const list = [];
  for (let p = 0; p < 2; p++) {
    if (pc15(mFix[p]) < 5)
      for (let x = 0; x < CAT.m; x++) if (!(mFix[p] & (1 << x))) list.push({ p, x });
  }
  return list;
}

function buildOptions(demands) {
  return demands.map(d => {
    const inc = CAT.incFix[d.p][d.x];
    const opts = [];
    for (const id of inc) {
      if (NEED[id] >= 1 && NEED[id] <= CAT.cntFree[id]) {
        const cells = CAT.ptsFree[id];
        const need = NEED[id];
        const n = cells.length;
        for (let bits = 0; bits < (1 << n); bits++) {
          if (POP15[bits] !== need) continue; // n <= 4
          const T = [];
          for (let i = 0; i < n; i++) if ((bits >> i) & 1) T.push(cells[i]);
          opts.push({ id, cells: T });
        }
      }
    }
    return opts;
  });
}

function satisfied(d) {
  const inc = CAT.incFix[d.p][d.x];
  for (const id of inc) if (aFree[id] === NEED[id] && NEED[id] >= 1) return true;
  return false;
}

function tryPlace(cells, addOut) {
  const delta = [0, 0];
  const toAdd = [];
  for (const t of cells) {
    if (!((placed >> t) & 1)) { toAdd.push(t); delta[(t / CAT.m) | 0]++; }
  }
  if (rowCnt[0] + delta[0] > TARGETS[0] || rowCnt[1] + delta[1] > TARGETS[1]) return false;
  for (const t of toAdd) {
    for (const id of CAT.incFree[t]) {
      let extra = 0;
      for (const v of toAdd) if (CAT.ptsFree[id].indexOf(v) >= 0) extra++;
      if (aFree[id] + extra > NEED[id]) return false;
    }
  }
  for (const t of toAdd) {
    placed |= (1 << t);
    rowCnt[(t / CAT.m) | 0]++;
    for (const id of CAT.incFree[t]) aFree[id]++;
    addOut.push(t);
  }
  return true;
}

function undo(addOut) {
  for (const t of addOut) {
    placed &= ~(1 << t);
    rowCnt[(t / CAT.m) | 0]--;
    for (const id of CAT.incFree[t]) aFree[id]--;
  }
}

function completionOK() {
  for (const p of COMPLETION) {
    for (let x = 0; x < CAT.m; x++) {
      const t = p * CAT.m + x;
      if ((placed >> t) & 1) continue;
      const inc = CAT.incFree[t];
      let ok = false;
      for (const id of inc) if (aFree[id] === NEED[id] && NEED[id] >= 1) { ok = true; break; }
      if (!ok) return false;
    }
  }
  return true;
}

function fillAll() {
  if (rowCnt[0] === TARGETS[0] && rowCnt[1] === TARGETS[1]) {
    fillLeafs++;
    if (fillLeafs > fillCap) { fillAborted = true; return false; }
    if (COMPLETION.length === 0) return true; // first complete filling = witness
    return completionOK();
  }
  let r = 0;
  if (rowCnt[0] === TARGETS[0]) r = 1;
  else if (rowCnt[1] === TARGETS[1]) r = 0;
  else r = (TARGETS[0] - rowCnt[0] <= TARGETS[1] - rowCnt[1]) ? 0 : 1;
  for (let x = 0; x < CAT.m; x++) {
    const t = r * CAT.m + x;
    if ((placed >> t) & 1) continue;
    const addOut = [];
    if (tryPlace([t], addOut)) {
      if (fillAll()) return true;
      undo(addOut);
      if (fillAborted) return false;
    }
  }
  return false;
}

function visit(demands, options) {
  if (failedSet.has(placed)) return false;
  if (++nodes > cap) { aborted = true; return false; }
  let best = -1, bestLen = Infinity, anyUnsat = false;
  for (let di = 0; di < demands.length; di++) {
    if (satisfied(demands[di])) continue;
    anyUnsat = true;
    if (options[di].length < bestLen) { bestLen = options[di].length; best = di; }
    if (bestLen === 0) break;
  }
  if (!anyUnsat) {
    if (fillAll()) return true;
    failedSet.add(placed);
    return false;
  }
  if (bestLen === 0) { failedSet.add(placed); return false; }
  for (const o of options[best]) {
    const addOut = [];
    if (tryPlace(o.cells, addOut)) {
      if (visit(demands, options)) return true;
      undo(addOut);
      if (aborted || fillAborted) return false;
    }
  }
  failedSet.add(placed);
  return false;
}

function searchPair(mFix, cat, targets, completion, capBig, fillCapBig) {
  CAT = cat; TARGETS = targets; COMPLETION = completion;
  cap = capBig; nodes = 0n; aborted = false; placed = 0;
  fillLeafs = 0; fillCap = fillCapBig; fillAborted = false; fillMax = 0; fillSum = 0;
  rowCnt = [0, 0];
  failedSet = new Set();
  const NC = cat.NC;
  NEED = new Int32Array(NC);
  aFree = new Int32Array(NC);
  let feasible = true;
  for (let id = 0; id < NC; id++) {
    const f = pc15(mFix[0] & cat.rFix[0][id]) + pc15(mFix[1] & cat.rFix[1][id]);
    NEED[id] = 5 - f;
    if (NEED[id] < 1) { feasible = false; break; } // f <= 4 always; defensive
  }
  if (!feasible) return { status: 'infeasible' };
  const demands = demandsOf(mFix);
  const options = buildOptions(demands);
  for (let di = 0; di < demands.length; di++) {
    if (options[di].length === 0) return { status: 'quickfail', demand: demands[di] };
  }
  if (visit(demands, options)) {
    const rows = [[], [], [], []];
    for (let x = 0; x < cat.m; x++) {
      if ((mFix[0] >> x) & 1) rows[cat.fixPair[0]].push(x);
      if ((mFix[1] >> x) & 1) rows[cat.fixPair[1]].push(x);
    }
    for (let t = 0; t < 2 * cat.m; t++) if ((placed >> t) & 1) rows[cat.freePair[(t / cat.m) | 0]].push(t % cat.m);
    for (const r of rows) r.sort((a, b) => a - b);
    return { status: 'witness', rows, nodes: Number(nodes), fillLeafs };
  }
  if (fillAborted) return { status: 'unknown', reason: 'fillcap', nodes: Number(nodes), fillLeafs };
  return { status: aborted ? 'unknown' : 'eliminated', nodes: Number(nodes), fillLeafs };
}

// ---------- modes ----------
const mode = process.argv[2] || 'calib';
const fs = require('fs');

if (mode === 'calib') {
  const expect = { 6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191 };
  let allOK = true;
  const out = [];
  for (let m = 6; m <= 16; m++) {
    const cat = buildCatalog(m, [0, 3], [1, 2]);
    const ok = cat.NC === expect[m];
    if (!ok) allOK = false;
    out.push({ m, circles: cat.NC, expect: expect[m], ok });
  }
  out.push({ calib: allOK ? 'PASS' : 'FAIL' });
  console.log(JSON.stringify(out));
  process.exit(allOK ? 0 : 1);
}

if (mode === 'control10') {
  // m=10 (4,5,5,4) 18-stone witness (K1669): fix rows (0,1) = (4 stones, full),
  // free rows (2,3) with targets (5,4): exercises demands on a deficient fixed
  // row, auto-block of a full fixed row, fill to (5,4) and the completion check
  // on free deficient row 3.
  const m = 10;
  const cat = buildCatalog(m, [0, 1], [2, 3]);
  const W = [[0, 1, 2, 3], [3, 5, 6, 7, 8], [0, 3, 5, 6, 8], [3, 5, 6, 9]];
  const mFix = [W[0].reduce((a, x) => a | (1 << x), 0), W[1].reduce((a, x) => a | (1 << x), 0)];
  // direct check of the witness's own free rows (safety + completion)
  const NEEDc = new Int32Array(cat.NC), ac = new Int32Array(cat.NC);
  for (let id = 0; id < cat.NC; id++) {
    const f = pc15(mFix[0] & cat.rFix[0][id]) + pc15(mFix[1] & cat.rFix[1][id]);
    NEEDc[id] = 5 - f;
    let s = 0;
    for (const t of cat.ptsFree[id]) if (W[cat.freePair[(t / m) | 0]].indexOf(t % m) >= 0) s++;
    ac[id] = s;
  }
  let safetyOK = true;
  for (let id = 0; id < cat.NC; id++) if (ac[id] > NEEDc[id]) { safetyOK = false; break; }
  // completion for free deficient row pos 1 (row 3, 4 stones)
  const comp = [];
  for (let x = 0; x < m; x++) {
    if (W[3].indexOf(x) >= 0) continue;
    const t = 1 * m + x;
    let ok = false;
    for (const id of cat.incFree[t]) if (ac[id] === NEEDc[id] && NEEDc[id] >= 1) { ok = true; break; }
    comp.push(ok);
  }
  const completionOKdirect = comp.every(b => b);
  const res = searchPair(mFix, cat, [5, 4], [1], 20000000n, 2000000);
  console.log(JSON.stringify({
    control: 'm10-witness-fix01-free23-targets(5,4)', circles: cat.NC,
    witness_own_free_rows_safety: safetyOK,
    witness_completion_row3: completionOKdirect, blocked: comp.filter(Boolean).length, of: comp.length,
    search: { status: res.status, nodes: res.nodes, fillLeafs: res.fillLeafs, rows: res.rows || null }
  }, null, 1));
  process.exit(res.status === 'witness' && safetyOK && completionOKdirect ? 0 : 1);
}

if (mode === 'control15') {
  // Published m=15 19-stone witness: rows [0,1,4,6],[4,5,8,9,11],[2,3,6,11,12],[3,4,5,9,10].
  // Fix rows (0,3) = (4,5): row 3 full -> demands only from row 0; free rows (1,2)
  // targets (5,5), no completion. The search must find a witness.
  const m = 15;
  const cat = buildCatalog(m, [0, 3], [1, 2]);
  const W = [[0, 1, 4, 6], [4, 5, 8, 9, 11], [2, 3, 6, 11, 12], [3, 4, 5, 9, 10]];
  const mFix = [W[0].reduce((a, x) => a | (1 << x), 0), W[3].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [5, 5], [], 20000000n, 2000000);
  console.log(JSON.stringify({
    control: 'm15-published-witness-fix03', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, rows: res.rows || null }
  }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'sample' || mode === 'run') {
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const arrIdx = parseInt(process.argv[5]);
  const arrs = arrangements(sigma);
  const arr = arrs[arrIdx];
  const capBig = BigInt(process.env.CAP_NODES || '20000000');
  const fillCapBig = parseInt(process.env.CAP_FILL || '2000000');
  const A = subsetMasks(m, 4);
  const cat = buildCatalog(m, arr.fix, arr.free);
  const t0 = Date.now();
  const isSample = mode === 'sample';
  const N = isSample ? parseInt(process.argv[6] || '5000') : null;
  let iFrom = 0, iTo = A.length;
  if (!isSample) {
    if (process.argv[6] !== undefined) iFrom = parseInt(process.argv[6]);
    if (process.argv[7] !== undefined) iTo = parseInt(process.argv[7]);
  }
  let pairs = 0, quickfail = 0, searched = 0, eliminated = 0, unknown = 0, witnesses = 0;
  const unknownList = [];
  let firstWitness = null;
  let maxNodes = 0, sumNodes = 0n, maxFill = 0, sumFill = 0n, reachedFill = 0;
  const hist = { '1-10': 0, '11-100': 0, '101-1000': 0, '1001-10000': 0, '10001-100000': 0, '100001-1e6': 0, '>1e6': 0 };
  const searchedPairs = [];
  const dumpTo = process.env.DUMP_SEARCHED || null;
  outer:
  for (let i = iFrom; i < iTo; i++) {
    for (let j = 0; j < A.length; j++) {
      if (isSample && pairs >= N) break outer;
      pairs++;
      const res = searchPair([A[i], A[j]], cat, arr.targets, arr.completion, capBig, fillCapBig);
      if (res.status === 'quickfail') { quickfail++; continue; }
      searched++;
      if (dumpTo) searchedPairs.push(i + ',' + j);
      const n = res.nodes || 0;
      sumNodes += BigInt(n); if (n > maxNodes) maxNodes = n;
      if (n <= 10) hist['1-10']++; else if (n <= 100) hist['11-100']++; else if (n <= 1000) hist['101-1000']++;
      else if (n <= 10000) hist['1001-10000']++; else if (n <= 100000) hist['10001-100000']++;
      else if (n <= 1000000) hist['100001-1e6']++; else hist['>1e6']++;
      if (res.fillLeafs !== undefined && res.fillLeafs > 0) { reachedFill++; sumFill += BigInt(res.fillLeafs); if (res.fillLeafs > maxFill) maxFill = res.fillLeafs; }
      if (res.status === 'witness') {
        witnesses++;
        firstWitness = { i, j, rows: res.rows, nodes: res.nodes, fillLeafs: res.fillLeafs };
        break outer;
      } else if (res.status === 'unknown') {
        unknown++;
        if (unknownList.length < 100) unknownList.push({ i, j, nodes: res.nodes, fillLeafs: res.fillLeafs, reason: res.reason || 'nodecap' });
      } else eliminated++;
    }
    if (((i & 63) === 63 || i === iTo - 1) && !isSample) {
      console.error(JSON.stringify({ progress: i + 1 - iFrom, of: iTo - iFrom, pairs, quickfail, searched, eliminated, unknown, witnesses, reachedFill, ms: Date.now() - t0 }));
    }
  }
  if (dumpTo) fs.writeFileSync(dumpTo, searchedPairs.join('\n') + (searchedPairs.length ? '\n' : ''));
  console.log(JSON.stringify({
    summary: 'generalized-two-deficient-row-search', mode, m, sigma, arrIdx,
    fix: arr.fix, free: arr.free, targets: arr.targets, completion: arr.completion,
    circles: cat.NC, subsets: A.length, iFrom, iTo, pairs, quickfail, searched,
    eliminated, unknown, witnesses, reachedFill, fill_stats: { max: maxFill, sum: Number(sumFill) },
    nodes_stats: { max: maxNodes, sum: Number(sumNodes), hist },
    first_witness: firstWitness, unknown_list: unknownList, ms: Date.now() - t0
  }, null, 1));
  process.exit(witnesses > 0 ? 0 : (unknown > 0 ? 4 : 3));
}
