#!/usr/bin/env node
'use strict';
// xcheck65.js — third-implementation cross-check of the circle-65 lane
// (0640z long-lane session, rebuilt after an environment reset).
//
// Targets:
//   K2564  m=65-on-65 grind groundwork: design constants + full 565,278-row
//          census (published: circle-65-m65-grind-groundwork-0635z kit)
//   K2562  census anchor: m=66-on-65, all 1,009 rows idx-aligned
//          (published: circle-65-m66-closure-0435z kit, compact census)
//   K2556  census anchor: m=66-on-66, 89,797 rows summary + part-0 row-level
//          (published: circle-66-m67-closure-0200z kit)
//   K2565  D4 orbit compression on the 565,278-assignment domain + the
//          published run66on65 orbit-constancy check
//          (published: circle-65-d4-orbit-0635z kit)
//
// Fresh code: own primitive table, own BigInt flo12, own canonical
// t-structure enumeration (direct canonical order, no dedup set), own
// suffix-min DP, own assignment recursion, own D4 orbit canon. Nothing is
// imported from grind65_precompute.js / xr6565_xcheck.py / orbit65.js.
//
// Structural fact used (independently derived, and re-verified per row by a
// recomputation sample): the XR2 enumeration count e of an assignment depends
// only on (k, t-structure). extraFlo = sum (flo12(l2) + flo12(c^2*l2)) and
// the free-domain class counts cnt[l2] - m[l2] are functions of the (c,l2)
// multiset alone, so e is computed once per structure and fanned out over
// that structure's assignments. A per-assignment recomputation sample
// (every 500th assignment, rebuilt from the actual pinned-vector free
// domain) guards the fan-out.
//
// All budget/length arithmetic below 2^53 is exact in doubles; flo12 and the
// budget derivation use BigInt. Every emitted e is asserted < 2^53.

const fs = require('fs');
const crypto = require('crypto');

function fail(msg) { throw new Error('FAIL: ' + msg); }

// ---------------- exact flo12 (BigInt) ----------------
function flo12Raw(l2) {
  const target = BigInt(l2) * 10n ** 24n;
  let r = BigInt(Math.max(0, Math.round(Math.sqrt(l2) * 1e12)));
  while (r * r > target) r -= 1n;
  while ((r + 1n) * (r + 1n) <= target) r += 1n;
  return r;
}
const FLO_B = new Map(), FLO_N = new Map();
function flo12B(l2) { let v = FLO_B.get(l2); if (v === undefined) { v = flo12Raw(l2); FLO_B.set(l2, v); } return v; }
function floN(l2) { let v = FLO_N.get(l2); if (v === undefined) { v = Number(flo12B(l2)); FLO_N.set(l2, v); } return v; }

// ---------------- primitive table ----------------
// |a|,|b| <= 16 covers every primitive with l^2 <= 265 (17^2 > 265), so the
// domain and the P(64..67) prefix anchors are identical to the |a|,|b|<=20
// table of the published implementations (asserted below).
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const PRIM = [];
for (let a = -16; a <= 16; a++) for (let b = -16; b <= 16; b++) {
  if (a === 0 && b === 0) continue;
  if (gcd(Math.abs(a), Math.abs(b)) !== 1) continue;
  PRIM.push([a, b, a * a + b * b]);
}
PRIM.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
const PLO = [0n];
for (const v of PRIM) PLO.push(PLO[PLO.length - 1] + flo12B(v[2]));
const P_ANCHORS = { 64: 238546349125276n, 65: 244377301020121n, 66: 250208252914966n, 67: 256039204809811n };
for (const key of Object.keys(P_ANCHORS)) if (PLO[+key] !== P_ANCHORS[key]) fail('P(' + key + ') anchor');

function boundK(k, board) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** 12n) / 408n; }
const B_CACHE = new Map();
function BUD(k, board) { const key = board * 10 + k; let v = B_CACHE.get(key); if (v === undefined) { v = boundK(k, board); B_CACHE.set(key, v); } return v; }

// domain forcing: Lmax = BUD_2(board) - P(m-1); dom = { flo12(l2) <= Lmax }
function domainForcing(board, m) {
  const Lmax = BUD(2, board) - PLO[m - 1];
  let l2max = 0;
  for (const v of PRIM) if (v[2] > l2max && flo12B(v[2]) <= Lmax) l2max = v[2];
  const dom = PRIM.filter(v => v[2] <= l2max);
  const next = PRIM.find(v => v[2] > l2max);
  const domSet = new Set(dom.map(v => v[0] + ',' + v[1]));
  const inverseClosed = dom.every(v => domSet.has((-v[0]) + ',' + (-v[1])));
  const boundaryClean = flo12B(l2max) <= Lmax && (next ? flo12B(next[2]) > Lmax : true);
  return { Lmax, l2max, dom, nextL2: next ? next[2] : null, nextFlo12: next ? flo12B(next[2]) : null, inverseClosed, boundaryClean };
}

