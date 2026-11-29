// probe_q32.js — AG(2,32) probe for K1437 (Ball–Lavrauw Thm 49/50/51 verification + escape layer).
// Parts (selectable via argv[3], comma list or 'all'): A, B, C, D, D2.
// Deterministic (xorshift64 PRNG, fixed seeds per part). q=32, GF(32)=GF(2)[t]/(t^5+t^2+1) (mod 0x25).
// Conventions follow K1425/K1436: affine point id = y*32+x (0..1023);
// PG point ids: 1024+m = infinity point of slope m (m=0..31), 1056 = vertical infinity.
// u(S) = number of the 33 directions not determined by any secant of S.
// Each part writes out/part_<X>.json next to the output path.
'use strict';
const fs = require('fs');
const path = require('path');

// ---------- GF(32) ----------
const Q = 32, H = 5, MOD = 0x25; // x^5 + x^2 + 1
const exp = new Uint8Array(2 * Q); const log = new Uint8Array(Q);
{
  let x = 1;
  for (let i = 0; i < Q - 1; i++) { exp[i] = x; log[x] = i; x = x << 1; if (x & (1 << H)) x ^= MOD; }
  for (let i = Q - 1; i < 2 * Q; i++) exp[i] = exp[i - (Q - 1)];
}
function gmul(a, b) { if (a === 0 || b === 0) return 0; return exp[log[a] + log[b]]; }
function gdiv(a, b) { if (a === 0) return 0; return exp[log[a] + (Q - 1) - log[b]]; }
function det3(a, b, c) {
  return gmul(a[0], gmul(b[1], c[2])) ^ gmul(a[0], gmul(b[2], c[1]))
       ^ gmul(b[0], gmul(c[1], a[2])) ^ gmul(b[0], gmul(c[2], a[1]))
       ^ gmul(c[0], gmul(a[1], b[2])) ^ gmul(c[0], gmul(a[2], b[1]));
}

// ---------- PG points ----------
const NPG = 1057; // 1024 affine + 32 slope-infinity + 1 vertical-infinity
function homOf(id) {
  if (id < 1024) return [id & 31, id >>> 5, 1];
  if (id <= 1055) return [1, id - 1024, 0];
  return [0, 1, 0];
}
const HOM = new Array(NPG); for (let i = 0; i < NPG; i++) HOM[i] = homOf(i);

// ---------- lines (1057), line ids ----------
// line id: 0..1023: y = m*x + b -> m*32+b ; 1024..1055: x=c ; 1056: line at infinity
const linePts = new Array(1057);
for (let m = 0; m < 32; m++) for (let b = 0; b < 32; b++) {
  const pts = [];
  for (let x = 0; x < 32; x++) { const y = gmul(m, x) ^ b; pts.push(y * 32 + x); }
  pts.push(1024 + m);
  linePts[m * 32 + b] = pts;
}
for (let c = 0; c < 32; c++) {
  const pts = []; for (let y = 0; y < 32; y++) pts.push(y * 32 + c); pts.push(1056);
  linePts[1024 + c] = pts;
}
{ const pts = []; for (let m = 0; m < 32; m++) pts.push(1024 + m); pts.push(1056); linePts[1056] = pts; }
for (let li = 0; li < 1057; li++) if (linePts[li].length !== 33) throw new Error('line size');
const lineOf = new Int32Array(NPG * NPG);
{
  const onLines = Array.from({ length: NPG }, () => []);
  for (let li = 0; li < 1057; li++) for (const p of linePts[li]) onLines[p].push(li);
  for (let p = 0; p < NPG; p++) {
    for (const li of onLines[p]) for (const r of linePts[li]) if (r !== p) lineOf[p * NPG + r] = li;
  }
}

// ---------- PRNG ----------
function mkprng(seed) {
  let s = seed >>> 0; if (s === 0) s = 0x9e3779b9;
  return function () {
    s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0;
    return s;
  };
}
function shuffledOrder(n, prng) { // Fisher-Yates
  const a = new Int32Array(n); for (let i = 0; i < n; i++) a[i] = i;
  for (let i = n - 1; i > 0; i--) { const j = prng() % (i + 1); const t = a[i]; a[i] = a[j]; a[j] = t; }
  return a;
}

