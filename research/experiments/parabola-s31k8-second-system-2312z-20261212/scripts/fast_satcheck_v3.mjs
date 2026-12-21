// fast_satcheck.mjs (v3) — faithful fast port of independent_satcheck.mjs
// (1350z kit, sha256 39633e72…, BigInt reverse-lex DFS).
//
// Same mathematical claim and SAME search tree as the BigInt original
// (verified by exact node-count equality on calibration instances):
//   * identical DFS order (candidates descend from bound-1 to 0),
//   * identical pruning (size+bound<k cut, excluded-point feasibility cut),
//   * identical node counting semantics,
//   * identical canAdd/saturated/excludedCut boolean semantics.
//
// Representation differences only:
//   * masks: 3 x 32-bit words (m <= 96).
//   * canAdd via incrementally-maintained blocked multiset. On the parabola
//     board every zero-sum quad has a unique completion t_d = -(t_a+t_b+t_c),
//     so canAdd(mask,p) === (blockedCount[p] === 0) where blockedCount counts
//     {(x,{a,b}) : x,a,b in mask distinct, t_p = -(t_x+t_a+t_b)}.
//   * excludedCut via interval arithmetic (semantically exact):
//     an excluded point p (index >= bound, not in mask) is blockable iff
//     -t_p is a sum of 3 DISTINCT points of L = [0,bound) ∪ maskAbove.
//     The t-values of [0,bound) form the contiguous range [lo,hi] (lo=-n,
//     hi=bound-1-n); sums of 3 distinct range elements cover exactly
//     [3lo+3, 3hi-3]; with one mask-above point u: [u+2lo+1, u+2hi-1];
//     with two (u,v): [u+v+lo, u+v+hi]; with three: the point u+v+w.
//     (mask-above t-values are strictly above hi, so distinctness across
//     groups is automatic.) The cut passes iff every excluded p's -t_p is
//     covered; the excluded -t_p values form the contiguous range
//     [-n, n-bound] minus mask points, so coverage is checked by walking the
//     merged interval union once; uncovered values are re-checked against the
//     mask (a value whose point is in the mask is not excluded).
//   * explicit stack → checkpoint/resume (v3 resumes v2 checkpoints: the
//     stack/blocked state is implementation-independent).
//
// Usage:
//   node fast_satcheck.mjs <instance.json> <k> <node_limit> [ckpt.json] [ckpt_interval_seconds]

import { readFileSync, writeFileSync, renameSync, existsSync } from "node:fs";

const [instPath, kArg, limitArg, ckptPath, intervalArg] = process.argv.slice(2);
const targetK = parseInt(kArg, 10);
const limit = parseInt(limitArg, 10);
if (!Number.isSafeInteger(limit) || limit < 1) {
  console.error("limit must be a safe positive integer");
  process.exit(2);
}
const intervalMs = intervalArg ? parseFloat(intervalArg) * 1000 : 20000;

const inst = JSON.parse(readFileSync(instPath, "utf8"));
const points = inst.points;
const quads = inst.quads;
const m = points.length;
if (m > 96) { console.error("m>96 unsupported"); process.exit(2); }
const n = (m - 1) / 2;

// ---- blocked multiset (incremental canAdd) ----
const blockedCount = new Int32Array(m);
const pathPts = new Int32Array(targetK + 2);
function blockIncr(x, sz, delta) {
  const tx = points[x];
  for (let i = 0; i < sz; i++) {
    const a = pathPts[i], ta = points[a];
    for (let j = i + 1; j < sz; j++) {
      const b = pathPts[j];
      const d = -(tx + ta + points[b]) + n;
      if (d < 0 || d >= m) continue;
      if (d === x || d === a || d === b) continue;
      blockedCount[d] += delta;
    }
  }
}

// ---- excludedCut via interval arithmetic ----
// mask-above t-values are collected from the path points with index >= bound.
// intervals: flat arrays [lo,hi] plus point sums [s,s]; then merged.
const ivLo = new Int32Array(200), ivHi = new Int32Array(200);
const maskAboveT = new Int32Array(targetK + 2);