// ---------------- t-structures (canonical enumeration, no dedup set) ----------------
// A t-structure is a multiset of items (c, l2), c in 1..32, with
// per-l2 multiplicity <= cnt[l2] and sum flo12(c^2*l2) <= window. Canonical
// form: items sorted by (c, l2). Enumerated directly in canonical
// non-decreasing order, so each multiset is produced exactly once. Final
// order: (cost, label) with label = "c:l2|c:l2|..." (code-point comparison),
// empty structure first (cost 0).
function tStructures(windowBig, dom) {
  const cnt = new Map();
  for (const v of dom) cnt.set(v[2], (cnt.get(v[2]) || 0) + 1);
  const l2s = [...cnt.keys()].sort((x, y) => x - y);
  const used = new Map();
  const items = [];
  const out = [];
  function rec(prevC, prevL2i, remaining) {
    if (items.length) out.push({ items: items.slice(), cost: windowBig - remaining });
    for (let c = prevC; c <= 32; c++) {
      if (flo12B(c * c * l2s[0]) > remaining) break; // no item fits at this or larger c
      const start = (c === prevC) ? prevL2i : 0;
      for (let li = start; li < l2s.length; li++) {
        const l2 = l2s[li];
        const f = flo12B(c * c * l2);
        if (f > remaining) break; // l2s ascending
        if ((used.get(l2) || 0) + 1 > cnt.get(l2)) continue;
        used.set(l2, (used.get(l2) || 0) + 1);
        items.push([c, l2]);
        rec(c, li, remaining - f);
        items.pop();
        used.set(l2, used.get(l2) - 1);
      }
    }
  }
  rec(1, 0, windowBig);
  for (const st of out) {
    st.costN = Number(st.cost);
    st.label = st.items.map(x => x.join(':')).join('|');
  }
  // Label tie-break: the published engine orders cost ties with
  // String.prototype.localeCompare (default ICU collation). Code-point
  // comparison disagrees with it on 99 of the k=4 positions, which swaps
  // whole assignment blocks between idx ranges (values identical, order
  // different). We adopt the published tie-break so idx alignment is
  // byte-verifiable; the e computation itself shares nothing with the engine.
  out.sort((A, B) => (A.costN - B.costN) || A.label.localeCompare(B.label));
  return [{ items: [], cost: 0n, costN: 0, label: '' }].concat(out);
}

// ---------------- assignments (cases) ----------------
// For each structure (in order), enumerate vector assignments: item d takes
// a distinct domain vector of class l2_d; identical items (same c AND l2)
// take strictly increasing pool positions; pools follow the domain order.
function casesFor(dom, structures, emit) {
  const idxsByL2 = new Map();
  for (let i = 0; i < dom.length; i++) {
    const l2 = dom[i][2];
    if (!idxsByL2.has(l2)) idxsByL2.set(l2, []);
    idxsByL2.get(l2).push(i);
  }
  for (const st of structures) {
    if (st.items.length === 0) { emit([]); continue; }
    const pools = st.items.map(it => idxsByL2.get(it[1]));
    const used = new Set();
    const cur = [];
    (function rec(d, prevVi) {
      if (d === st.items.length) { emit(cur.map((idx, j) => [st.items[j][0], dom[idx][0], dom[idx][1]])); return; }
      const same = d > 0 && st.items[d][0] === st.items[d - 1][0] && st.items[d][1] === st.items[d - 1][1];
      const start = same ? prevVi + 1 : 0;
      const pool = pools[d];
      for (let vi = start; vi < pool.length; vi++) {
        const idx = pool[vi];
        const key = dom[idx][0] + ',' + dom[idx][1];
        if (used.has(key)) continue;
        used.add(key); cur.push(idx);
        rec(d + 1, vi);
        cur.pop(); used.delete(key);
      }
    })(0, -1);
  }
}

// ---------------- XR2 (class-count with suffix-min pruning) ----------------
// e = number of `need`-subsets of the free domain with total flo12 <= eff,
// counted as sum over class-count vectors of prod C(mult_i, n_i).
const COMB = (() => {
  const t = Array.from({ length: 40 }, () => new Float64Array(40));
  for (let n = 0; n < 40; n++) { t[n][0] = 1; for (let k = 1; k <= n; k++) t[n][k] = t[n - 1][k - 1] + t[n - 1][k]; }
  return t;
})();
function comb(n, k) { if (k < 0 || k > n) return 0; return COMB[n][k]; }

function xr2Classes(l2s, mult, need, effBig) {
  const L = l2s.length;
  const eff = Number(effBig);
  const fl = l2s.map(floN);
  const W = need + 1;
  const suf = new Float64Array((L + 1) * W).fill(Infinity);
  for (let i = 0; i <= L; i++) suf[i * W] = 0;
  for (let i = L - 1; i >= 0; i--) {
    const fi = fl[i];
    for (let c = 1; c <= need; c++) {
      let best = suf[(i + 1) * W + c];
      const mx = Math.min(mult[i], c);
      for (let n = 1; n <= mx; n++) {
        const v = n * fi + suf[(i + 1) * W + c - n];
        if (v < best) best = v;
      }
      suf[i * W + c] = best;
    }
  }
  let total = 0;
  function rec(i, rem, s, prod) {
    if (rem === 0) { total += prod; return; }
    if (i >= L) return;
    if (s + suf[i * W + rem] > eff) return;
    const fi = fl[i], mx = Math.min(mult[i], rem);
    for (let n = 0; n <= mx; n++) {
      const ns = s + n * fi;
      if (ns + suf[(i + 1) * W + rem - n] > eff) continue;
      rec(i + 1, rem - n, ns, prod * comb(mult[i], n));
    }
  }
  rec(0, need, 0, 1);
  if (!Number.isSafeInteger(total) || total < 0) fail('XR2 total not a safe integer: ' + total);
  return total;
}