// ---------- affine cap utilities ----------
class AffBlock {
  constructor() { this.w = new Uint32Array(32); }
  set(i) { this.w[i >>> 5] |= (1 << (i & 31)); }
  get(i) { return (this.w[i >>> 5] >>> (i & 31)) & 1; }
  unionEq(o) { for (let i = 0; i < 32; i++) this.w[i] |= o.w[i]; }
}
function secantMaskOf(p, r) { // affine points on affine line pr, excluding p,r
  const x1 = p & 31, y1 = p >>> 5, x2 = r & 31, y2 = r >>> 5;
  const m = new AffBlock();
  if (x1 === x2) { const c = x1; for (let y = 0; y < 32; y++) { const id = y * 32 + c; if (id !== p && id !== r) m.set(id); } return m; }
  const sl = gdiv(y2 ^ y1, x2 ^ x1); const bb = y1 ^ gmul(sl, x1);
  for (let x = 0; x < 32; x++) { const y = gmul(sl, x) ^ bb; const id = y * 32 + x; if (id !== p && id !== r) m.set(id); }
  return m;
}
function blockedMask(ids) { // affine points on secants of ids (excluding ids)
  const blk = new AffBlock(); const inS = new Uint8Array(1024); for (const p of ids) inS[p] = 1;
  for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) blk.unionEq(secantMaskOf(ids[i], ids[j]));
  return blk;
}
function isCapAff(ids) {
  const blk = blockedMask(ids);
  for (const p of ids) if (blk.get(p)) return false;
  return true;
}
function uOf(ids) {
  const seen = new Uint8Array(33); let cov = 0;
  for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) {
    const x1 = ids[i] & 31, y1 = ids[i] >>> 5, x2 = ids[j] & 31, y2 = ids[j] >>> 5;
    if (x1 === x2) { if (!seen[32]) { seen[32] = 1; cov++; } }
    else { const sl = gdiv(y2 ^ y1, x2 ^ x1); if (!seen[sl]) { seen[sl] = 1; cov++; } }
  }
  return 33 - cov;
}
function isCompleteAG(ids) {
  const inS = new Uint8Array(1024); for (const p of ids) inS[p] = 1;
  const blk = blockedMask(ids);
  for (let p = 0; p < 1024; p++) if (!inS[p] && !blk.get(p)) return false;
  return true;
}
function pgArcCheck(A) { // no 3 collinear among A (A: PG ids)
  const inA = new Uint8Array(NPG); for (const p of A) inA[p] = 1;
  for (let i = 0; i < A.length; i++) for (let j = i + 1; j < A.length; j++) {
    const li = lineOf[A[i] * NPG + A[j]];
    for (const k of linePts[li]) if (inA[k] && k !== A[i] && k !== A[j]) return false;
  }
  return true;
}
function infCount(A) { let c = 0; for (const p of A) if (p >= 1024) c++; return c; }