function excludedCut(m0, m1, m2, bound, sz) {
  // collect mask-above t-values (path points with index >= bound)
  let nM = 0;
  for (let i = 0; i < sz; i++) {
    if (pathPts[i] >= bound) maskAboveT[nM++] = points[pathPts[i]];
  }
  const lo = -n, hi = bound - 1 - n; // t-range of [0,bound)
  let cnt = 0;
  if (bound >= 3) { ivLo[cnt] = 3 * lo + 3; ivHi[cnt] = 3 * hi - 3; cnt++; }
  if (bound >= 2) {
    for (let i = 0; i < nM; i++) {
      const u = maskAboveT[i];
      ivLo[cnt] = u + 2 * lo + 1; ivHi[cnt] = u + 2 * hi - 1; cnt++;
    }
  }
  if (bound >= 1) {
    for (let i = 0; i < nM; i++) for (let j = i + 1; j < nM; j++) {
      const s = maskAboveT[i] + maskAboveT[j];
      ivLo[cnt] = s + lo; ivHi[cnt] = s + hi; cnt++;
    }
  }
  for (let i = 0; i < nM; i++) for (let j = i + 1; j < nM; j++) for (let w = j + 1; w < nM; w++) {
    const s = maskAboveT[i] + maskAboveT[j] + maskAboveT[w];
    ivLo[cnt] = s; ivHi[cnt] = s; cnt++;
  }
  if (cnt === 0) return false; // no triples at all -> every excluded point unblockable
  // merge intervals (insertion sort — cnt <= ~120)
  for (let i = 1; i < cnt; i++) {
    const l = ivLo[i], h = ivHi[i];
    let j = i - 1;
    while (j >= 0 && ivLo[j] > l) { ivLo[j + 1] = ivLo[j]; ivHi[j + 1] = ivHi[j]; j--; }
    ivLo[j + 1] = l; ivHi[j + 1] = h;
  }
  // required contiguous range of -t_p for p in [bound, m): [-n, n-bound]
  const reqLo = -n, reqHi = n - bound;
  // walk merged intervals; find gaps within [reqLo, reqHi]
  let cur = reqLo;
  for (let i = 0; i < cnt && cur <= reqHi; i++) {
    if (ivHi[i] < cur) continue;
    if (ivLo[i] > cur) {
      // gap [cur, min(ivLo[i]-1, reqHi)]: each value v -> p = n - v; if p not in mask -> fail
      const gapHi = Math.min(ivLo[i] - 1, reqHi);
      for (let v = cur; v <= gapHi; v++) {
        const p = n - v;
        // p in mask? (mask points are pathPts[0..sz-1])
        let inMask = false;
        for (let q = 0; q < sz; q++) if (pathPts[q] === p) { inMask = true; break; }
        if (!inMask) return false;
      }
      cur = ivLo[i];
    }
    if (ivHi[i] + 1 > cur) cur = ivHi[i] + 1;
  }
  if (cur <= reqHi) {
    for (let v = cur; v <= reqHi; v++) {
      const p = n - v;
      let inMask = false;
      for (let q = 0; q < sz; q++) if (pathPts[q] === p) { inMask = true; break; }
      if (!inMask) return false;
    }
  }
  return true;
}

// ---- explicit stack ----
const f_m0 = [], f_m1 = [], f_m2 = [], f_bound = [], f_size = [], f_nxt = [], f_ent = [];
let top = -1;
function push(m0, m1, m2, bound, size, nxt, ent) {
  top++;
  f_m0[top] = m0; f_m1[top] = m1; f_m2[top] = m2;
  f_bound[top] = bound; f_size[top] = size; f_nxt[top] = nxt; f_ent[top] = ent;
}
function pop() {
  const x = f_bound[top];
  const sz = f_size[top] - 1;
  if (sz >= 0) blockIncr(x, sz, -1);
  top--;
}

let found = false, exceeded = false, nodes = 0;
let w0 = 0, w1 = 0, w2 = 0;
let resumed = false, resumedFrom = null, ckpts = 0;

const CK_VERSION = "fast-satcheck-2"; // state format identical to v2; v3 resumes v2 ckpts

function saveCkpt(final) {
  if (!ckptPath) return;
  const frames = [];
  for (let i = 0; i <= top; i++) {
    frames.push({ m0: f_m0[i], m1: f_m1[i], m2: f_m2[i], bound: f_bound[i], size: f_size[i], nxt: f_nxt[i], ent: f_ent[i] });
  }
  const obj = {
    version: CK_VERSION, n, m, k: targetK, limit,
    nodes, found, exceeded, witness: [w0, w1, w2],
    blocked: Array.from(blockedCount),
    frames, final: !!final, ts: Date.now(),
  };
  const tmp = ckptPath + ".tmp";
  writeFileSync(tmp, JSON.stringify(obj));
  renameSync(tmp, ckptPath);
  ckpts++;
}

