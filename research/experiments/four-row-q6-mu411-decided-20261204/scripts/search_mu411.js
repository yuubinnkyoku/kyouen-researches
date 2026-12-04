// search_mu411.js — decide mu(4,11) for q=6 on the 4 x 11 board.
//
// Published inputs used (not re-proved here):
//   * four-row-q6-bounds-m10-m15-20261204 (per-A complete elimination, all
//     unknown_subsets=0 at m=11): every maximal safe configuration on 4x11 has
//     every row with >= 2 stones.  Row capacity <= 5 (6 collinear horizontal).
//     Hence Sigma <= 16 profiles have row sizes in {2,3,4,5} (same 221 as m=12):
//       Sigma= 8: (2,2,2,2)                       (1 perm)
//       Sigma= 9: {2,2,2,3}                       (4 perms)
//       Sigma=10: {2,2,2,4} (4), {2,2,3,3} (6)    (10 perms)
//       Sigma=11: {2,2,2,5} (4), {2,2,3,4} (12), {2,3,3,3} (4)   (20 perms)
//       Sigma=12: {2,2,3,5} (12), {2,2,4,4} (6), {2,3,3,4} (12), (3,3,3,3) (1)  (31 perms)
//       Sigma=13: {2,2,4,5} (12), {2,3,3,5} (12), {2,3,4,4} (12), {3,3,3,4} (4)  (40 perms)
//       Sigma=14: {2,2,5,5} (6), {2,3,4,5} (24), {2,4,4,4} (4), {3,3,3,5} (4), {3,3,4,4} (6)  (44 perms)
//       Sigma=15: {2,3,5,5} (12), {2,4,4,5} (12), {3,3,4,5} (12), {3,4,4,4} (4)  (40 perms)
//       Sigma=16: {2,4,5,5} (12), {3,3,5,5} (6), {3,4,4,5} (12), (4,4,4,4) (1)  (31 perms)
//     Total 221 perms.  Sigma=17 needs no exclusion: the published 17-stone
//     witness rows [0,1],[1,2,6,8,9],[1,3,4,6,7],[2,3,4,5,7] gives mu <= 17.
//   * E-characterization (L4, proved): maximal safe <=> safe + every empty cell
//     row-blocked (row has exactly 5 stones) or circle-blocked (a catalog
//     circle through the cell has exactly 5 stones).
//
// Arrangement per profile permutation: fix the TWO SMALLEST rows (ties by
// lower row index), search the two free rows to their profile sizes.
// Completeness: every configuration of that profile has some subset pair on
// the two fixed rows.  Demands: empty cells of fixed rows with < 5 stones.
// Completion check: empty cells of free rows with < 5 stones, at fill leaves.
//
// Circle generation VERBATIM from the published q48_q6_exclusion.js lineage.
// Derived from search_mu412.js (K1674, same 2-stone-row extension).
//
// Modes:
//   node search_mu411.js calib
//   node search_mu411.js control11   -- m=11 17-stone witness, fix rows (0,1)
//                                        = (2 stones, full): 2-stone fixed row
//   node search_mu411.js control11z  -- m=11 witness, fix rows (2,3)
//                                        = (full, full): zero demands, fill
//                                        (2,5) + completion on the 2-row
//   node search_mu411.js run <m> <sigma>   -- all perms of that Sigma
//     env: DUMP_SEARCHED=<prefix> CAP_NODES CAP_FILL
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
    if (points.length >= 6) out.push({ mask, points });
  }
  return out;
}

function buildCatalog(m, fixPair, freePair) {
  const circles = generateCircles(m);
  const NC = circles.length;
  const rFix = [new Int32Array(NC), new Int32Array(NC)];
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

const POP16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) POP16[i] = POP16[i >> 1] + (i & 1);
function pc(x) { return POP16[x]; }

function subsetMasks(m, k) {
  const out = [];
  const rec = (start, rem, cur) => {
    if (rem === 0) { out.push(cur); return; }
    for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x));
  };
  rec(0, k, 0);
  return out;
}

// all permutations of a multiset of 4 row sizes, deduplicated, deterministic order
function perms(multiset) {
  const out = [];
  const seen = new Set();
  const rec = (rem, cur) => {
    if (cur.length === 4) { const k = cur.join(','); if (!seen.has(k)) { seen.add(k); out.push(cur.slice()); } return; }
    for (let i = 0; i < rem.length; i++) {
      if (i > 0 && rem[i] === rem[i-1]) continue;
      cur.push(rem[i]);
      rec(rem.filter((_, j) => j !== i), cur);
      cur.pop();
    }
  };
  rec(multiset.slice().sort((a, b) => a - b), []);
  return out;
}

function sigmaMultisets(sigma) {
  const out = [];
  for (let a = 2; a <= 5; a++) for (let b = a; b <= 5; b++) for (let c = b; c <= 5; c++) for (let d = c; d <= 5; d++) {
    if (a + b + c + d === sigma) out.push([a, b, c, d]);
  }
  return out;
}