// ---------- hyperoval containment ----------
function baseForbidden(S) { // PG points on secants of S (S as PG ids)
  const inArc = new Uint8Array(NPG); for (const p of S) inArc[p] = 1;
  const forb = new Uint8Array(NPG);
  for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
    const li = lineOf[S[i] * NPG + S[j]];
    for (const k of linePts[li]) if (!inArc[k]) forb[k] = 1;
  }
  return forb;
}
function extendDFSOnce(S, nodeBudget, order) { // DFS over given candidate order
  const T = 34;
  const inArc = new Uint8Array(NPG); for (const p of S) inArc[p] = 1;
  const forb = baseForbidden(S);
  const cand = [];
  if (order) { for (const z of order) if (!inArc[z] && !forb[z]) cand.push(z); }
  else { for (let z = 0; z < NPG; z++) if (!inArc[z] && !forb[z]) cand.push(z); }
  let nodes = 0, budgetHit = false, witness = null;
  const A = S.slice();
  function rec(startIdx) {
    if (A.length === T) { witness = A.slice(); return true; }
    if (nodes++ >= nodeBudget) { budgetHit = true; return false; }
    for (let ci = startIdx; ci < cand.length; ci++) {
      const z = cand[ci];
      if (inArc[z] || forb[z]) continue;
      inArc[z] = 1; A.push(z);
      const newly = [];
      for (let ii = 0; ii < A.length - 1; ii++) {
        const li = lineOf[z * NPG + A[ii]];
        for (const k of linePts[li]) if (!inArc[k] && !forb[k]) { forb[k] = 1; newly.push(k); }
      }
      const ok = rec(ci + 1);
      for (const k of newly) forb[k] = 0;
      A.pop(); inArc[z] = 0;
      if (ok || budgetHit) return ok;
    }
    return false;
  }
  rec(0);
  return { found: !!witness, witness, nodes, budgetHit };
}
function extendHybrid(S, prng) { // randomized-restart DFS + randomized greedy extension
  for (let r = 0; r < 60; r++) {
    const order = shuffledOrder(NPG, prng);
    const d = extendDFSOnce(S, 4000, order);
    if (d.found) return { contained: true, witness: d.witness, method: 'dfs', restart: r + 1 };
  }
  const T = 34;
  const forb0 = baseForbidden(S);
  const inS = new Uint8Array(NPG); for (const p of S) inS[p] = 1;
  const cand0 = []; for (let z = 0; z < NPG; z++) if (!inS[z] && !forb0[z]) cand0.push(z);
  for (let r = 0; r < 600; r++) {
    const forb = forb0.slice(); const inArc = inS.slice(); const A = S.slice();
    const order = shuffledOrder(cand0.length, prng);
    for (const oi of order) {
      if (A.length === T) break;
      const z = cand0[oi];
      if (inArc[z] || forb[z]) continue;
      inArc[z] = 1; A.push(z);
      if (A.length === T) break;
      for (let ii = 0; ii < A.length - 1; ii++) {
        const li = lineOf[z * NPG + A[ii]];
        for (const k of linePts[li]) if (!inArc[k]) forb[k] = 1;
      }
    }
    if (A.length === T) return { contained: true, witness: A, method: 'rand', restart: r + 1 };
  }
  return { contained: false, witness: null, method: 'none', restart: 60 + 600 };
}

// ---------- regular hyperoval under random projectivity ----------
const REG_HYPEROVAL = (() => {
  // conic YZ = X^2 : points (t, t^2, 1) t in GF(32), plus (0,1,0); nucleus (1,0,0)
  // (all tangents are Y = t^2 Z, concurrent at (1,0,0); tangent at (0,1,0) is Z=0)
  const pts = [];
  for (let t = 0; t < 32; t++) pts.push([t, gmul(t, t), 1]);
  pts.push([0, 1, 0]); pts.push([1, 0, 0]);
  return pts; // 34 homogeneous points
})();
function applyM(M, p) {
  const out = [0, 0, 0];
  for (let i = 0; i < 3; i++) out[i] = gmul(M[i][0], p[0]) ^ gmul(M[i][1], p[1]) ^ gmul(M[i][2], p[2]);
  return out;
}
function canonId(v) {
  const [X, Y, Z] = v;
  if (Z !== 0) return gdiv(Y, Z) * 32 + gdiv(X, Z);
  if (X !== 0) return 1024 + gdiv(Y, X);
  return 1056;
}
function randomProjectivity(prng) {
  for (;;) {
    const M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) M[i][j] = prng() % 32;
    if (det3(M[0], M[1], M[2]) !== 0) return M;
  }
}
function randomHyperoval(prng) { // random projective image of regular hyperoval, as PG ids
  const M = randomProjectivity(prng);
  const ids = REG_HYPEROVAL.map(p => canonId(applyM(M, p)));
  if (new Set(ids).size !== 34) throw new Error('projectivity not injective');
  if (!pgArcCheck(ids)) throw new Error('hyperoval not arc');
  return ids;
}