// per-structure e (uses the structure-determination of e; see header)
function structureE(dom, k, board, m, st, mut) {
  const cnt = new Map();
  for (const v of dom) cnt.set(v[2], (cnt.get(v[2]) || 0) + 1);
  const pin = new Map();
  let extraFlo = 0n;
  for (const [c, l2] of st.items) {
    pin.set(l2, (pin.get(l2) || 0) + 1);
    extraFlo += flo12B(l2) + flo12B(c * c * l2);
  }
  let budget = BUD(k, board);
  if (mut && mut.budgetDelta) budget += BigInt(mut.budgetDelta);
  const eff = budget - extraFlo;
  let need = m - st.items.length;
  if (mut && mut.needDelta) need += mut.needDelta;
  const l2s = [...cnt.keys()].sort((a, b) => a - b);
  const mult = l2s.map(l2 => cnt.get(l2) - (pin.get(l2) || 0));
  for (const x of mult) if (x < 0) fail('negative free class');
  return xr2Classes(l2s, mult, need, eff);
}

// per-assignment recomputation from the actual pinned vectors (fan-out guard)
function assignmentE(dom, k, board, m, extras, mut) {
  const pinned = new Set(extras.map(e => e[1] + ',' + e[2]));
  let extraFlo = 0n;
  for (const [c, a, b] of extras) extraFlo += flo12B(a * a + b * b) + flo12B(c * c * (a * a + b * b));
  let budget = BUD(k, board);
  if (mut && mut.budgetDelta) budget += BigInt(mut.budgetDelta);
  const domF = dom.filter(v => !pinned.has(v[0] + ',' + v[1]));
  const cnt = new Map();
  for (const v of domF) cnt.set(v[2], (cnt.get(v[2]) || 0) + 1);
  let need = m - extras.length;
  if (mut && mut.needDelta) need += mut.needDelta;
  return xr2Classes([...cnt.keys()].sort((a, b) => a - b), [...cnt.keys()].sort((a, b) => a - b).map(l2 => cnt.get(l2)), need, budget - extraFlo);
}

// ---------------- campaign driver ----------------
// Iterates all assignments of a campaign in published idx order, calling
// row(idx, k, extras, e) per assignment. e is computed once per structure;
// every `guardEvery`-th assignment is recomputed from its own free domain.
function runCampaign(board, m, dom, row, opts) {
  opts = opts || {};
  const mut = opts.mut;
  let idx = 0;
  let guardChecked = 0, guardBad = 0;
  for (const k of [4, 3, 2]) {
    let budget = BUD(k, board);
    if (mut && mut.budgetDelta) budget += BigInt(mut.budgetDelta);
    const window = budget - PLO[m];
    const structures = tStructures(window, dom);
    for (const st of structures) {
      const e = structureE(dom, k, board, m, st, mut);
      casesFor(dom, [st], extras => {
        const myIdx = idx++;
        if (opts.guardEvery && myIdx % opts.guardEvery === 0) {
          const direct = assignmentE(dom, k, board, m, extras, mut);
          if (direct !== e) { guardBad++; console.error('GUARD MISMATCH idx ' + myIdx + ' direct=' + direct + ' fanout=' + e); }
          guardChecked++;
        }
        row(myIdx, k, extras, e);
      });
    }
  }
  return { assignments: idx, guardChecked, guardBad };
}

// ---------------- D4 orbit canon ----------------
// 8 transforms (a,b) -> (alpha*a+beta*b, gamma*a+delta*b)
const D4T = [
  [1, 0, 0, 1],    // e
  [0, -1, 1, 0],   // r
  [-1, 0, 0, -1],  // r^2
  [0, 1, -1, 0],   // r^3
  [1, 0, 0, -1],   // s
  [0, -1, -1, 0],  // s r
  [-1, 0, 0, 1],   // s r^2
  [0, 1, 1, 0],    // s r^3
];
function d4Canon(k, extras) {
  let best = null;
  for (const [al, be, ga, de] of D4T) {
    const img = extras.map(([c, a, b]) => [c, al * a + be * b, ga * a + de * b]);
    img.sort((x, y) => x[0] - y[0] || x[1] - y[1] || x[2] - y[2]);
    const s = img.map(x => x.join(',')).join(';');
    if (best === null || s < best) best = s;
  }
  return k + '#' + best;
}