if (ckptPath && existsSync(ckptPath)) {
  const ck = JSON.parse(readFileSync(ckptPath, "utf8"));
  if (ck.version === CK_VERSION && ck.m === m && ck.k === targetK && ck.limit === limit && !ck.final) {
    nodes = ck.nodes; found = ck.found; exceeded = ck.exceeded;
    w0 = ck.witness[0]; w1 = ck.witness[1]; w2 = ck.witness[2];
    for (let i = 0; i < m; i++) blockedCount[i] = ck.blocked[i];
    for (const f of ck.frames) push(f.m0, f.m1, f.m2, f.bound, f.size, f.nxt, f.ent);
    for (let i = 1; i <= top; i++) pathPts[f_size[i] - 1] = f_bound[i];
    resumed = true; resumedFrom = ck.nodes;
  }
}
if (!resumed) push(0, 0, 0, m, 0, m - 1, 0);

const t0wall = Date.now();
let lastCk = Date.now();

while (top >= 0) {
  if (found || exceeded) break;
  const sz = f_size[top], bd = f_bound[top];
  if (f_ent[top] === 0) {
    nodes++;
    if (nodes > limit) { exceeded = true; break; }
    if (sz === targetK) {
      let sat = true;
      for (let p = 0; p < m; p++) {
        if (p < 32) { if ((f_m0[top] & (1 << p)) !== 0) continue; }
        else if (p < 64) { if ((f_m1[top] & (1 << (p - 32))) !== 0) continue; }
        else { if ((f_m2[top] & (1 << (p - 64))) !== 0) continue; }
        if (blockedCount[p] === 0) { sat = false; break; }
      }
      if (sat) { found = true; w0 = f_m0[top]; w1 = f_m1[top]; w2 = f_m2[top]; }
      pop(); continue;
    }
    if (sz + bd < targetK) { pop(); continue; }
    if (bd < m && !excludedCut(f_m0[top], f_m1[top], f_m2[top], bd, sz)) { pop(); continue; }
    f_ent[top] = 1;
    f_nxt[top] = bd - 1;
  }
  let pushed = false;
  while (f_nxt[top] >= 0) {
    const nxt = f_nxt[top];
    if (sz + (nxt + 1) < targetK) break;
    if (blockedCount[nxt] === 0) {
      f_nxt[top] = nxt - 1;
      let c0 = f_m0[top], c1 = f_m1[top], c2 = f_m2[top];
      if (nxt < 32) c0 |= 1 << nxt; else if (nxt < 64) c1 |= 1 << (nxt - 32); else c2 |= 1 << (nxt - 64);
      push(c0, c1, c2, nxt, sz + 1, nxt - 1, 0);
      pathPts[sz] = nxt;
      blockIncr(nxt, sz, +1);
      pushed = true;
      break;
    }
    f_nxt[top]--;
  }
  if (!pushed) pop();
  if (Date.now() - lastCk >= intervalMs && ckptPath && !found && !exceeded) {
    saveCkpt(false); lastCk = Date.now();
  }
}

const wallMs = Date.now() - t0wall;
const witnessIdx = [];
if (found) {
  for (let p = 0; p < m; p++) {
    if (p < 32) { if ((w0 & (1 << p)) !== 0) witnessIdx.push(p); }
    else if (p < 64) { if ((w1 & (1 << (p - 32))) !== 0) witnessIdx.push(p); }
    else { if ((w2 & (1 << (p - 64))) !== 0) witnessIdx.push(p); }
  }
}
console.log(JSON.stringify({
  k: targetK,
  found,
  exhausted: !exceeded,
  nodes: String(nodes),
  witness_idx: witnessIdx,
  order: "reverse-lex",
  impl: "fast-3word-blocked-interval-v3",
  wall_ms: wallMs,
  checkpoint_path: ckptPath ?? null,
  checkpoints_saved: ckpts,
  resumed,
  resumed_from_nodes: resumedFrom,
}));
if (ckptPath) saveCkpt(true);