// ---------- samplers ----------
function greedyComplete(prng) {
  const order = shuffledOrder(1024, prng);
  const S = []; const blk = new AffBlock(); const inS = new Uint8Array(1024);
  for (const p of order) {
    if (inS[p] || blk.get(p)) continue;
    for (const s of S) blk.unionEq(secantMaskOf(p, s));
    S.push(p); inS[p] = 1;
  }
  return S;
}
function hyperovalSectionSubset(t, prng) { // random t-subset of affine points of a random hyperoval
  for (;;) {
    const H = randomHyperoval(prng);
    const aff = H.filter(p => p < 1024);
    if (aff.length < t) continue;
    const idx = shuffledOrder(aff.length, prng);
    const S = []; for (let i = 0; i < t; i++) S.push(aff[idx[i]]);
    return { S, H };
  }
}
function mcmcChainSample(t, BURN, prng) {
  // independent chain: start from a fresh hyperoval section, BURN k=2-remove/add-2 moves
  let cur = hyperovalSectionSubset(t, prng).S;
  let burnDone = 0, attempts = 0;
  while (burnDone < BURN && attempts < BURN * 10) {
    attempts++;
    const i1 = prng() % t;
    const rest = cur.slice(); rest.splice(i1, 1);
    const i2 = prng() % (t - 1);
    rest.splice(i2, 1); // rest: t-2 points
    const blk = blockedMask(rest); const inR = new Uint8Array(1024); for (const q of rest) inR[q] = 1;
    const addable = [];
    for (let q = 0; q < 1024; q++) if (!inR[q] && !blk.get(q)) addable.push(q);
    if (addable.length < 2) continue;
    const a1 = addable[prng() % addable.length];
    rest.push(a1); inR[a1] = 1;
    for (let i = 0; i < rest.length - 1; i++) blk.unionEq(secantMaskOf(a1, rest[i]));
    const addable2 = [];
    for (let q = 0; q < 1024; q++) if (!inR[q] && !blk.get(q)) addable2.push(q);
    if (addable2.length === 0) continue;
    rest.push(addable2[prng() % addable2.length]);
    cur = rest; burnDone++;
  }
  return { S: cur, attempts, burnDone };
}
function maximizationRun(prng, iters, capAt) { // local search for large complete caps
  let S = greedyComplete(prng);
  let best = S.slice(); let bestSize = S.length;
  let bestBelow = S.length <= 26 ? S.slice() : null; let bestBelowSize = S.length <= 26 ? S.length : 0;
  let visitedComplete = 0;
  const inS = new Uint8Array(1024);
  function reseed() { for (let i = 0; i < 1024; i++) inS[i] = 0; for (const p of S) inS[p] = 1; }
  reseed();
  function regreedyComplete(Sarr) { // add random addable points until complete; returns new array
    const blk = blockedMask(Sarr); const inN = new Uint8Array(1024); for (const q of Sarr) inN[q] = 1;
    const out = Sarr.slice();
    for (;;) {
      let added = false;
      const order = shuffledOrder(1024, prng);
      for (const q of order) if (!inN[q] && !blk.get(q)) {
        for (const s of out) blk.unionEq(secantMaskOf(q, s));
        out.push(q); inN[q] = 1; added = true; break;
      }
      if (!added) break;
    }
    return out;
  }
  for (let it = 0; it < iters; it++) {
    const p = prng() % 1024;
    if (inS[p]) continue;
    // count S-members on each line through p
    const cnt = new Map();
    for (const s of S) { const li = lineOf[p * NPG + s]; cnt.set(li, (cnt.get(li) || 0) + 1); }
    let anySec = false;
    for (const c of cnt.values()) if (c >= 2) { anySec = true; break; }
    if (!anySec) {
      // p may be addable: check against full blocked set, add, re-complete
      const blk = blockedMask(S);
      if (!blk.get(p)) {
        const S2 = S.slice(); S2.push(p);
        const Snew = regreedyComplete(S2);
        if (!isCapAff(Snew)) throw new Error('maxim produced non-cap');
        if (Snew.length >= 27 && Snew.length <= 31) throw new Error('SPECTRUM-GAP violation in maximization: ' + Snew.length);
        visitedComplete++;
        if (Snew.length >= S.length && (capAt == null || Snew.length <= capAt)) {
          S = Snew; reseed();
          if (S.length > bestSize) { bestSize = S.length; best = S.slice(); }
          if (S.length <= 26 && S.length > bestBelowSize) { bestBelowSize = S.length; bestBelow = S.slice(); }
        }
      }
      continue;
    }
    // destroy ALL secant lines of S through p: remove one S-member from each
    const Sset = new Set(S);
    for (const [li, c] of cnt) {
      if (c < 2) continue;
      let rm = -1;
      for (const s of S) if (lineOf[p * NPG + s] === li) { if (rm < 0 || s < rm) rm = s; }
      if (rm >= 0) Sset.delete(rm);
    }
    Sset.add(p);
    const Snew = regreedyComplete([...Sset]);
    if (!isCapAff(Snew)) throw new Error('maxim produced non-cap');
    if (Snew.length >= 27 && Snew.length <= 31) throw new Error('SPECTRUM-GAP violation in maximization: ' + Snew.length);
    visitedComplete++;
    if (Snew.length >= S.length && (capAt == null || Snew.length <= capAt)) {
      S = Snew; reseed();
      if (S.length > bestSize) { bestSize = S.length; best = S.slice(); }
      if (S.length <= 26 && S.length > bestBelowSize) { bestBelowSize = S.length; bestBelow = S.slice(); }
    }
  }
  return { best, bestSize, bestBelow, bestBelowSize, visitedComplete };
}