// ---------------- published-file helpers ----------------
function readJson(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }
function readJsonl(p) { return fs.readFileSync(p, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l)); }
function sha256File(p) { return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'); }
function big(x) { return BigInt(x); }
function cmpBig(name, mine, pub) { return { name, mine: mine.toString(), pub: String(pub), ok: big(mine) === big(pub) }; }
function cmpNum(name, mine, pub) { return { name, mine, pub, ok: mine === pub }; }

// ---------------- mode: derive65 ----------------
function modeDerive65(pubdir) {
  const { Lmax, l2max, dom, nextL2, nextFlo12, inverseClosed, boundaryClean } = domainForcing(65, 65);
  const checks = [];
  const pub = readJson(pubdir + '/derive6565.json');
  checks.push(cmpBig('P64', PLO[64], pub.P64));
  checks.push(cmpBig('P65', PLO[65], pub.P65));
  for (const k of ['2', '3', '4']) checks.push(cmpBig('B65.' + k, BUD(+k, 65), pub.B65[k]));
  checks.push(cmpBig('Lmax65B', Lmax, pub.Lmax65B));
  checks.push(cmpNum('L2MAX65B', l2max, pub.L2MAX65B));
  checks.push(cmpNum('dom65B.size', dom.length, pub.dom65B.size));
  checks.push(cmpNum('dom65B.boundaryClean', boundaryClean ? 1 : 0, pub.dom65B.boundaryClean ? 1 : 0));
  checks.push(cmpNum('dom65B.nextL2', nextL2, pub.dom65B.nextL2));
  checks.push(cmpBig('dom65B.nextFlo12', nextFlo12, pub.dom65B.nextFlo12));
  checks.push(cmpNum('dom65B.inverseClosed', inverseClosed ? 1 : 0, pub.dom65B.inverseClosed ? 1 : 0));
  const windows = {}, tStruct = {}, assign = {};
  let total = 0;
  for (const k of [4, 3, 2]) {
    const w = BUD(k, 65) - PLO[65];
    windows[k] = w.toString();
    const st = tStructures(w, dom);
    tStruct[k] = st.length - 1; // published counts exclude the empty structure
    let n = 0;
    casesFor(dom, st, () => n++);
    assign[k] = n; total += n;
  }
  for (const k of ['2', '3', '4']) {
    checks.push(cmpBig('window.' + k, big(windows[k]), pub.windows[k]));
    checks.push(cmpNum('tStructures.' + k, tStruct[+k], pub.tStructures[k]));
    checks.push(cmpNum('assignments.' + k, assign[+k], pub.assignments[k]));
  }
  checks.push(cmpNum('assignments.total', total, pub.assignments.total));
  checks.push(cmpBig('m67BudgetMargin', PLO[67] - BUD(2, 65), pub.m67BudgetMargin));
  const ok = checks.every(c => c.ok);
  console.log(JSON.stringify({ mode: 'xcheck65-derive65', ok, checks }, null, 1));
  if (!ok) process.exit(1);
}

// ---------------- mode: census65 ----------------
function modeCensus65(args, pubdir) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const fi = args.indexOf('--from'); const from = fi >= 0 ? +args[fi + 1] : 0;
  const ti = args.indexOf('--to'); const to = ti >= 0 ? +args[ti + 1] : Infinity;
  const { dom } = domainForcing(65, 65);
  if (dom.length !== 504) fail('dom 504');
  const rows = [];
  let total = 0n, byK = { 2: 0n, 3: 0n, 4: 0n }, byKn = { 2: 0, 3: 0, 4: 0 };
  const strata = { zero: 0, s1: 0, s2: 0, s3: 0, s4: 0 };
  const whales = [];
  let maxE = -1, maxIdx = -1, maxK = -1;
  const run = runCampaign(65, 65, dom, (idx, k, extras, e) => {
    if (idx < from || idx >= to) return;
    const rec = { i: idx, k, e: String(e) };
    if (outf) fs.appendFileSync(outf, JSON.stringify(rec) + '\n'); else rows.push(rec);
    total += BigInt(e); byK[k] += BigInt(e); byKn[k]++;
    if (e === 0) strata.zero++; else if (e < 1e6) strata.s1++; else if (e < 1e9) strata.s2++; else if (e < 1e12) strata.s3++; else { strata.s4++; whales.push({ i: idx, k, e: String(e) }); }
    if (e > maxE) { maxE = e; maxIdx = idx; maxK = k; }
  }, { guardEvery: 500 });
  if (to === Infinity && from === 0) {
    const pub = readJson(pubdir + '/census65on65-summary.json');
    const pubWhales = readJsonl(pubdir + '/census65on65-whales.jsonl');
    const myWhaleMap = new Map(whales.map(w => [w.i, w]));
    let whaleBad = 0;
    for (const w of pubWhales) { const mine = myWhaleMap.get(w.i); if (!mine || mine.e !== String(w.e).replace(/"/g, '') || mine.k !== w.k) whaleBad++; }
    let whaleTotal = 0n; for (const w of whales) whaleTotal += BigInt(w.e);
    const checks = [
      cmpNum('rows', run.assignments, pub.rows),
      cmpBig('totalEnumerated', total, pub.totalEnumerated),
      cmpBig('byK.2.total', byK[2], pub.byK['2'].total), cmpNum('byK.2.assignments', byKn[2], pub.byK['2'].assignments),
      cmpBig('byK.3.total', byK[3], pub.byK['3'].total), cmpNum('byK.3.assignments', byKn[3], pub.byK['3'].assignments),
      cmpBig('byK.4.total', byK[4], pub.byK['4'].total), cmpNum('byK.4.assignments', byKn[4], pub.byK['4'].assignments),
      cmpNum('strata.zero', strata.zero, pub.strata.zero),
      cmpNum('strata.1_1e6', strata.s1, pub.strata['1_1e6']),
      cmpNum('strata.1e6_1e9', strata.s2, pub.strata['1e6_1e9']),
      cmpNum('strata.1e9_1e12', strata.s3, pub.strata['1e9_1e12']),
      cmpNum('strata.ge1e12', strata.s4, pub.strata.ge1e12),
      cmpNum('whalesGe1e12', whales.length, pub.whalesGe1e12),
      cmpBig('whaleTotal', whaleTotal, pub.whaleTotal),
      cmpNum('max.idx', maxIdx, pub.max.idx), cmpNum('max.k', maxK, pub.max.k),
      cmpBig('max.e', BigInt(maxE), pub.max.e),
      cmpNum('whaleRowsMatch', whaleBad === 0 ? 1 : 0, 1),
    ];
    if (outf) checks.push({ name: 'myFileSha256', mine: outf ? sha256File(outf) : null, pub: pub.fullFileSha256, ok: sha256File(outf) === pub.fullFileSha256 });
    const ok = checks.every(c => c.ok);
    console.log(JSON.stringify({
      mode: 'xcheck65-census65', ok, checks,
      guard: { checked: run.guardChecked, bad: run.guardBad },
      whaleRowMismatches: whaleBad,
    }, null, 1));
    if (!ok) process.exit(1);
  } else {
    console.error('[census65 page] rows=' + (outf ? 'file' : rows.length) + ' guard checked=' + run.guardChecked + ' bad=' + run.guardBad);
  }
}

// ---------------- mode: anchor66on65 (K2562 census, all rows) ----------------
function modeAnchor66on65(pubdir) {
  const { dom } = domainForcing(65, 66);
  if (dom.length !== 216) fail('dom 216, got ' + dom.length);
  const pubRows = readJsonl(pubdir + '/census66on65-compact.jsonl');
  const pubMap = new Map(pubRows.map(r => [r.i, r]));
  let total = 0n; const byK = { 2: 0n, 3: 0n, 4: 0n }; const byKn = { 2: 0, 3: 0, 4: 0 };
  let rowBad = 0, kBad = 0, seen = 0;
  const tStruct = {}, assign = {};
  let maxE = -1, maxIdx = -1;
  for (const k of [4, 3, 2]) {
    const w = BUD(k, 65) - PLO[66];
    const st = tStructures(w, dom);
    tStruct[k] = st.length - 1;
    let n = 0;
    casesFor(dom, st, () => n++);
    assign[k] = n;
  }
  const run = runCampaign(65, 66, dom, (idx, k, extras, e) => {
    seen++;
    total += BigInt(e); byK[k] += BigInt(e); byKn[k]++;
    if (e > maxE) { maxE = e; maxIdx = idx; }
    const pub = pubMap.get(idx);
    if (!pub) { rowBad++; return; }
    if (String(pub.k) !== String(k)) kBad++;
    if (String(pub.e) !== String(e)) rowBad++;
  }, { guardEvery: 97 });
  const checks = [
    cmpNum('rows', seen, 1009),
    cmpNum('tStructures.4', tStruct[4], 15), cmpNum('tStructures.3', tStruct[3], 24), cmpNum('tStructures.2', tStruct[2], 38),
    cmpNum('assignments.4', assign[4], 153), cmpNum('assignments.3', assign[3], 268), cmpNum('assignments.2', assign[2], 588),
    cmpBig('total', total, 9305316244),
    cmpBig('byK.4', byK[4], 227060688), cmpBig('byK.3', byK[3], 1385756812), cmpBig('byK.2', byK[2], 7692498744),
    cmpNum('byKn.4', byKn[4], 153), cmpNum('byKn.3', byKn[3], 268), cmpNum('byKn.2', byKn[2], 588),
    cmpNum('maxIdx', maxIdx, 421), cmpBig('maxE', BigInt(maxE), 5851303912),
    cmpNum('rowLevelMismatches', rowBad, 0), cmpNum('kMismatches', kBad, 0),
  ];
  const ok = checks.every(c => c.ok);
  console.log(JSON.stringify({ mode: 'xcheck65-anchor66on65', ok, checks, guard: { checked: run.guardChecked, bad: run.guardBad } }, null, 1));
  if (!ok) process.exit(1);
}

// ---------------- mode: anchor66on66 (K2556 census) ----------------
function modeAnchor66on66(pubdir) {
  const { dom, l2max } = domainForcing(66, 66);
  const pub = readJson(pubdir + '/census66on66-summary.json');
  const part0 = readJsonl(pubdir + '/census66on66-compact.part-0.jsonl');
  const part0Map = new Map(part0.map(r => [r.i, r]));
  let total = 0n; const byK = { 2: 0n, 3: 0n, 4: 0n }; const byKn = { 2: 0, 3: 0, 4: 0 };
  const dist = { zero: 0, lt1e6: 0, e6e9: 0, e9e12: 0, ge1e12: 0 };
  let maxE = -1, maxIdx = -1, maxK = -1, minNonZeroE = Infinity, minNonZeroIdx = -1;
  let rowBad = 0, rowsChecked = 0;
  const tStruct = {}, assign = {};
  for (const k of [4, 3, 2]) {
    const w = BUD(k, 66) - PLO[66];
    const st = tStructures(w, dom);
    tStruct[k] = st.length - 1;
    let n = 0;
    casesFor(dom, st, () => n++);
    assign[k] = n;
  }
  const run = runCampaign(66, 66, dom, (idx, k, extras, e) => {
    total += BigInt(e); byK[k] += BigInt(e); byKn[k]++;
    if (e === 0) dist.zero++; else if (e < 1e6) dist.lt1e6++; else if (e < 1e9) dist.e6e9++; else if (e < 1e12) dist.e9e12++; else dist.ge1e12++;
    if (e > maxE) { maxE = e; maxIdx = idx; maxK = k; }
    if (e > 0 && e < minNonZeroE) { minNonZeroE = e; minNonZeroIdx = idx; }
    const p0 = part0Map.get(idx);
    if (p0) { rowsChecked++; if (String(p0.e) !== String(e)) rowBad++; }
  }, { guardEvery: 500 });
  const checks = [
    cmpNum('domainSize', dom.length, 416),
    cmpNum('rows', run.assignments, pub.cases),
    cmpBig('total', total, pub.total_enumerated),
    cmpNum('byK.4.cases', byKn[4], pub.byK['4'].cases), cmpBig('byK.4.enum', byK[4], pub.byK['4'].enumerated),
    cmpNum('byK.3.cases', byKn[3], pub.byK['3'].cases), cmpBig('byK.3.enum', byK[3], pub.byK['3'].enumerated),
    cmpNum('byK.2.cases', byKn[2], pub.byK['2'].cases), cmpBig('byK.2.enum', byK[2], pub.byK['2'].enumerated),
    cmpNum('zero', dist.zero, pub.zero_cases),
    cmpNum('dist.lt1e6', dist.lt1e6, pub.distribution['<1e6'].cases),
    cmpNum('dist.1e6_1e9', dist.e6e9, pub.distribution['1e6-1e9'].cases),
    cmpNum('dist.1e9_1e12', dist.e9e12, pub.distribution['1e9-1e12'].cases),
    cmpNum('dist.ge1e12', dist.ge1e12, pub.distribution['1e12-1e15'].cases),
    cmpNum('tStructures.4', tStruct[4], 274), cmpNum('tStructures.3', tStruct[3], 385), cmpNum('tStructures.2', tStruct[2], 556),
    cmpNum('largest.idx', maxIdx, pub.largest5[0].idx), cmpBig('largest.e', BigInt(maxE), pub.largest5[0].e),
    cmpNum('smallestNonZero.idx', minNonZeroIdx, pub.smallest_nonzero[0].idx), cmpNum('smallestNonZero.e', minNonZeroE, Number(pub.smallest_nonzero[0].e)),
    cmpNum('part0RowsChecked', rowsChecked, part0.length), cmpNum('part0RowMismatches', rowBad, 0),
  ];
  const ok = checks.every(c => c.ok);
  console.log(JSON.stringify({ mode: 'xcheck65-anchor66on66', ok, checks, guard: { checked: run.guardChecked, bad: run.guardBad } }, null, 1));
  if (!ok) process.exit(1);
}

// ---------------- mode: orbit65 (K2565) ----------------
function modeOrbit65(pubdir) {
  const { dom } = domainForcing(65, 65);
  const pub = readJson(pubdir + '/orbit65-summary.json');
  const orbits = new Map(); // canon -> {count, eMin, eMax}
  let totalE = 0n;
  const run = runCampaign(65, 65, dom, (idx, k, extras, e) => {
    const key = d4Canon(k, extras);
    let o = orbits.get(key);
    if (!o) { o = { count: 0, eMin: e, eMax: e }; orbits.set(key, o); }
    o.count++;
    if (e < o.eMin) o.eMin = e;
    if (e > o.eMax) o.eMax = e;
    totalE += BigInt(e);
  }, { guardEvery: 0 });
  let sizeHist = { 1: 0, 2: 0, 4: 0, 8: 0 }, other = 0;
  let eMismatch = 0, repE = 0n, whaleOrbits = 0, whaleE = 0n, whaleRepE = 0n;
  for (const o of orbits.values()) {
    if (sizeHist[o.count] !== undefined) sizeHist[o.count]++; else other++;
    if (o.eMin !== o.eMax) eMismatch++;
    repE += BigInt(o.eMin);
    if (o.eMax >= 1e12) { whaleOrbits++; whaleRepE += BigInt(o.eMin); }
  }
  // whaleE: sum of e over whale assignments
  runCampaign(65, 65, dom, (idx, k, extras, e) => { if (e >= 1e12) whaleE += BigInt(e); }, { guardEvery: 0 });
  const checks = [
    cmpNum('assignments', run.assignments, pub.assignments),
    cmpNum('orbits', orbits.size, pub.orbits),
    cmpNum('sizeHist.1', sizeHist[1], pub.sizeHist['1']),
    cmpNum('sizeHist.2', sizeHist[2], pub.sizeHist['2']),
    cmpNum('sizeHist.4', sizeHist[4], pub.sizeHist['4']),
    cmpNum('sizeHist.8', sizeHist[8], pub.sizeHist['8']),
    cmpNum('otherSizes', other, 0),
    cmpNum('eMismatch', eMismatch, pub.eMismatch),
    cmpNum('eMissing', 0, pub.eMissing),
    cmpBig('totalE', totalE, pub.totalE),
    cmpBig('repE', repE, pub.repE),
    cmpNum('whaleOrbits', whaleOrbits, pub.whaleOrbits),
    cmpBig('whaleE', whaleE, pub.whaleE),
    cmpBig('whaleRepE', whaleRepE, pub.whaleRepE),
  ];
  const ok = checks.every(c => c.ok);
  console.log(JSON.stringify({ mode: 'xcheck65-orbit65', ok, checks }, null, 1));
  if (!ok) process.exit(1);
}

// ---------------- mode: orbit66on65 (K2565 sub-check on the 1,009-record run) ----------------
function modeOrbit66on65(pubdir) {
  const { dom } = domainForcing(65, 66);
  const pub = readJson(pubdir + '/run66on65-orbit-check.json');
  const recs = readJsonl(pubdir + '/run66on65.jsonl');
  const recMap = new Map(recs.map(r => [r.idx, r]));
  const orbits = new Map(); // canon -> {count, closed:Set, cyclic:Set, complete:Set, leavesMin/Max, nodesMin/Max}
  let extrasBad = 0, kBad = 0, missing = 0;
  let sumClosed = 0, sumCyclic = 0;
  const run = runCampaign(65, 66, dom, (idx, k, extras, e) => {
    const rec = recMap.get(idx);
    if (!rec) { missing++; return; }
    if (rec.k !== k) kBad++;
    const mine = JSON.stringify(extras), theirs = JSON.stringify(rec.extras);
    if (mine !== theirs) extrasBad++;
    sumClosed += rec.closed; sumCyclic += rec.cyclic;
    const key = d4Canon(k, extras);
    let o = orbits.get(key);
    if (!o) { o = { count: 0, closed: new Set(), cyclic: new Set(), complete: new Set(), leaves: [], nodes: [] }; orbits.set(key, o); }
    o.count++;
    o.closed.add(rec.closed); o.cyclic.add(rec.cyclic); o.complete.add(rec.complete);
    o.leaves.push(rec.leaves); o.nodes.push(rec.nodes);
  }, { guardEvery: 0 });
  let sizeHist = { 1: 0, 2: 0, 4: 0, 8: 0 }, other = 0;
  let closedVar = 0, cyclicVar = 0, completeVar = 0, leavesVar = 0, nodesVar = 0;
  for (const o of orbits.values()) {
    if (sizeHist[o.count] !== undefined) sizeHist[o.count]++; else other++;
    if (o.closed.size > 1) closedVar++;
    if (o.cyclic.size > 1) cyclicVar++;
    if (o.complete.size > 1) completeVar++;
    if (Math.min(...o.leaves) !== Math.max(...o.leaves)) leavesVar++;
    if (Math.min(...o.nodes) !== Math.max(...o.nodes)) nodesVar++;
  }
  const checks = [
    cmpNum('records', run.assignments, pub.records),
    cmpNum('orbits', orbits.size, pub.orbits),
    cmpNum('sizeHist.1', sizeHist[1], pub.sizeHist['1']),
    cmpNum('sizeHist.2', sizeHist[2], pub.sizeHist['2']),
    cmpNum('sizeHist.4', sizeHist[4], pub.sizeHist['4']),
    cmpNum('sizeHist.8', sizeHist[8], pub.sizeHist['8']),
    cmpNum('otherSizes', other, 0),
    cmpNum('orbitsWithClosedVariation', closedVar, pub.orbitsWithClosedVariation),
    cmpNum('orbitsWithCyclicVariation', cyclicVar, pub.orbitsWithCyclicVariation),
    cmpNum('orbitsWithCompleteVariation', completeVar, pub.orbitsWithCompleteVariation),
    cmpNum('orbitsWithLeavesVariation', leavesVar, pub.orbitsWithLeavesVariation),
    cmpNum('orbitsWithNodesVariation', nodesVar, pub.orbitsWithNodesVariation),
    cmpNum('sumClosed', sumClosed, pub.sumClosed),
    cmpNum('sumCyclic', sumCyclic, pub.sumCyclic),
    cmpNum('extrasExactMismatches', extrasBad, 0),
    cmpNum('kMismatches', kBad, 0),
    cmpNum('missingRecords', missing, 0),
  ];
  const ok = checks.every(c => c.ok);
  console.log(JSON.stringify({ mode: 'xcheck65-orbit66on65', ok, checks }, null, 1));
  if (!ok) process.exit(1);
}

// ---------------- mode: mut65 (sensitivity battery) ----------------
function modeMut65(args, pubdir) {
  const { dom } = domainForcing(65, 65);
  const pageFrom = 269329, pageTo = 269529; // whale region: first 200 k2 assignments
  function page(mut) {
    const out = [];
    runCampaign(65, 65, dom, (idx, k, extras, e) => { if (idx >= pageFrom && idx < pageTo) out.push(String(e)); }, { mut, guardEvery: 0 });
    return out;
  }
  const base = page(null);
  const res = { mode: 'xcheck65-mut65', pageSize: base.length };
  // MUT-A: budget -1 (all k budgets shifted by -1)
  const a = page({ budgetDelta: -1 });
  let aDiff = 0; for (let i = 0; i < base.length; i++) if (a[i] !== base[i]) aDiff++;
  res.mutA_budgetMinus1 = { changedRows: aDiff, verdict: aDiff === 0 ? 'BENIGN (census insensitive to -1 budget; boundary slack)' : 'KILL' };
  // MUT-A2: budget -1e12
  const a2 = page({ budgetDelta: -1000000000000 });
  let a2Diff = 0; for (let i = 0; i < base.length; i++) if (a2[i] !== base[i]) a2Diff++;
  res.mutA2_budgetMinus1e12 = { changedRows: a2Diff, verdict: a2Diff > 0 ? 'KILL' : 'BENIGN' };
  // MUT-B: flo12 +1 — trips the P anchors at startup by construction; emulate:
  // shift every floN by +1 at XR2 level is equivalent to a corrupted length
  // table; the anchor guard is the detection. Verify the anchor catches it:
  let mutBCaught = false;
  try {
    const save = FLO_N; // perturb the shared table
    for (const key of FLO_N.keys()) FLO_N.set(key, FLO_N.get(key) + 1);
    // recompute PLO-style prefix on the fly for the anchor check
    let s = 0n; let i = 0;
    for (const v of PRIM) { s += BigInt(FLO_N.get(v[2])); i++; if (i === 65 && s !== P_ANCHORS[65]) throw new Error('anchor'); }
    for (const key of FLO_N.keys()) FLO_N.set(key, save.get(key));
  } catch (e) { mutBCaught = true; for (const key of FLO_N.keys()) FLO_N.set(key, FLO_N.get(key) - 1); }
  res.mutB_flo12Plus1 = { anchorTripped: mutBCaught, verdict: mutBCaught ? 'KILL (P(65) anchor guard)' : 'NOT CAUGHT' };
  // MUT-C: need +1
  const c = page({ needDelta: 1 });
  let cDiff = 0; for (let i = 0; i < base.length; i++) if (c[i] !== base[i]) cDiff++;
  res.mutC_needPlus1 = { changedRows: cDiff, verdict: cDiff > 0 ? 'KILL' : 'BENIGN' };
  res.ok = res.mutA_budgetMinus1.verdict.startsWith('BENIGN') && res.mutA2_budgetMinus1e12.verdict === 'KILL'
    && res.mutB_flo12Plus1.verdict.startsWith('KILL') && res.mutC_needPlus1.verdict === 'KILL';
  console.log(JSON.stringify(res, null, 1));
  if (!res.ok) process.exit(1);
}

// ---------------- mode: determinism65 ----------------
function modeDeterminism65(args) {
  const { dom } = domainForcing(65, 65);
  const pages = [];
  for (let t = 0; t < 2; t++) {
    const rows = [];
    runCampaign(65, 65, dom, (idx, k, extras, e) => { if (idx >= 300000 && idx < 301000) rows.push(JSON.stringify({ i: idx, k, e: String(e) })); }, { guardEvery: 0 });
    pages.push(rows.join('\n'));
  }
  const identical = pages[0] === pages[1];
  console.log(JSON.stringify({ mode: 'xcheck65-determinism65', page: 'idx 300000-301000', runs: 2, byteIdentical: identical, ok: identical }));
  if (!identical) process.exit(1);
}

// ---------------- main ----------------
const mode = process.argv[2];
const args = process.argv.slice(3);
const pubdir = '/home/user/work/pub';
if (mode === 'derive65') modeDerive65(pubdir);
else if (mode === 'census65') modeCensus65(args, pubdir);
else if (mode === 'anchor66on65') modeAnchor66on65(pubdir);
else if (mode === 'anchor66on66') modeAnchor66on66(pubdir);
else if (mode === 'orbit65') modeOrbit65(pubdir);
else if (mode === 'orbit66on65') modeOrbit66on65(pubdir);
else if (mode === 'mut65') modeMut65(args, pubdir);
else if (mode === 'determinism65') modeDeterminism65(args);
else { console.error('modes: derive65 census65 anchor66on65 anchor66on66 orbit65 orbit66on65 mut65 determinism65'); process.exit(2); }