// arrangement for a profile permutation: fix the two smallest rows (ties -> lower index)
function arrangementOf(profile) {
  const order = profile.map((s, r) => ({ s, r })).sort((x, y) => x.s - y.s || x.r - y.r);
  const fixRows = [order[0].r, order[1].r];
  const freeRows = [order[2].r, order[3].r];
  // free pos order: keep row order for determinism
  freeRows.sort((x, y) => x - y);
  fixRows.sort((x, y) => x - y);
  const targets = [profile[freeRows[0]], profile[freeRows[1]]];
  const completion = [];
  for (let p = 0; p < 2; p++) if (targets[p] < 5) completion.push(p);
  return { profile, fix: fixRows, free: freeRows, targets, completion };
}

// ---------- search core (same contract as search_mu414.js) ----------
let NEED = null, aFree = null, rowCnt = null, placed = 0, failedSet = null;
let nodes = 0n, cap = 0n, aborted = false;
let CAT = null, TARGETS = null, COMPLETION = null;
let fillLeafs = 0, fillCap = 0, fillAborted = false;

function demandsOf(mFix) {
  const list = [];
  for (let p = 0; p < 2; p++) {
    if (pc(mFix[p]) < 5)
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
          if (POP16[bits] !== need) continue;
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
    if (COMPLETION.length === 0) return true;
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
  fillLeafs = 0; fillCap = fillCapBig; fillAborted = false;
  rowCnt = [0, 0];
  failedSet = new Set();
  const NC = cat.NC;
  NEED = new Int32Array(NC);
  aFree = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    const f = pc(mFix[0] & cat.rFix[0][id]) + pc(mFix[1] & cat.rFix[1][id]);
    NEED[id] = 5 - f;
    if (NEED[id] < 1) return { status: 'infeasible' };
  }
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

const mode = process.argv[2];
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

if (mode === 'control11') {
  // published m=11 17-stone witness, profile (2,5,5,5):
  // rows [0,1],[1,2,6,8,9],[1,3,4,6,7],[2,3,4,5,7]. Fix rows (0,1)=(2,full):
  // demands from the 2-stone row only; free rows (2,3) targets (5,5).
  const m = 11;
  const cat = buildCatalog(m, [0, 1], [2, 3]);
  const W = [[0,1],[1,2,6,8,9],[1,3,4,6,7],[2,3,4,5,7]];
  const mFix = [W[0].reduce((a, x) => a | (1 << x), 0), W[1].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [5, 5], [], 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'm11-witness-fix01-(2,full)', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'control11z') {
  // m=11 17-stone witness, profile (2,5,5,5): fix rows (2,3) = (full, full)
  // -> zero demands; free rows (0,1) targets (2,5), completion on the 2-row.
  const m = 11;
  const cat = buildCatalog(m, [2, 3], [0, 1]);
  const W = [[0,1],[1,2,6,8,9],[1,3,4,6,7],[2,3,4,5,7]];
  const mFix = [W[2].reduce((a, x) => a | (1 << x), 0), W[3].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [2, 5], [0], 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'm11-witness-fix23-(full,full)-targets(2,5)-completion2row', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, fillLeafs: res.fillLeafs, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'control10z') {
  // m=10 (4,5,5,4) witness: fix rows (1,2) = (full, full) -> ZERO demands;
  // free rows (0,3) targets (4,4), completion on both. Exercises fill +
  // completion with no DFS branching.
  const m = 10;
  const cat = buildCatalog(m, [1, 2], [0, 3]);
  const W = [[0, 1, 2, 3], [3, 5, 6, 7, 8], [0, 3, 5, 6, 8], [3, 5, 6, 9]];
  const mFix = [W[1].reduce((a, x) => a | (1 << x), 0), W[2].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [4, 4], [0, 1], 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'm10-witness-fix12-(full,full)-zero-demands', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, fillLeafs: res.fillLeafs, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'control6') {
  // m=6, profile (3,3,3,3): fix rows (0,1) with 3 stones, free (2,3) targets
  // (3,3), completion both. mu(4,6)=12 with 12 maximal configs at Sigma=12
  // (published histogram {12:12, 13:1372}); if any has profile (3,3,3,3) the
  // search must find a witness (exercises 3-stone fixed rows + target-3 fill
  // + completion).
  const m = 6;
  const arr = arrangementOf([3, 3, 3, 3]);
  const cat = buildCatalog(m, arr.fix, arr.free);
  const A = subsetMasks(m, 3);
  let witnesses = 0, first = null, quickfail = 0, searched = 0, eliminated = 0, unknown = 0;
  for (let i = 0; i < A.length; i++) for (let j = 0; j < A.length; j++) {
    const res = searchPair([A[i], A[j]], cat, arr.targets, arr.completion, 20000000n, 2000000);
    if (res.status === 'quickfail') { quickfail++; continue; }
    searched++;
    if (res.status === 'witness') { witnesses++; if (!first) first = res.rows; }
    else if (res.status === 'unknown') unknown++;
    else eliminated++;
  }
  console.log(JSON.stringify({ control: 'm6-profile-(3,3,3,3)', circles: cat.NC, pairs: A.length * A.length,
    quickfail, searched, eliminated, unknown, witnesses, first_witness: first }, null, 1));
  process.exit(witnesses > 0 ? 0 : 1);
}

if (mode === 'control12z') {
  // m=12 17-stone witness, profile (2,5,5,5): fix rows (2,3) = (full, full)
  // -> zero demands; free rows (0,1) targets (2,5), completion on the 2-row.
  const m = 12;
  const cat = buildCatalog(m, [2, 3], [0, 1]);
  const W = [[0,10],[0,3,4,7,10],[0,1,4,7,10],[1,2,3,6,9]];
  const mFix = [W[2].reduce((a, x) => a | (1 << x), 0), W[3].reduce((a, x) => a | (1 << x), 0)];
  const res = searchPair(mFix, cat, [2, 5], [0], 20000000n, 2000000);
  console.log(JSON.stringify({ control: 'm12-witness-fix23-(full,full)-targets(2,5)-completion2row', circles: cat.NC,
    search: { status: res.status, nodes: res.nodes, fillLeafs: res.fillLeafs, rows: res.rows || null } }, null, 1));
  process.exit(res.status === 'witness' ? 0 : 1);
}

if (mode === 'run') {
  const m = parseInt(process.argv[3]);
  const sigma = parseInt(process.argv[4]);
  const capBig = BigInt(process.env.CAP_NODES || '20000000');
  const fillCapBig = parseInt(process.env.CAP_FILL || '2000000');
  const dumpPrefix = process.env.DUMP_SEARCHED || null;
  const t0 = Date.now();
  const allPerms = [];
  for (const ms of sigmaMultisets(sigma)) for (const p of perms(ms)) allPerms.push(p);
  const out = [];
  let totalPairs = 0, totalQF = 0, totalSearched = 0, totalUnk = 0, totalWit = 0;
  for (let pi = 0; pi < allPerms.length; pi++) {
    const profile = allPerms[pi];
    const arr = arrangementOf(profile);
    const cat = buildCatalog(m, arr.fix, arr.free);
    const A0 = subsetMasks(m, profile[arr.fix[0]]);
    const A1 = subsetMasks(m, profile[arr.fix[1]]);
    let pairs = 0, quickfail = 0, searched = 0, eliminated = 0, unknown = 0, witnesses = 0;
    let maxNodes = 0, sumNodes = 0n, maxFill = 0, sumFill = 0n, reachedFill = 0;
    let firstWitness = null;
    const searchedPairs = [];
    outer:
    for (let i = 0; i < A0.length; i++) for (let j = 0; j < A1.length; j++) {
      pairs++;
      const res = searchPair([A0[i], A1[j]], cat, arr.targets, arr.completion, capBig, fillCapBig);
      if (res.status === 'quickfail') { quickfail++; continue; }
      searched++;
      if (dumpPrefix) searchedPairs.push(i + ',' + j);
      const n = res.nodes || 0;
      sumNodes += BigInt(n); if (n > maxNodes) maxNodes = n;
      if (res.fillLeafs > 0) { reachedFill++; sumFill += BigInt(res.fillLeafs); if (res.fillLeafs > maxFill) maxFill = res.fillLeafs; }
      if (res.status === 'witness') { witnesses++; firstWitness = { i, j, rows: res.rows }; break outer; }
      else if (res.status === 'unknown') unknown++;
      else eliminated++;
    }
    if (dumpPrefix) fs.writeFileSync(`${dumpPrefix}_p${pi}.csv`, searchedPairs.join('\n') + (searchedPairs.length ? '\n' : ''));
    out.push({ perm: pi, profile, fix: arr.fix, free: arr.free, targets: arr.targets, completion: arr.completion,
      fixSizes: [profile[arr.fix[0]], profile[arr.fix[1]]], pairs, quickfail, searched, eliminated, unknown,
      witnesses, reachedFill, fill_stats: { max: maxFill, sum: Number(sumFill) },
      nodes_stats: { max: maxNodes, sum: Number(sumNodes) }, first_witness: firstWitness });
    totalPairs += pairs; totalQF += quickfail; totalSearched += searched; totalUnk += unknown; totalWit += witnesses;
    console.error(JSON.stringify({ perm: pi, profile: profile.join(','), pairs, quickfail, searched, unknown, witnesses, ms: Date.now() - t0 }));
  }
  console.log(JSON.stringify({ summary: 'mu413-profile-sweep', m, sigma, perms: allPerms.length,
    total: { pairs: totalPairs, quickfail: totalQF, searched: totalSearched, unknown: totalUnk, witnesses: totalWit },
    arrangements: out, ms: Date.now() - t0 }, null, 1));
  process.exit(totalWit > 0 ? 0 : (totalUnk > 0 ? 4 : 3));
}