// ---------- parts ----------
const SEED = 73001;

function partA() {
  const res = [];
  for (const t of [20, 24, 27, 30, 33]) {
    const prng = mkprng(SEED + t);
    const rprng = mkprng(SEED + t + 1000);
    let uEqInf = 0, contained = 0; const us = {}; const recs = [];
    for (let i = 0; i < 50; i++) {
      const { S, H } = hyperovalSectionSubset(t, prng);
      if (!isCapAff(S)) throw new Error('partA not cap');
      const u = uOf(S);
      const hinf = infCount(H); // |H ∩ ℓ∞|
      us[u] = (us[u] || 0) + 1;
      if (u === hinf) uEqInf++;
      const r = extendHybrid(S, rprng);
      if (r.contained) contained++;
      else throw new Error('partA containment search failed (contained by construction)');
      if (!pgArcCheck(r.witness)) throw new Error('bad witness');
      const wset = new Set(r.witness);
      if (!S.every(p => wset.has(p))) throw new Error('witness misses S');
      recs.push({ t, idx: i, u, hinf, S, witness: r.witness, method: r.method });
    }
    res.push({ t, n: 50, u_eq_hinf: uEqInf, u_hist: us, contained, records: recs });
    console.error('partA t=' + t + ' uEqInf=' + uEqInf + '/50 contained=' + contained + '/50');
  }
  return res;
}

function partB() {
  const prng = mkprng(SEED + 200);
  const N = 20000;
  const hist = {}, uhist = {}; let maxSize = 0; const maxSizeRecs = [];
  const uBySize = {};
  for (let i = 0; i < N; i++) {
    const S = greedyComplete(prng);
    const t = S.length;
    hist[t] = (hist[t] || 0) + 1;
    const u = uOf(S);
    uhist[u] = (uhist[u] || 0) + 1;
    if (!uBySize[t]) uBySize[t] = {};
    uBySize[t][u] = (uBySize[t][u] || 0) + 1;
    if (t >= 27 && t <= 31) throw new Error('SPECTRUM-GAP violation: complete cap size ' + t);
    if (!isCapAff(S)) throw new Error('greedy result not a cap');
    if (!isCompleteAG(S)) throw new Error('greedy maximal not complete');
    if (t > maxSize) { maxSize = t; maxSizeRecs.length = 0; maxSizeRecs.push({ t, u, idx: i, S }); }
    else if (t === maxSize && maxSizeRecs.length < 5) maxSizeRecs.push({ t, u, idx: i, S });
  }
  console.error('partB maxSize=' + maxSize);
  return { n: N, size_hist: hist, u_hist: uhist, u_hist_by_size: uBySize, maxSize, maxSizeRecs };
}

function partC() {
  const res = [];
  for (const t of [24, 25, 26]) {
    const prng = mkprng(SEED + 300 + t);
    const rprng = mkprng(SEED + 300 + t + 1000);
    const BURN = 250, N = 100;
    let contained = 0, noncontained = 0; const us = {}; const recs = [];
    let stuckTotal = 0, attemptsTotal = 0;
    for (let i = 0; i < N; i++) {
      const { S: cur, attempts, burnDone } = mcmcChainSample(t, BURN, prng);
      if (burnDone !== BURN) throw new Error('mcmc burn incomplete');
      if (!isCapAff(cur)) throw new Error('mcmc broke cap');
      if (cur.length !== t) throw new Error('mcmc size drift');
      attemptsTotal += attempts; stuckTotal += attempts - burnDone;
      const u = uOf(cur);
      const r = extendHybrid(cur, rprng);
      if (r.contained) contained++; else noncontained++;
      us[u] = (us[u] || 0) + 1;
      recs.push({ t, idx: i, u, contained: r.contained, method: r.method, S: cur, witness: r.witness });
    }
    res.push({ t, n: N, burn: BURN, moves: 'k2-remove-add2-independent-chains', contained, noncontained, stuckMoves: stuckTotal, attempts: attemptsTotal, u_hist: us, records: recs });
    console.error('partC t=' + t + ' contained=' + contained + '/' + N);
  }
  return res;
}

function partD() {
  const prng = mkprng(SEED + 400);
  let bestAll = null; let bestBelowAll = null; const perRun = []; const perRunBelow = [];
  for (let r = 0; r < 25; r++) {
    const { best, bestSize, bestBelow, bestBelowSize, visitedComplete } = maximizationRun(prng, 3000);
    if (bestSize >= 27 && bestSize <= 31) throw new Error('SPECTRUM-GAP violation: complete cap size ' + bestSize);
    if (!isCompleteAG(best)) throw new Error('max best not complete');
    perRun.push(bestSize);
    if (!bestAll || bestSize > bestAll.bestSize) bestAll = { bestSize, best: best.slice(), run: r };
    perRunBelow.push(bestBelowSize);
    if (bestBelow && (!bestBelowAll || bestBelowSize > bestBelowAll.bestBelowSize)) bestBelowAll = { bestBelowSize, best: bestBelow.slice(), run: r };
  }
  console.error('partD best=' + bestAll.bestSize + ' bestBelow=' + (bestBelowAll ? bestBelowAll.bestBelowSize : -1));
  return { runs: 25, iters: 3000, perRunSizes: perRun, perRunBelowSizes: perRunBelow, best: bestAll, bestBelow: bestBelowAll };
}

function partD2() {
  const prng = mkprng(SEED + 500);
  let best2All = null; const perRun2 = [];
  for (let r = 0; r < 40; r++) {
    const { best, bestSize, visitedComplete } = maximizationRun(prng, 3000, 26);
    if (!isCompleteAG(best)) throw new Error('D2 best not complete');
    if (bestSize > 26) throw new Error('D2 above capAt');
    perRun2.push(bestSize);
    if (!best2All || bestSize > best2All.bestSize) best2All = { bestSize, best: best.slice(), run: r };
  }
  console.error('partD2 bestBelowGap=' + best2All.bestSize);
  return { runs: 40, iters: 3000, capAt: 26, perRunSizes: perRun2, best: best2All };
}

// ---------- main: partwise execution ----------
function main() {
  const outfile = process.argv[2] || 'out/probe_q32.json';
  const partsStr = process.argv[3] || 'all';
  const parts = partsStr === 'all' ? ['A', 'B', 'C', 'D', 'D2'] : partsStr.split(',');
  const dir = path.dirname(outfile);
  fs.mkdirSync(dir, { recursive: true });
  const t0 = Date.now();
  for (const p of parts) {
    const t1 = Date.now();
    let data;
    if (p === 'A') data = partA();
    else if (p === 'B') data = partB();
    else if (p === 'C') data = partC();
    else if (p === 'D') data = partD();
    else if (p === 'D2') data = partD2();
    else throw new Error('unknown part ' + p);
    fs.writeFileSync(path.join(dir, 'part_' + p.replace('D2', 'D2') + '.json'), JSON.stringify({ part: p, data }));
    console.error('part ' + p + ' done in ' + ((Date.now() - t1) / 1000).toFixed(1) + 's');
  }
  if (partsStr === 'all') {
    const out = {
      q: 32, gf: 'GF(2)[t]/(t^5+t^2+1) mod 0x25',
      conventions: 'affine id=y*32+x; PG 1024+m slope-infinity, 1056 vertical-infinity; u over 33 directions',
      partA: JSON.parse(fs.readFileSync(path.join(dir, 'part_A.json'))).data,
      partB: JSON.parse(fs.readFileSync(path.join(dir, 'part_B.json'))).data,
      partC: JSON.parse(fs.readFileSync(path.join(dir, 'part_C.json'))).data,
      partD: JSON.parse(fs.readFileSync(path.join(dir, 'part_D.json'))).data,
      partD2: JSON.parse(fs.readFileSync(path.join(dir, 'part_D2.json'))).data
    };
    fs.writeFileSync(outfile, JSON.stringify(out));
  }
  console.error('total ' + ((Date.now() - t0) / 1000).toFixed(1) + 's');
}
main();
