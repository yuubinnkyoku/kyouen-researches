#!/usr/bin/env node
'use strict';
// n68_closure.js — maxCircle(68) < 68: direction-window closure at n=68.
//
// Direct extension of K2541 (n=70, 1905z) and K2542 (n=69, 2000z/2105z) with
// the SAME published lemmas (V/P counting side, CORNER => k in {2,3,4},
// CHOP k-dependent budget) and the same three-step machinery:
//
//   (1) m >= 69 excluded by the counting side: P(69) = 267701108599501 >
//       BUD_2 = 266828431372549 (margin 872677226952).
//   (2) m = 68: k in {2,3,4}; window_k = BUD_k - P(68) has width
//       3.786706 / 4.372490 / 4.958275 (1e-12 units), so the t-structure is
//       a multiset of nontrivial terms (t_i-1)|w_i with total <= window.
//       All subcases are enumerated programmatically (complete multiset
//       cover over the certified overestimate window_hi = b_k - P(68)):
//       k=4: 17 subcases / 197 assignments, k=3: 31 / 432, k=2: 43 / 856.
//   (3) per subcase: COMPLEMENT-SIDE enumeration (the identity
//       sum flo(W) <= bound  <=>  sum flo(E) >= TOT - bound with
//       E = domain \ W, |E| = 156 of the 224 forced domain elements of
//       length^2 <= 116), closure sum(E) = sum (t_d - 1) w_d over
//       distinct-direction assignments, then the K2541 cyclicity necessity
//       (angle-sorted accumulation polygon of the chord multiset must be
//       cyclic), checked with an independent integer circumcircle test
//       (no det4, no Fraction). Cyclic candidates 0 in every subcase
//       => no m=68 circle on the 68-board.
//
// Domain forcing at n=68: any W element with flo12 > Lmax = BUD_2 - P(67)
// forces sum flo(W) >= P(67) + flo12 > BUD_2; Lmax = 10789226562738 gives
// length^2 <= 116 (flo12(116) = 10770329614269 <= Lmax < flo12(117)),
// 224 elements. No gap subtlety: the domain is defined by the direct
// flo12 comparison.
//
// Verification modes (all must PASS before any production run):
//   N70      reproduce the published K2541 n=70 counts (28/4/0, 4740/28/0,
//            122288/184/0, u2 476/0/0 folded + per-assignment x4).
//   N69      reproduce the published K2542/2105z xcheck table: all 22
//            subcases (enumerated/closed) of the n=69 closure.
//   CONTROL  C1 (n=4, m=8, k=4, t1): the s=3 8-point chopped-square circle
//            must be detected (1/1/1, vertices match). C2 (n=6, m=8, k=4,
//            u3 x4): the s=5 8-point circle must be detected THROUGH the
//            multi-term assignment machinery (1/1/1, vertices match).
//   LIST     print all n=68 constants, t-structures and labels.
//
// Production modes:
//   RUNALL   run all 94 subcases (k=4,3,2 x 17/31/43), each as ONE whole
//            enumeration with periodic checkpointing; on the bash time cap
//            the chunk state is saved to output/ckpt/ and the next call
//            resumes exactly (deterministic enumeration). Resume-safe via
//            the append file. Budget-capped per call.
//   AGGREGATE verify coverage of all 94 subcases from the append file,
//            assert cyclic == 0 everywhere, assert the published anchors
//            (k4 t1 = 926267,228/1,041,328 and k3 t1 = 4,609,269,082/
//            4,990,622 from the 2000z feasibility probe), re-run the
//            CONSTS checks, and write output/log.json.
//
// The DFS is iterative with a flat typed-array stack: identical branch
// order (take before skip) and identical prune/leaf semantics as the
// published recursive version; checkpoint = (stack frames, counters),
// restored exactly on resume. Verified by the N70/N69/CONTROL suites and
// by a segmented grind of k4 t1 (14 checkpoint segments reproduce
// 926267228/1041328 exactly).
//
// Deterministic. stdlib only. Node >= 18 (BigInt).

const fs = require('fs');
const path = require('path');
const E12 = 1e12;

// ---------- primitives ----------
function buildPrimitives(rmax) {
  const prim = [];
  for (let a = -rmax; a <= rmax; a++) {
    for (let b = -rmax; b <= rmax; b++) {
      if (a === 0 && b === 0) continue;
      let x = Math.abs(a), y = Math.abs(b);
      while (y) { const t = x % y; x = y; y = t; }
      if (x === 1) prim.push([a, b, a * a + b * b]);
    }
  }
  prim.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
  return prim;
}
const PRIM = buildPrimitives(14);

function isqrt24(v2) {
  // floor(sqrt(v2) * 1e12), exact via BigInt
  let r = Math.round(Math.sqrt(v2) * 1e12);
  const target = BigInt(v2) * 10n ** 24n;
  let rb = BigInt(r);
  while (rb * rb > target) rb--;
  while ((rb + 1n) * (rb + 1n) <= target) rb++;
  return Number(rb);
}

// PLO12[i] = sum of flo12 over the i shortest primitive vectors
const PLO12 = [0];
{
  let s = 0;
  for (const v of PRIM) { s += isqrt24(v[2]); PLO12.push(s); }
}

function budgetNum(nBoard, k) { return 4 * (nBoard - 1) * 408 - 239 * k; }
function bfloor(nBoard, k) { return Math.floor(budgetNum(nBoard, k) * E12 / 408); }

// ---------- contexts ----------
// ctx = { name, nBoard, M, NP, csize, DOM, FLO, TOT, ORDER, DFLO, DVEC,
//         ANGLE, domCut }
function buildContext(name) {
  let nBoard, M, domFilter;
  if (name === 'N68') {
    nBoard = 68; M = 68;
    const bud2 = bfloor(68, 2);
    const lmax = bud2 - PLO12[M - 1]; // forced floor cutoff
    domFilter = v => v[2] <= 116 && isqrt24(v[2]) <= lmax;
  } else if (name === 'N69') {
    nBoard = 69; M = 69;
    domFilter = v => v[2] <= 80;
  } else if (name === 'N70') {
    nBoard = 70; M = 70;
    domFilter = v => v[2] <= 50;
  } else if (name === 'C1') {
    nBoard = 4; M = 8;
    domFilter = v => v[2] <= 2;
  } else if (name === 'C2') {
    nBoard = 6; M = 8;
    domFilter = v => v[2] <= 2;
  } else throw new Error('unknown context ' + name);

  const DOM = PRIM.filter(domFilter);
  const FLO = DOM.map(v => isqrt24(v[2]));
  const NP = DOM.length;
  const csize = NP - M;
  const TOT = FLO.reduce((a, b) => a + b, 0);
  if (DOM.reduce((a, v) => [a[0] + v[0], a[1] + v[1]], [0, 0]).some(x => x !== 0)) {
    throw new Error('domain not inverse-closed');
  }
  // descending flo order (ties: lexicographic vector, deterministic)
  const ORDER = [];
  for (let i = 0; i < NP; i++) ORDER.push(i);
  ORDER.sort((a, b) => FLO[b] - FLO[a] || DOM[a][0] - DOM[b][0] || DOM[a][1] - DOM[b][1]);
  // angle order (exact integer comparator; see angleCmp)
  const ANGLE = [];
  for (let i = 0; i < NP; i++) ANGLE.push(i);
  ANGLE.sort(angleCmpIdx(DOM));
  return { name, nBoard, M, NP, csize, DOM, FLO, TOT, ORDER, ANGLE };
}

function angleCmpIdx(DOM) {
  return (ia, ib) => angleCmp(DOM[ia], DOM[ib]);
}
// exact angle comparator for nonzero lattice vectors, angle in [0, 2pi)
function angleCmp(u, v) {
  const hu = (u[1] > 0 || (u[1] === 0 && u[0] > 0)) ? 0 : 1;
  const hv = (v[1] > 0 || (v[1] === 0 && v[0] > 0)) ? 0 : 1;
  if (hu !== hv) return hu - hv;
  const su = (hu === 0 ? (u[0] >= 0 ? 0 : 1) : (u[0] <= 0 ? 0 : 1));
  const sv = (hu === 0 ? (v[0] >= 0 ? 0 : 1) : (v[0] <= 0 ? 0 : 1));
  if (su !== sv) return su - sv;
  if (u[0] === 0) return 1;  // slope +infinity (last in cell)
  if (v[0] === 0) return -1;
  const c = u[1] * v[0] - v[1] * u[0];
  return c < 0 ? -1 : (c > 0 ? 1 : 0);
}

// ---------- exact integer circumcircle through verts[0] ----------
// P on the circle through 0, A, B  <=>  |P|^2*det + Dn*Px + En*Py == 0.
function circumInt(verts) {
  const v0 = verts[0];
  const n = verts.length;
  let Ax = 0, Ay = 0, foundA = false;
  for (let p = 1; p < n; p++) {
    const x = verts[p][0] - v0[0], y = verts[p][1] - v0[1];
    if (x !== 0 || y !== 0) { Ax = x; Ay = y; foundA = true; break; }
  }
  if (!foundA) return { cyc: false, deg: true };
  const a2 = Ax * Ax + Ay * Ay;
  let Bx = 0, By = 0, det = 0, foundB = false;
  for (let p = 1; p < n; p++) {
    const x = verts[p][0] - v0[0], y = verts[p][1] - v0[1];
    if ((x === 0 && y === 0) || (x === Ax && y === Ay)) continue;
    const d = Ax * y - Ay * x;
    if (d !== 0) { Bx = x; By = y; det = d; foundB = true; break; }
  }
  if (!foundB) return { cyc: false, deg: true }; // collinear
  const b2 = Bx * Bx + By * By;
  const Dn = Ay * b2 - By * a2;
  const En = Bx * a2 - Ax * b2;
  for (let p = 1; p < n; p++) {
    const x = verts[p][0] - v0[0], y = verts[p][1] - v0[1];
    if ((x === 0 && y === 0) || (x === Ax && y === Ay) || (x === Bx && y === By)) continue;
    if ((x * x + y * y) * det + Dn * x + En * y !== 0) return { cyc: false, deg: false };
  }
  return { cyc: true, deg: false };
}

// ---------- subcase decomposition ----------
function lengthClassVecs(ctx, L2) {
  const out = [];
  for (let i = 0; i < ctx.NP; i++) if (ctx.DOM[i][2] === L2) out.push(i);
  return out;
}

function decompose(ctx, windowHi) {
  // all multisets of nontrivial terms (j, L2), j >= 1, with
  // sum j*isqrt24(L2) <= windowHi. Complete cover (sound superset).
  const classes = [...new Set(ctx.DOM.map(v => v[2]))].sort((a, b) => a - b);
  const terms = [];
  for (const L2 of classes) {
    let j = 1;
    while (isqrt24(j * j * L2) <= windowHi) { terms.push([j, L2]); j++; }
  }
  const out = [];
  function rec(i, total, cur) {
    if (i === terms.length) {
      if (cur.length) out.push(cur.slice());
      return;
    }
    const [j, L2] = terms[i];
    const ex = j * isqrt24(L2);
    const maxmult = lengthClassVecs(ctx, L2).length;
    for (let m = 0; m <= maxmult && m * ex <= windowHi - total; m++) {
      for (let r = 0; r < m; r++) cur.push([j, L2]);
      rec(i + 1, total + m * ex, cur);
      for (let r = 0; r < m; r++) cur.pop();
    }
  }
  rec(0, 0, []);
  return [[]].concat(out); // t1 first
}

function subcaseLabel(sub) {
  if (!sub.length) return 't1';
  const c = { 1: 'u', 2: 'd', 5: 'q' };
  return sub.map(([j, L2]) => (c[L2] || ('L' + L2 + 'x')) + (j + 1)).join('+');
}

// assignments: distinct-direction assignments of the subcase terms.
// Each: { dirs: [domainIdx...], jmap: Map(domainIdx -> j), tv: [x, y] }
function buildAssignments(ctx, sub) {
  const groups = new Map();
  for (const t of sub) groups.set(t.join(','), { j: t[0], L2: t[1], mult: (groups.get(t.join(','))?.mult || 0) + 1 });
  const pools = [];
  for (const g of [...groups.values()].sort((a, b) => a.j - b.j || a.L2 - b.L2)) {
    const vecs = lengthClassVecs(ctx, g.L2);
    const combos = combinations(vecs.length, g.mult);
    pools.push(combos.map(c => ({ j: g.j, idxs: c.map(i => vecs[i]) })));
  }
  const out = [];
  function rec(pi, dirs, jmap, sx, sy) {
    if (pi === pools.length) {
      out.push({ dirs: dirs.slice(), jmap: new Map(jmap), tv: [sx, sy] });
      return;
    }
    for (const pick of pools[pi]) {
      let ok = true;
      for (const d of pick.idxs) if (jmap.has(d)) { ok = false; break; }
      if (!ok) continue;
      let nsx = sx, nsy = sy;
      for (const d of pick.idxs) { jmap.set(d, pick.j); nsx += pick.j * ctx.DOM[d][0]; nsy += pick.j * ctx.DOM[d][1]; }
      dirs.push(...pick.idxs);
      rec(pi + 1, dirs, jmap, nsx, nsy);
      dirs.length -= pick.idxs.length;
      for (const d of pick.idxs) jmap.delete(d);
    }
  }
  rec(0, [], new Map(), 0, 0);
  return out;
}

function combinations(n, k) {
  const out = [];
  if (k === 0) { out.push([]); return out; }
  const cur = [];
  function rec(start) {
    if (cur.length === k) { out.push(cur.slice()); return; }
    for (let i = start; i < n && n - i >= k - cur.length; i++) {
      cur.push(i);
      rec(i + 1);
      cur.pop();
    }
  }
  rec(0);
  return out;
}

// per-k subcase contexts: [{k, label, sub, extraLo, bound, req, assigns, nAssigns}]
function subcaseContexts(ctx, k) {
  const windowHi = bfloor(ctx.nBoard, k) - PLO12[ctx.M];
  const subs = decompose(ctx, windowHi);
  const out = [];
  for (const sub of subs) {
    const label = subcaseLabel(sub);
    // certified lower bound of extra*1e12: sum floor((t-1)|w|*1e12), the
    // published explore68 cost flo12(c^2*l2)
    const extraLo = sub.reduce((a, [j, L2]) => a + isqrt24(j * j * L2), 0);
    const bound = Math.floor((budgetNum(ctx.nBoard, k) * E12 - 408 * extraLo) / 408);
    if (bound > bfloor(ctx.nBoard, k)) throw new Error('bound exceeds budget');
    const req = ctx.TOT - bound;
    const assigns = buildAssignments(ctx, sub);
    if (!assigns.length) throw new Error('no assignments for ' + label);
    // unfiltered pinning count (published case-expansion datum): product of
    // C(classSize, run-length) over identical-term groups, no cross-group
    // distinct-direction filtering
    let casesUnfiltered = 1;
    const groups = new Map();
    for (const [j, L2] of sub) {
      const key = j + ',' + L2;
      groups.set(key, (groups.get(key) || 0) + 1);
    }
    for (const [key, mult] of groups) {
      const [, L2] = key.split(',').map(Number);
      casesUnfiltered *= Math.round(comb(lengthClassVecs(ctx, L2).length, mult));
    }
    out.push({ k, label, sub, extraLo, bound, req, assigns, nAssigns: assigns.length, casesUnfiltered });
  }
  return out;
}

function comb(n, k) {
  if (k === 0) return 1;
  if (k > n) return 0;
  let r = 1;
  for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1);
  return r;
}

// ---------- the core: complementary DFS for one subcase ----------
// Iterative, flat typed-array stack, checkpointable. Identical semantics
// to the published recursive version (take before skip; prune
// s + sufmax[i][rem] < req; leaf = assignment match + cyclicity).
function runSubcase(ctx, sc, opts) {
  const o = opts || {};
  const NP = ctx.NP, csize = ctx.csize;
  const ORDER = ctx.ORDER, DOM = ctx.DOM, FLO = ctx.FLO;
  const DFLO = new Float64Array(NP);
  const Dvx = new Int32Array(NP), Dvy = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    DFLO[i] = FLO[ORDER[i]];
    Dvx[i] = DOM[ORDER[i]][0];
    Dvy[i] = DOM[ORDER[i]][1];
  }
  const req = sc.req;
  // suffix-MAX table
  const sufmax = [];
  for (let i = 0; i <= NP; i++) sufmax.push(new Float64Array(csize + 2).fill(-Infinity));
  for (let i = 0; i <= NP; i++) sufmax[i][0] = 0;
  for (let i = NP - 1; i >= 0; i--) {
    for (let c = 1; c <= csize; c++) {
      const take = sufmax[i + 1][c - 1] + DFLO[i];
      const skip = sufmax[i + 1][c];
      sufmax[i][c] = take > skip ? take : skip;
    }
  }
  // assignment lookup: sx bitmap + exact (sx,sy) map
  const hasSx = new Uint8Array(16000);
  const tvMap = new Map();
  for (const a of sc.assigns) {
    hasSx[a.tv[0] + 8000] = 1;
    const key = (a.tv[0] + 8000) * 16000 + (a.tv[1] + 8000);
    if (!tvMap.has(key)) tvMap.set(key, []);
    tvMap.get(key).push(a);
  }
  const single = sc.nAssigns === 1 && sc.assigns[0].dirs.length === 0 &&
    sc.assigns[0].tv[0] === 0 && sc.assigns[0].tv[1] === 0;
  const ANGLE = ctx.ANGLE;
  const inE = new Uint8Array(NP);
  const vx = new Int32Array(NP + 2), vy = new Int32Array(NP + 2);
  let enumerated = 0, closed = 0, cyclic = 0, degenerate = 0;
  const cycHits = [];
  let timedOut = false;
  let calls = 0;

  function cyclicCheck(assign) {
    const jmap = assign.jmap;
    let x = 0, y = 0, nv = 0;
    vx[0] = 0; vy[0] = 0; nv = 1;
    for (let p = 0; p < NP; p++) {
      const idx = ANGLE[p];
      if (inE[idx]) continue;
      const mult = jmap.has(idx) ? jmap.get(idx) + 1 : 1;
      x += mult * DOM[idx][0];
      y += mult * DOM[idx][1];
      vx[nv] = x; vy[nv] = y; nv++;
    }
    if (x !== 0 || y !== 0) throw new Error('accumulation not closed');
    const verts = [];
    for (let j = 0; j < nv - 1; j++) verts.push([vx[j], vy[j]]);
    const r = circumInt(verts);
    if (r.deg) degenerate++;
    if (r.cyc) {
      cyclic++;
      const W = [];
      for (let p = 0; p < NP; p++) { const idx = ANGLE[p]; if (!inE[idx]) W.push(idx); }
      cycHits.push({ W, dirs: assign.dirs, jmap: [...assign.jmap.entries()] });
    }
  }

  function leaf(sx, sy) {
    enumerated++;
    if (single) {
      if (sx === 0 && sy === 0) { closed++; cyclicCheck(sc.assigns[0]); }
      return;
    }
    if (!hasSx[sx + 8000]) return;
    const cands = tvMap.get((sx + 8000) * 16000 + (sy + 8000));
    if (!cands) return;
    for (const a of cands) {
      let ok = true;
      for (const d of a.dirs) { if (inE[d]) { ok = false; break; } }
      if (!ok) continue;
      closed++;
      cyclicCheck(a);
    }
  }

  // flat stack
  const ST_I = new Int32Array(NP + 4), ST_CNT = new Int32Array(NP + 4);
  const ST_S = new Float64Array(NP + 4), ST_SX = new Int32Array(NP + 4), ST_SY = new Int32Array(NP + 4);
  const ST_STEP = new Uint8Array(NP + 4);
  let sp = 0;
  const fix = o.fix || [];
  const resume = o.resume || null;
  const ckptPath = o.ckptPath || null;
  const ckptEveryMs = o.ckptEveryMs || 30000;
  let priorMs = 0;
  const t0 = Date.now();
  const deadline = o.deadlineMs ? t0 + o.deadlineMs : null;

  function saveCkpt(elapsed) {
    if (!ckptPath) return;
    const frames = [];
    for (let t = 0; t < sp; t++) {
      frames.push([ST_I[t], ST_CNT[t], ST_S[t], ST_SX[t], ST_SY[t], ST_STEP[t]]);
    }
    const obj = { k: sc.k, label: sc.label, fix, frames, enumerated, closed, cyclic, degenerate, cycHits, elapsedMs: elapsed };
    const tmp = ckptPath + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(obj));
    fs.renameSync(tmp, ckptPath);
  }

  if (resume) {
    priorMs = resume.elapsedMs || 0;
    for (const fr of resume.frames) {
      ST_I[sp] = fr[0]; ST_CNT[sp] = fr[1]; ST_S[sp] = fr[2]; ST_SX[sp] = fr[3]; ST_SY[sp] = fr[4]; ST_STEP[sp] = fr[5];
      sp++;
    }
    enumerated = resume.enumerated; closed = resume.closed; cyclic = resume.cyclic;
    degenerate = resume.degenerate || 0;
    for (const h of (resume.cycHits || [])) cycHits.push(h);
    for (const i of (resume.fix || [])) inE[ORDER[i]] = 1;
    // frames at step 1 have their element IN E
    for (let t = 0; t < sp; t++) if (ST_STEP[t] === 1) inE[ORDER[ST_I[t]]] = 1;
  } else {
    let s = 0, sx = 0, sy = 0;
    for (const i of fix) {
      const j = ORDER[i];
      inE[j] = 1;
      s += DFLO[i]; sx += Dvx[i]; sy += Dvy[i];
    }
    ST_I[0] = fix.length ? fix[fix.length - 1] + 1 : 0;
    ST_CNT[0] = fix.length; ST_S[0] = s; ST_SX[0] = sx; ST_SY[0] = sy; ST_STEP[0] = 0;
    sp = 1;
  }
  let lastCkpt = t0;
  while (sp > 0) {
    if ((++calls & 0xfffff) === 0) {
      const now = Date.now();
      if (deadline && now > deadline) { timedOut = true; break; }
      if (ckptPath && now - lastCkpt > ckptEveryMs) { lastCkpt = now; saveCkpt(now - t0 + priorMs); }
    }
    const t = sp - 1;
    if (ST_STEP[t] === 0) {
      ST_STEP[t] = 1;
      if (ST_CNT[t] === csize) { leaf(ST_SX[t], ST_SY[t]); sp--; continue; }
      if (ST_I[t] >= NP) { sp--; continue; }
      const rem = csize - ST_CNT[t];
      if (ST_S[t] + sufmax[ST_I[t]][rem] < req) { sp--; continue; }
      const i = ST_I[t];
      const j = ORDER[i];
      inE[j] = 1;
      ST_I[t + 1] = i + 1; ST_CNT[t + 1] = ST_CNT[t] + 1;
      ST_S[t + 1] = ST_S[t] + DFLO[i]; ST_SX[t + 1] = ST_SX[t] + Dvx[i]; ST_SY[t + 1] = ST_SY[t] + Dvy[i];
      ST_STEP[t + 1] = 0;
      sp++;
    } else if (ST_STEP[t] === 1) {
      ST_STEP[t] = 2;
      inE[ORDER[ST_I[t]]] = 0;
      ST_I[t + 1] = ST_I[t] + 1; ST_CNT[t + 1] = ST_CNT[t];
      ST_S[t + 1] = ST_S[t]; ST_SX[t + 1] = ST_SX[t]; ST_SY[t + 1] = ST_SY[t];
      ST_STEP[t + 1] = 0;
      sp++;
    } else {
      sp--;
    }
  }
  const elapsed = Date.now() - t0 + priorMs;
  if (timedOut && ckptPath) {
    saveCkpt(elapsed);
    return { enumerated, closed, cyclic, degenerate, cycHits, ms: elapsed, timedOut, ckpt: ckptPath };
  }
  for (const i of fix) inE[ORDER[i]] = 0;
  return { enumerated, closed, cyclic, degenerate, cycHits, ms: elapsed, timedOut };
}

function runChunk(ctx, sc, capMs, extra) {
  const ex = extra || {};
  const r = runSubcase(ctx, sc, { deadlineMs: capMs, resume: ex.resume, ckptPath: ex.ckptPath, ckptEveryMs: ex.ckptEveryMs });
  const rec = { k: sc.k, label: sc.label, fix: [], enumerated: r.enumerated, closed: r.closed, cyclic: r.cyclic, degenerate: r.degenerate, ms: r.ms, nAssigns: sc.nAssigns, extraLo: sc.extraLo, req: sc.req, timedOut: r.timedOut };
  if (r.ckpt) rec.ckpt = r.ckpt;
  return rec;
}
function ckptPathFor(appendf, k, label) {
  const dir = path.join(path.dirname(path.resolve(appendf)), 'ckpt');
  fs.mkdirSync(dir, { recursive: true });
  return path.join(dir, `k${k}_${label.replace(/[^A-Za-z0-9+]/g, '_')}_whole.json`);
}

// ---------- records ----------
function readDone(appendf) {
  const done = new Map();  // "k|label" -> last non-timeout record
  const all = new Map();   // "k|label" -> last record (incl. timeouts)
  for (const f of String(appendf).split(',')) {
    if (!f) continue;
    let lines;
    try { lines = fs.readFileSync(f, 'utf8').split('\n'); } catch (e) { continue; }
    for (const line of lines) {
      if (!line.trim()) continue;
      let r;
      try { r = JSON.parse(line); } catch (e) { continue; } // torn parallel writes
      if (!r || typeof r.k === 'undefined' || typeof r.label !== 'string') continue;
      const key = r.k + '|' + r.label;
      all.set(key, r);
      if (!r.timedOut) done.set(key, r);
    }
  }
  return { all, done };
}

// ---------- n=68 constants check ----------
function n68Consts() {
  const ctx = buildContext('N68');
  const bud = { 2: bfloor(68, 2), 3: bfloor(68, 3), 4: bfloor(68, 4) };
  const checks = [];
  const eq = (name, a, b) => checks.push([name, a === b, a, b]);
  eq('P(68)', PLO12[68], 261870156704656);
  eq('P(69)', PLO12[69], 267701108599501);
  eq('BUD_2', bud[2], 266828431372549);
  eq('BUD_3', bud[3], 266242647058823);
  eq('BUD_4', bud[4], 265656862745098);
  eq('m>=69 margin', PLO12[69] - bud[2], 872677226952);
  eq('window k4', bud[4] - PLO12[68], 3786706040442);
  eq('window k3', bud[3] - PLO12[68], 4372490354167);
  eq('window k2', bud[2] - PLO12[68], 4958274667893);
  eq('Lmax = BUD_2 - P(67)', bud[2] - PLO12[67], 10789226562738);
  eq('flo12(116)', isqrt24(116), 10770329614269);
  eq('flo12(117)', isqrt24(117), 10816653826391);
  eq('domain size', ctx.NP, 224);
  eq('csize', ctx.csize, 156);
  // domain forcing: flo12(117) > Lmax excludes length^2 >= 117
  eq('forcing 117', isqrt24(117) > bud[2] - PLO12[67], true);
  // no primitive vector in (116, 122); 117 = 81+36 gcd 3, 121 = 121+0 gcd 11,
  // 118..120 have no / only nonprimitive representations
  const gap = PRIM.filter(v => v[2] > 116 && v[2] < 122);
  eq('no primitive in (116,122)', gap.length, 0);
  const tstr = {};
  for (const k of [4, 3, 2]) {
    const subs = subcaseContexts(ctx, k);
    tstr[k] = {
      nonempty: subs.length - 1,
      casesUnfiltered: subs.filter(s => s.sub.length).reduce((a, s) => a + s.casesUnfiltered, 0) + 1,
      assignsValid: subs.reduce((a, s) => a + s.nAssigns, 0),
    };
  }
  eq('k4 t-structures (nonempty)', tstr[4].nonempty, 17);
  eq('k3 t-structures (nonempty)', tstr[3].nonempty, 31);
  eq('k2 t-structures (nonempty)', tstr[2].nonempty, 43);
  eq('k4 case expansion', tstr[4].casesUnfiltered, 197);
  eq('k3 case expansion', tstr[3].casesUnfiltered, 432);
  eq('k2 case expansion', tstr[2].casesUnfiltered, 856);
  eq('k4 valid assignments', tstr[4].assignsValid, 193);
  eq('k3 valid assignments', tstr[3].assignsValid, 408);
  eq('k2 valid assignments', tstr[2].assignsValid, 816);
  const bad = checks.filter(c => !c[1]);
  return { ctx, checks, ok: bad.length === 0, bad, bud };
}

// ---------- CLI ----------
function parseArgs(argv) {
  const opts = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const key = a.slice(2);
      const next = argv[i + 1];
      if (next !== undefined && !next.startsWith('--')) { opts[key] = next; i++; }
      else opts[key] = true;
    } else opts._.push(a);
  }
  for (const key of ['k', 'budget', 'cap']) if (opts[key] !== undefined) opts[key] = Number(opts[key]);
  return opts;
}


// =====================================================================
// NEW PART (0145z long-lane session): n=67 direction-window closure
// precomputation + m=68-on-67-board self-contained exclusion + exact
// enumeration counting (class-vector counter) + n=66..62 projections.
//
// Provenance: everything above this marker is the published K2545 engine
// n68_closure.js (git blob f1f207f0d972052977db575b9f52adf888018814)
// verbatim, minus its CLI main() (the regression tables N70/N69/CONTROL
// and the n68Consts checks are re-exposed below, copied verbatim).
//
// n=67 closure structure (s = 66):
//   (1) m >= 69 excluded by the counting side: P(69) = 267701108599501 >
//       BUD_2(67) = 262828431372549 (margin 4872677226952, 1e-12 exact).
//   (2) m = 68 on the 67-board: window_k = BUD_k(67) - P(68) is
//       NEGATIVE for k=4 (-213293959558 => excluded analytically) and
//       372490354167 / 958274667893 for k=3/k=2 (both < 1e12 => the
//       t-structure decompose yields the single subcase t1; the terms
//       need isqrt24(L2) <= window < 1e12 and no L2 >= 1 qualifies).
//       Domain forcing Lmax = BUD_2(67) - P(67) = 6789226562738 gives
//       len^2 <= 41 (88 elements, csize 20; next primitives at 50).
//       Both subcases are run COMPLETELY by RUNX68. This makes the
//       m >= 68 exclusion self-contained (independent of the
//       monotonicity route via K2545 maxCircle(68) < 68, which is also
//       available and agrees).
//   (3) m = 67: window_k = BUD_k(67) - P(67) = 5617657935287 /
//       6203442249012 / 6789226562738 (k=4/3/2), all > 1, so every k
//       carries t-subcases. Domain forcing Lmax = BUD_2(67) - P(66)
//       = 12620178457583 gives len^2 <= 157 (304 elements, csize 237;
//       flo12(157) = 12529964086141 <= Lmax < flo12(169) = 13000000000000,
//       no primitive in (157,169) => clean boundary). The full m=67
//       enumeration is the whale: this kit computes the EXACT
//       per-subcase enumeration counts by the class-vector counter
//       XCOUNT (no DFS), validates it against the published n=68/n=69/
//       n=70 values, and projects the wall time.
//
// XCOUNT exactness argument (why class-vector counting reproduces the
// DFS leaf count): the published complement DFS enumerates exactly
//   { E subset of DOM : |E| = csize, sum flo(E) >= req }
// because (a) ORDER is by descending flo, so sufmax[i][1] = DFLO[i]
// exactly, hence the last take passes the prune with equality and every
// enumerated leaf has sum >= req; and (b) any E with sum >= req passes
// every ancestor prune since sufmax[i][rem] >= the actual remaining sum.
// The leaf count is assignment-independent (only `closed` depends on the
// pinned assignment), so one XCOUNT per (k, subcase) equals the published
// per-subcase `enumerated`. Counting element subsets by length class:
//   count = sum over (n_L2) with sum n = csize, sum n*flo >= req, of
//           prod C(mult_L2, n_L2)
// computed by a class-level DFS with two-sided suffix aggregation
// (if sum + sufmin >= req the whole tail g[i][rem] counts; if
//  sum + sufmax < req the branch is dead). Exact, BigInt, no sampling.
// =====================================================================

// ---------- bigger primitive pool for projection contexts ----------
// PRIM (rmax 14) is complete up to len2 = 196 (any vector with len2 <= 196
// has coords <= 14). The n=67 domain (len2 <= 157) is therefore complete
// in PRIM. Projection contexts below n=66 need larger cutoffs, so a
// second pool PRIM2 (rmax 26, complete up to len2 = 676) is used there.
// PLO12B must agree with PLO12 on every index valid in both pools.
const PRIM2 = buildPrimitives(26);
const PLO12B = [0];
{
  let s = 0;
  for (const v of PRIM2) { s += isqrt24(v[2]); PLO12B.push(s); }
}
function prim2CompleteCount() {
  // number of leading entries of PRIM2 that are provably complete:
  // all primitives with len2 <= 676 (coords <= 26)
  let c = 0;
  for (const v of PRIM2) { if (v[2] <= 676) c++; else break; }
  return c;
}

// ---------- generalized contexts ----------
// ctxN(name): N67 (nBoard=67, M=67), N67X68 (nBoard=67, M=68),
// PROJnn (nBoard=M=nn for nn in 66..62). Domain forcing always via
// Lmax = BUD_2(nBoard) - P(M-1) with the direct flo comparison.
function ctxN(name) {
  let nBoard, M;
  const m = name.match(/^PROJ(\d+)$/);
  if (name === 'N67') { nBoard = 67; M = 67; }
  else if (name === 'N67X68') { nBoard = 67; M = 68; }
  else if (m) { nBoard = Number(m[1]); M = nBoard; }
  else throw new Error('unknown context ' + name);
  const bud2 = bfloor(nBoard, 2);
  const lmax = bud2 - PLO12B[M - 1];
  let cut = 0;
  for (const v of PRIM2) {
    if (v[2] > 676) break; // beyond PRIM2 completeness
    if (isqrt24(v[2]) <= lmax) cut = Math.max(cut, v[2]);
  }
  const domFilter = v => v[2] <= cut && isqrt24(v[2]) <= lmax;
  const DOM = PRIM2.filter(domFilter);
  if (DOM.reduce((a, v) => [a[0] + v[0], a[1] + v[1]], [0, 0]).some(x => x !== 0)) {
    throw new Error('domain not inverse-closed');
  }
  const FLO = DOM.map(v => isqrt24(v[2]));
  const NP = DOM.length;
  const csize = NP - M;
  const TOT = FLO.reduce((a, b) => a + b, 0);
  const ORDER = [];
  for (let i = 0; i < NP; i++) ORDER.push(i);
  ORDER.sort((a, b) => FLO[b] - FLO[a] || DOM[a][0] - DOM[b][0] || DOM[a][1] - DOM[b][1]);
  const ANGLE = [];
  for (let i = 0; i < NP; i++) ANGLE.push(i);
  ANGLE.sort(angleCmpIdx(DOM));
  // boundary cleanliness: no primitive strictly between cut and the
  // next flo above lmax
  const nexts = PRIM2.filter(v => v[2] > cut && v[2] <= 676).sort((a, b) => a[2] - b[2]);
  const nextL2 = nexts.length ? nexts[0][2] : null;
  const clean = nextL2 === null || isqrt24(nextL2) > lmax;
  return { name, nBoard, M, NP, csize, DOM, FLO, TOT, ORDER, ANGLE,
           lmax, cut, nextL2, clean, bud2 };
}

// ---------- BigInt binomial ----------
function bigC(n, k) {
  if (k < 0 || k > n) return 0n;
  if (k === 0 || k === n) return 1n;
  let r = 1n;
  const N = BigInt(n);
  for (let i = 0n; i < BigInt(k); i++) r = r * (N - i) / (i + 1n);
  return r;
}

// ---------- class-vector counter (XCOUNT) ----------
// Exact #{E subset of DOM : |E| = csize, sum flo(E) >= sc.req}.
// Returns { count: BigInt, nodes }.
function xcount(ctx, sc, nodeCap) {
  const classMap = new Map();
  for (let i = 0; i < ctx.NP; i++) {
    const L2 = ctx.DOM[i][2];
    let c = classMap.get(L2);
    if (!c) { c = { flo: ctx.FLO[i], mult: 0 }; classMap.set(L2, c); }
    c.mult++;
  }
  // PIN REMOVAL (2026-12-17 census crosscheck fix): the t-structure pins one
  // DISTINCT domain vector per sub item (sc.sub = [[c,l2],...]); pinned
  // vectors are not available to the free set F. The published semantics
  // (runCasePruned / xr2Count: fd = dom \ pinned) remove them from the
  // enumeration domain. Without this, E may contain a pinned vector, i.e. F
  // may reuse it, overcounting by T(l2) = #{F subset dom\{v}: |F|=m,
  // sumFlo(F) <= BUD_k - flo(l2)} per assignment. At n<=68 that term equals
  // the m=n+1 enumeration, which lemma P excludes (0), so XCHECK68/69/70
  // are unchanged; at n=67 it is the run68 count (k2: 23142, k3: 518) and
  // only single-pin c=1 subcases expose it (multi-pin extra terms are 0
  // because in-budget sets contain every available unit).
  const pinByClass = new Map();
  for (const it of (sc.sub || [])) pinByClass.set(it[1], (pinByClass.get(it[1]) || 0) + 1);
  for (const [L2, p] of pinByClass) {
    const cl = classMap.get(L2);
    if (!cl || cl.mult < p) return { count: 0n, nodes: 0 }; // vacuous guard
    cl.mult -= p;
  }
  const CL = [...classMap.values()].sort((a, b) => b.flo - a.flo); // flo descending
  const nc = CL.length;
  const cs = ctx.csize;
  const cap = new Array(nc + 1).fill(0);
  for (let i = nc - 1; i >= 0; i--) cap[i] = cap[i + 1] + CL[i].mult;
  if (cap[0] < cs) return { count: 0n, nodes: 0 }; // cannot even fill E
  // g[i][r] = number of element-level choices of r elements from classes i..
  const g = new Array(nc + 1);
  g[nc] = [1n];
  for (let i = nc - 1; i >= 0; i--) {
    const mult = CL[i].mult;
    const Ctab = new Array(mult + 1);
    for (let n = 0; n <= mult; n++) Ctab[n] = bigC(mult, n);
    const next = g[i + 1];
    const rmaxI = Math.min(cs, cap[i]);
    const row = new Array(rmaxI + 1).fill(0n);
    for (let r = 0; r <= rmaxI; r++) {
      let acc = 0n;
      const nmax = Math.min(mult, r);
      for (let n = 0; n <= nmax; n++) {
        const rem = r - n;
        const gv = rem < next.length ? next[rem] : 0n;
        if (gv !== 0n) acc += Ctab[n] * gv;
      }
      row[r] = acc;
    }
    g[i] = row;
  }
  // sufmax[i][r] / sufmin[i][r] over r = 0..min(cs, cap[i])
  const sufmax = new Array(nc + 1).fill(null);
  const sufmin = new Array(nc + 1).fill(null);
  sufmax[nc] = [0]; sufmin[nc] = [0];
  for (let i = nc - 1; i >= 0; i--) {
    const mult = CL[i].mult, flo = CL[i].flo;
    const nmx = sufmax[i + 1], nmn = sufmin[i + 1];
    const rmaxI = Math.min(cs, cap[i]);
    const mx = new Array(rmaxI + 1).fill(0);
    const mn = new Array(rmaxI + 1).fill(0);
    for (let r = 0; r <= rmaxI; r++) {
      let best = -Infinity, bestMin = Infinity;
      const tmax = Math.min(mult, r);
      for (let t = Math.max(0, r - cap[i + 1]); t <= tmax; t++) {
        const rem = r - t;
        const v = t * flo + (rem === 0 ? 0 : nmx[rem]);
        if (v > best) best = v;
        const w = t * flo + (rem === 0 ? 0 : nmn[rem]);
        if (w < bestMin) bestMin = w;
      }
      mx[r] = best; mn[r] = bestMin;
    }
    sufmax[i] = mx; sufmin[i] = mn;
  }
  const req = sc.req;
  let nodes = 0;
  const capN = nodeCap || Infinity;
  let aborted = false;
  function rec(i, rem, sum) {
    if (aborted) return 0n;
    if (++nodes > capN) { aborted = true; return 0n; }
    if (rem === 0) return 1n; // caller guarantees sum >= req here
    if (rem > cap[i]) return 0n;
    if (sum + sufmin[i][rem] >= req) return g[i][rem];
    if (sum + sufmax[i][rem] < req) return 0n;
    const mult = CL[i].mult, flo = CL[i].flo;
    const tmax = Math.min(mult, rem);
    let acc = 0n;
    for (let t = Math.max(0, rem - cap[i + 1]); t <= tmax; t++) {
      const s2 = sum + t * flo;
      const rem2 = rem - t;
      if (rem2 === 0) { if (s2 >= req) acc += bigC(mult, t); continue; }
      if (s2 + sufmin[i + 1][rem2] >= req) { acc += bigC(mult, t) * g[i + 1][rem2]; continue; }
      if (s2 + sufmax[i + 1][rem2] < req) continue;
      acc += bigC(mult, t) * rec(i + 1, rem2, s2);
    }
    return acc;
  }
  const count = rec(0, cs, 0);
  return { count, nodes, aborted };
}

// ---------- subcaseContexts wrapper for wide windows ----------
// At n=67 the wider windows produce t-structures that need more distinct
// directions from one length class than the class contains (e.g. u2x4+u3
// needs 5 distinct directions of len^2 = 1 but only 4 exist). Such a
// subcase is VACUOUS: its premise is unsatisfiable, no W realizes it, and
// dropping it is sound (it contributes nothing to any enumeration).
// The published engine threw an error here (never triggered at n<=68).
// The published engine threw an error here (never triggered at n<=68).
// subcaseContexts itself throws on the first vacuous subcase, so a
// non-throwing re-implementation (logic copied verbatim from the
// published subcaseContexts, minus the `throw` on empty assignments)
// is used to enumerate ALL subcases and classify them.
function subcaseContextsSafe(ctx, k) {
  const windowHi = bfloor(ctx.nBoard, k) - PLO12[ctx.M];
  const subs = decompose(ctx, windowHi);
  const out = [];
  for (const sub of subs) {
    const label = subcaseLabel(sub);
    const extraLo = sub.reduce((a, [j, L2]) => a + isqrt24(j * j * L2), 0);
    const bound = Math.floor((budgetNum(ctx.nBoard, k) * E12 - 408 * extraLo) / 408);
    if (bound > bfloor(ctx.nBoard, k)) throw new Error('bound exceeds budget');
    const req = ctx.TOT - bound;
    const assigns = buildAssignments(ctx, sub);
    let casesUnfiltered = 1;
    const groups = new Map();
    for (const [j, L2] of sub) {
      const key = j + ',' + L2;
      groups.set(key, (groups.get(key) || 0) + 1);
    }
    for (const [key, mult] of groups) {
      const [, L2] = key.split(',').map(Number);
      casesUnfiltered *= Math.round(comb(lengthClassVecs(ctx, L2).length, mult));
    }
    out.push({ k, label, sub, extraLo, bound, req, assigns, nAssigns: assigns.length, casesUnfiltered });
  }
  return out;
}
function subcaseContextsN(ctx, k) {
  const subs = subcaseContextsSafe(ctx, k);
  const live = [];
  const vacuous = [];
  for (const sc of subs) {
    if (sc.assigns.length === 0) vacuous.push(sc.label);
    else live.push(sc);
  }
  return { live, vacuous };
}

// ---------- n=67 constants check ----------
function n67Consts() {
  const checks = [];
  const eq = (name, a, b) => checks.push([name, a === b, a, b]);
  eq('P(66)', PLO12[66], 250208252914966);
  eq('P(67)', PLO12[67], 256039204809811);
  eq('P(68)', PLO12[68], 261870156704656);
  eq('P(69)', PLO12[69], 267701108599501);
  eq('PLO12B agrees (0..72)', (() => { for (let i = 0; i <= 72; i++) if (PLO12B[i] !== PLO12[i]) return false; return true; })(), true);
  eq('BUD_2(67)', bfloor(67, 2), 262828431372549);
  eq('BUD_3(67)', bfloor(67, 3), 262242647058823);
  eq('BUD_4(67)', bfloor(67, 4), 261656862745098);
  eq('m>=69 margin', PLO12[69] - bfloor(67, 2), 4872677226952);
  const c67 = ctxN('N67');
  eq('N67 domain cutoff', c67.cut, 157);
  eq('N67 domain size', c67.NP, 304);
  eq('N67 csize', c67.csize, 237);
  eq('N67 clean boundary', c67.clean, true);
  eq('N67 next L2', c67.nextL2, 169);
  eq('flo12(157) <= Lmax', isqrt24(157) <= c67.lmax, true);
  eq('flo12(169) > Lmax', isqrt24(169) > c67.lmax, true);
  eq('no primitive in (157,169)', PRIM.filter(v => v[2] > 157 && v[2] < 169).length, 0);
  eq('window k4 (m=67)', bfloor(67, 4) - PLO12[67], 5617657935287);
  eq('window k3 (m=67)', bfloor(67, 3) - PLO12[67], 6203442249012);
  eq('window k2 (m=67)', bfloor(67, 2) - PLO12[67], 6789226562738);
  const cx = ctxN('N67X68');
  eq('X68 window k4 negative', bfloor(67, 4) - PLO12[68] < 0, true);
  eq('X68 window k3', bfloor(67, 3) - PLO12[68], 372490354167);
  eq('X68 window k2', bfloor(67, 2) - PLO12[68], 958274667893);
  eq('X68 domain cutoff', cx.cut, 41);
  eq('X68 domain size', cx.NP, 88);
  eq('X68 csize', cx.csize, 20);
  eq('X68 clean boundary', cx.clean, true);
  eq('X68 next L2', cx.nextL2, 50);
  eq('no primitive in (41,50)', PRIM.filter(v => v[2] > 41 && v[2] < 50).length, 0);
  const bad = checks.filter(c => !c[1]);
  return { checks, ok: bad.length === 0, bad, c67, cx };
}

// ---------- K2545 published per-subcase enumerated (94) ----------
// from research/experiments/circle-68-direction-window-closure-2150z-20261216/output/log.json
// (kit commit 27f68858, AGGREGATE allPass=true, totals 29690122434)
const K2545_REF = {'2|L10x2': 979090, '2|L13x2': 127484, '2|L17x2': 9814, '2|d2': 443210780, '2|d2+L10x2': 518, '2|d2+d2': 3835442, '2|d2+d2+d2': 6678, '2|d2+d3': 6678, '2|d2+q2': 114044, '2|d3': 3835442, '2|d4': 6678, '2|q2': 31476120, '2|q2+q2': 966, '2|q3': 966, '2|t1': 21633731990, '2|u2': 1462653674, '2|u2+L10x2': 7574, '2|u2+L13x2': 518, '2|u2+d2': 16975752, '2|u2+d2+d2': 38444, '2|u2+d2+q2': 518, '2|u2+d3': 38444, '2|u2+q2': 787724, '2|u2+u2': 70976710, '2|u2+u2+d2': 328748, '2|u2+u2+d2+d2': 70, '2|u2+u2+d3': 70, '2|u2+u2+q2': 6678, '2|u2+u2+u2': 1661170, '2|u2+u2+u2+d2': 1750, '2|u2+u2+u2+u2': 23142, '2|u2+u2+u3': 23142, '2|u2+u3': 1661170, '2|u2+u3+d2': 1750, '2|u2+u4': 23142, '2|u3': 70976710, '2|u3+d2': 328748, '2|u3+d2+d2': 70, '2|u3+d3': 70, '2|u3+q2': 6678, '2|u3+u3': 23142, '2|u4': 1661170, '2|u4+d2': 1750, '2|u5': 23142, '3|L10x2': 66108, '3|L13x2': 7574, '3|L17x2': 70, '3|d2': 70976710, '3|d2+d2': 328748, '3|d2+d2+d2': 70, '3|d2+d3': 70, '3|d2+q2': 6678, '3|d3': 328748, '3|d4': 70, '3|q2': 3876658, '3|t1': 4609269082, '3|u2': 265230748, '3|u2+L10x2': 70, '3|u2+d2': 1661170, '3|u2+d2+d2': 1750, '3|u2+d3': 1750, '3|u2+q2': 38444, '3|u2+u2': 8564552, '3|u2+u2+d2': 23142, '3|u2+u2+q2': 70, '3|u2+u2+u2': 127484, '3|u2+u2+u2+u2': 518, '3|u2+u2+u3': 518, '3|u2+u3': 127484, '3|u2+u4': 518, '3|u3': 8564552, '3|u3+d2': 23142, '3|u3+q2': 70, '3|u3+u3': 518, '3|u4': 127484, '3|u5': 518, '4|L10x2': 2198, '4|L13x2': 70, '4|d2': 8564552, '4|d2+d2': 23142, '4|d2+q2': 70, '4|d3': 23142, '4|q2': 328748, '4|t1': 926267228, '4|u2': 37872664, '4|u2+d2': 127484, '4|u2+q2': 1750, '4|u2+u2': 979090, '4|u2+u2+d2': 518, '4|u2+u2+u2': 7574, '4|u2+u3': 7574, '4|u3': 979090, '4|u3+d2': 518, '4|u4': 7574};

// ---------- K2542/K2541 published enumerated (regression refs) ----------
const N69_REF = {
  '4|t1': 1920600, '4|u2': 28056, '4|d2': 2408,
  '3|t1': 19062520, '3|u2': 388824, '3|d2': 45640,
  '3|q2': 616, '3|u2+d2': 56, '3|u2+u2': 2408, '3|u3': 2408,
  '2|t1': 130842848, '2|u2': 4005432, '2|d2': 733736,
  '2|d2+d2': 616, '2|d3': 616, '2|q2': 12152,
  '2|u2+d2': 6552, '2|u2+u2': 45640, '2|u2+u2+u2': 56,
  '2|u2+u3': 56, '2|u3': 45640, '2|u4': 56,
};
const N70_REF = { '4|t1': 28, '3|t1': 4740, '2|t1': 122288, '2|u2': 476 };

// ---------- new CLI ----------
function main67() {
  const argv = process.argv.slice(2);
  const mode = argv[0] || 'LIST67';
  const opts = parseArgs(argv.slice(1));

  if (mode === 'LIST67') {
    const c = n67Consts();
    for (const [name, ok, a, b] of c.checks) {
      console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: ${a}${ok ? '' : ' (expect ' + b + ')'}`);
    }
    if (!c.ok) { process.exitCode = 1; return; }
    for (const [ctxName, kset] of [['N67', [4, 3, 2]], ['N67X68', [3, 2]]]) {
      const ctx = ctxName === 'N67' ? c.c67 : c.cx;
      for (const k of kset) {
        const win = bfloor(ctx.nBoard, k) - PLO12[ctx.M];
        if (win < 0) { console.log(`${ctxName} k=${k}: window negative (${win}) — excluded analytically`); continue; }
        const { live, vacuous } = subcaseContextsN(ctx, k);
        const cases = live.reduce((a, s) => a + s.nAssigns, 0);
        console.log(`${ctxName} k=${k}: window=${win} ${live.length} live subcases, ${cases} assignments, ${vacuous.length} vacuous`);
        console.log('  live: ' + live.map(s => s.label).join(' '));
        if (vacuous.length) console.log('  vacuous: ' + vacuous.join(' '));
      }
    }
    return;
  }

  if (mode === 'XCHECK68') {
    // class-vector counter vs the published K2545 per-subcase values
    const c = n68Consts();
    if (!c.ok) { console.log('N68 CONSTS FAIL'); process.exitCode = 1; return; }
    const ctx = c.ctx;
    let pass = 0, bad = 0, nodesTot = 0;
    const t0 = Date.now();
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(ctx, k)) {
        const key = k + '|' + sc.label;
        const ref = K2545_REF[key];
        if (ref === undefined) { console.log(`FAIL ${key}: not in reference`); bad++; continue; }
        const r = xcount(ctx, sc);
        nodesTot += r.nodes;
        const ok = r.count === BigInt(ref);
        console.log(`${ok ? 'PASS' : 'FAIL'} XCHECK68 ${key}: xcount=${r.count} ref=${ref} nodes=${r.nodes}`);
        ok ? pass++ : bad++;
      }
    }
    const refKeys = Object.keys(K2545_REF).length;
    console.log(`XCHECK68: pass=${pass} bad=${bad} refKeys=${refKeys} nodes=${nodesTot} ms=${Date.now() - t0}`);
    process.exitCode = bad ? 1 : 0;
    return;
  }

  if (mode === 'XCHECK69') {
    // class-vector counter vs the published n=69 (K2542/2105z) and n=70
    // (K2541) enumerated values
    let pass = 0, bad = 0;
    const ctx69 = buildContext('N69');
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(ctx69, k)) {
        const key = k + '|' + sc.label;
        const ref = N69_REF[key];
        if (ref === undefined) { console.log(`FAIL XCHECK69 ${key}: UNEXPECTED SUBCASE`); bad++; continue; }
        const r = xcount(ctx69, sc);
        const ok = r.count === BigInt(ref);
        console.log(`${ok ? 'PASS' : 'FAIL'} XCHECK69 ${key}: xcount=${r.count} ref=${ref}`);
        ok ? pass++ : bad++;
      }
    }
    const ctx70 = buildContext('N70');
    for (const key of Object.keys(N70_REF)) {
      const [k, label] = key.split('|');
      const sc = subcaseContexts(ctx70, Number(k)).find(s => s.label === label);
      const r = xcount(ctx70, sc);
      const ok = r.count === BigInt(N70_REF[key]);
      console.log(`${ok ? 'PASS' : 'FAIL'} XCHECK70 ${key}: xcount=${r.count} ref=${N70_REF[key]}`);
      ok ? pass++ : bad++;
    }
    const n69Keys = Object.keys(N69_REF).length;
    console.log(`XCHECK69: pass=${pass} bad=${bad} (n69 table ${n69Keys} + n70 ${Object.keys(N70_REF).length})`);
    process.exitCode = bad ? 1 : 0;
    return;
  }

  if (mode === 'RUNX68') {
    // m=68 on the 67-board: full DFS runs of the k=3/k=2 t1 subcases and
    // the k=4 t1 run (window negative: the run must report closed=0,
    // machine-checking the analytic exclusion)
    const c = n67Consts();
    if (!c.ok) { console.log('N67 CONSTS FAIL'); process.exitCode = 1; return; }
    const ctx = c.cx;
    let pass = 0, bad = 0;
    for (const k of [4, 3, 2]) {
      const win = bfloor(67, k) - PLO12[68];
      const { live, vacuous } = subcaseContextsN(ctx, k);
      const labels = live.map(s => s.label).join(' ');
      const okLabels = (k === 4 || k === 3 || k === 2) && labels === 't1' && vacuous.length === 0;
      console.log(`${okLabels ? 'PASS' : 'FAIL'} RUNX68 k=${k}: window=${win} subcases=[${labels}] vacuous=${vacuous.length}`);
      okLabels ? pass++ : bad++;
      if (!okLabels) continue;
      for (const sc of live) {
        const r = runSubcase(ctx, sc, {});
        const ok = r.cyclic === 0;
        console.log(`${ok ? 'PASS' : 'FAIL'} RUNX68 k=${k}|${sc.label}: ${r.enumerated}/${r.closed}/${r.cyclic} deg=${r.degenerate} (${r.ms}ms)`);
        ok ? pass++ : bad++;
        const xc = xcount(ctx, sc);
        const okx = xc.count === BigInt(r.enumerated);
        console.log(`${okx ? 'PASS' : 'FAIL'} RUNX68 k=${k}|${sc.label} xcount cross: ${xc.count} vs ${r.enumerated}`);
        okx ? pass++ : bad++;
      }
    }
    console.log(`RUNX68: pass=${pass} bad=${bad}`);
    process.exitCode = bad ? 1 : 0;
    return;
  }

  if (mode === 'PROJ67') {
    // exact per-subcase enumeration counts for the m=67 whale via XCOUNT
    const c = n67Consts();
    if (!c.ok) { console.log('N67 CONSTS FAIL'); process.exitCode = 1; return; }
    const ctx = c.c67;
    const out = { meta: { mode: 'proj67', generated: new Date().toISOString() }, k: {} };
    let grand = 0n;
    let pass = 0, bad = 0;
    for (const k of [4, 3, 2]) {
      const { live, vacuous } = subcaseContextsN(ctx, k);
      const subs = live;
      const per = [];
      for (const sc of subs) {
        const r = xcount(ctx, sc);
        per.push({ label: sc.label, nAssigns: sc.nAssigns, enumerated: r.count.toString(), nodes: r.nodes });
      }
      // whole-run total: one run per subcase (enumerated is assignment-independent)
      let whole = 0n;
      for (const p of per) whole += BigInt(p.enumerated);
      out.k[k] = { window: bfloor(67, k) - PLO12[67], nSubcases: subs.length, nVacuous: vacuous.length, nAssigns: subs.reduce((a, s) => a + s.nAssigns, 0), subcases: per, wholeEnumerated: whole.toString() };
      grand += whole;
      console.log(`k=${k}: ${subs.length} subcases, whole=${whole}`);
    }
    out.grandEnumerated = grand.toString();
    console.log(`PROJ67 grand enumerated = ${grand}`);
    const outf = opts.out || path.join(__dirname, '..', 'output', 'proj67.json');
    fs.mkdirSync(path.dirname(outf), { recursive: true });
    fs.writeFileSync(outf, JSON.stringify(out, null, 1) + '\n');
    console.log('written ' + outf);
    return;
  }

  if (mode === 'PROJ') {
    // n=66..62 frontier: constants, domains, subcase counts, xcount totals
    const lo = opts.lo ? Number(opts.lo) : 62;
    const out = { meta: { mode: 'proj', generated: new Date().toISOString() }, n: {} };
    for (let n = 66; n >= lo; n--) {
      const ctx = ctxN('PROJ' + n);
      const bud2 = bfloor(n, 2);
      const recN = { n, P: PLO12B[n], Pnext: PLO12B[n + 1], BUD_2: bud2,
        mGeNextExcluded: PLO12B[n + 1] > bud2, lmax: ctx.lmax, cut: ctx.cut,
        nextL2: ctx.nextL2, clean: ctx.clean, NP: ctx.NP, csize: ctx.csize,
        windows: {}, k: {} };
      let grand = 0n;
      let complete = true;
      for (const k of [4, 3, 2]) {
        const win = bfloor(n, k) - PLO12B[n];
        recN.windows[k] = win;
        if (win < 0) { recN.k[k] = { excluded: 'window-negative' }; continue; }
        const { live, vacuous } = subcaseContextsN(ctx, k);
        const subs = live;
        let whole = 0n;
        const per = [];
        for (const sc of subs) {
          const r = xcount(ctx, sc, 20000000); // 20M node guard
          if (r.aborted) { complete = false; per.push({ label: sc.label, aborted: true, nodes: r.nodes }); continue; }
          per.push({ label: sc.label, enumerated: r.count.toString() });
          whole += r.count;
        }
        recN.k[k] = { window: win, nSubcases: subs.length, nVacuous: vacuous.length, nAssigns: subs.reduce((a, s) => a + s.nAssigns, 0), wholeEnumerated: whole.toString(), complete, subcases: per };
        grand += whole;
      }
      recN.grandEnumerated = grand.toString();
      recN.complete = complete;
      out.n[n] = recN;
      console.log(`n=${n}: cut=${ctx.cut} NP=${ctx.NP} csize=${ctx.csize} windows=${JSON.stringify(recN.windows)} grand=${grand} complete=${complete}`);
    }
    const outf = opts.out || path.join(__dirname, '..', 'output', 'proj.json');
    fs.mkdirSync(path.dirname(outf), { recursive: true });
    fs.writeFileSync(outf, JSON.stringify(out, null, 1) + '\n');
    console.log('written ' + outf);
    return;
  }

  if (mode === 'N70' || mode === 'N69' || mode === 'CONTROL' || mode === 'LIST') {
    // verbatim regression dispatch (published engine main, unchanged)
    process.argv = [process.argv[0], process.argv[1], mode].concat(process.argv.slice(2));
    mainPublished();
    return;
  }

  console.error('unknown mode: ' + mode);
  process.exitCode = 2;
}

// verbatim copy of the published main() (K2545 n68_closure.js), renamed,
// used only for the regression modes N70/N69/CONTROL/LIST.
function mainPublished() {
  const argv = process.argv.slice(2);
  const mode = argv[0] || 'LIST';
  const opts = parseArgs(argv.slice(1));

  if (mode === 'LIST') {
    const c = n68Consts();
    for (const [name, ok, a, b] of c.checks) {
      console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: ${a}${ok ? '' : ' (expect ' + b + ')'}`);
    }
    if (!c.ok) { process.exitCode = 1; return; }
    for (const k of [4, 3, 2]) {
      const subs = subcaseContexts(c.ctx, k);
      const cases = subs.reduce((a, s) => a + s.nAssigns, 0);
      console.log(`k=${k}: ${subs.length} subcases, ${cases} assignments`);
      console.log('  ' + subs.map(s => s.label).join(' '));
    }
    return;
  }

  if (mode === 'N70') {
    const ctx = buildContext('N70');
    let pass = 0, bad = 0;
    const expect = [
      [4, 't1', 28, 4], [3, 't1', 4740, 28], [2, 't1', 122288, 184],
    ];
    for (const [k, label, en, cl] of expect) {
      const sc = subcaseContexts(ctx, k).find(s => s.label === label);
      const r = runSubcase(ctx, sc, {});
      const ok = r.enumerated === en && r.closed === cl && r.cyclic === 0;
      console.log(`${ok ? 'PASS' : 'FAIL'} N70 ${k}|${label}: ${r.enumerated}/${r.closed}/${r.cyclic} (expect ${en}/${cl}/0)`);
      ok ? pass++ : bad++;
    }
    const scU2 = subcaseContexts(ctx, 2).find(s => s.label === 'u2');
    {
      const r = runSubcase(ctx, scU2, {});
      const ok = r.enumerated === 476 && r.closed === 0 && r.cyclic === 0;
      console.log(`${ok ? 'PASS' : 'FAIL'} N70 2|u2 folded: ${r.enumerated}/${r.closed}/${r.cyclic} (expect 476/0/0)`);
      ok ? pass++ : bad++;
    }
    for (const a of scU2.assigns) {
      const sc1 = { ...scU2, assigns: [a], nAssigns: 1 };
      const r = runSubcase(ctx, sc1, {});
      const ok = r.enumerated === 476 && r.closed === 0 && r.cyclic === 0;
      console.log(`${ok ? 'PASS' : 'FAIL'} N70 2|u2 per-assign dirs=${JSON.stringify(a.dirs)}: ${r.enumerated}/${r.closed}/${r.cyclic} (expect 476/0/0)`);
      ok ? pass++ : bad++;
    }
    const consts = [
      ['P(70)', PLO12[70], 273532060494346],
      ['BUD_2(70)', bfloor(70, 2), 274828431372549],
      ['domain', ctx.NP, 96], ['csize', ctx.csize, 26],
      ['m>=71 excluded', PLO12[71] > bfloor(70, 2), true],
      ['forcing 53', PLO12[69] + isqrt24(53) > bfloor(70, 2), true],
      ['no primitive in (50,53)', PRIM.filter(v => v[2] > 50 && v[2] < 53).length, 0],
    ];
    for (const [name, a, b] of consts) {
      const ok = a === b;
      console.log(`${ok ? 'PASS' : 'FAIL'} N70 const ${name}: ${a}${ok ? '' : ' (expect ' + b + ')'}`);
      ok ? pass++ : bad++;
    }
    console.log(`N70: pass=${pass} bad=${bad}`);
    process.exitCode = bad ? 1 : 0;
    return;
  }

  if (mode === 'N69') {
    const ctx = buildContext('N69');
    const expect = {
      '4|t1': [1920600, 3496], '4|u2': [28056, 240], '4|d2': [2408, 8],
      '3|t1': [19062520, 25488], '3|u2': [388824, 2248], '3|d2': [45640, 264],
      '3|q2': [616, 24], '3|u2+d2': [56, 0], '3|u2+u2': [2408, 24], '3|u3': [2408, 40],
      '2|t1': [130842848, 159424], '2|u2': [4005432, 22760], '2|d2': [733736, 3880],
      '2|d2+d2': [616, 0], '2|d3': [616, 0], '2|q2': [12152, 104],
      '2|u2+d2': [6552, 72], '2|u2+u2': [45640, 408], '2|u2+u2+u2': [56, 0],
      '2|u2+u3': [56, 0], '2|u3': [45640, 256], '2|u4': [56, 0],
    };
    let pass = 0, bad = 0;
    const consts = [
      ['P(69)', PLO12[69], 267701108599501],
      ['BUD_2(69)', bfloor(69, 2), 270828431372549],
      ['BUD_3(69)', bfloor(69, 3), 270242647058823],
      ['BUD_4(69)', bfloor(69, 4), 269656862745098],
      ['window k4', bfloor(69, 4) - PLO12[69], 1955754145597],
      ['window k3', bfloor(69, 3) - PLO12[69], 2541538459322],
      ['window k2', bfloor(69, 2) - PLO12[69], 3127322773048],
      ['domain', ctx.NP, 152], ['csize', ctx.csize, 83],
      ['m>=70 excluded', PLO12[70] > bfloor(69, 2), true],
      ['forcing 81', PLO12[68] + isqrt24(81) > bfloor(69, 2), true],
      ['no primitive at 81', PRIM.filter(v => v[2] === 81).length, 0],
    ];
    for (const [name, a, b] of consts) {
      const ok = a === b;
      console.log(`${ok ? 'PASS' : 'FAIL'} N69 const ${name}: ${a}${ok ? '' : ' (expect ' + b + ')'}`);
      ok ? pass++ : bad++;
    }
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(ctx, k)) {
        const key = k + '|' + sc.label;
        const ex = expect[key];
        if (!ex) { console.log(`FAIL N69 ${key}: UNEXPECTED SUBCASE`); bad++; continue; }
        const r = runSubcase(ctx, sc, {});
        const ok = r.enumerated === ex[0] && r.closed === ex[1] && r.cyclic === 0 && r.degenerate === 0;
        console.log(`${ok ? 'PASS' : 'FAIL'} N69 ${key}: ${r.enumerated}/${r.closed}/${r.cyclic} deg=${r.degenerate} (expect ${ex[0]}/${ex[1]})`);
        ok ? pass++ : bad++;
      }
    }
    const nExp = Object.keys(expect).length;
    console.log(`N69: pass=${pass} bad=${bad} (expect table has ${nExp})`);
    process.exitCode = bad ? 1 : 0;
    return;
  }

  if (mode === 'CONTROL') {
    const ctx1 = buildContext('C1');
    const sc1 = subcaseContexts(ctx1, 4).find(s => s.label === 't1');
    const r1 = runSubcase(ctx1, sc1, {});
    const oct3 = [[1, 0], [2, 0], [3, 1], [3, 2], [2, 3], [1, 3], [0, 2], [0, 1]];
    const v1 = controlVerts(ctx1, sc1.assigns[0]);
    const ok1 = r1.enumerated === 1 && r1.closed === 1 && r1.cyclic === 1 && canonEq(v1, oct3);
    console.log(`${ok1 ? 'PASS' : 'FAIL'} C1 (n=4,m=8,k=4): ${r1.enumerated}/${r1.closed}/${r1.cyclic}`);
    const ctx2 = buildContext('C2');
    const sub = [[2, 1], [2, 1], [2, 1], [2, 1]];
    const extraLo = 8 * E12;
    const bound = Math.floor((budgetNum(6, 4) * E12 - 408 * extraLo) / 408);
    const req = ctx2.TOT - bound;
    const assigns = buildAssignments(ctx2, sub);
    const tgt = assigns.filter(a => a.tv[0] === 0 && a.tv[1] === 0);
    const okPre = tgt.length === 1 && assigns.length === 1 &&
      bound === 9656862745098 && extraLo <= bfloor(6, 4) - PLO12[8];
    const sc2 = { k: 4, label: 'u3x4', sub, extraLo, bound, req, assigns, nAssigns: assigns.length };
    const r2 = runSubcase(ctx2, sc2, {});
    const oct5 = [[1, 0], [4, 0], [5, 1], [5, 4], [4, 5], [1, 5], [0, 4], [0, 1]];
    const v2 = controlVerts(ctx2, sc2.assigns[0]);
    const ok2 = okPre && r2.enumerated === 1 && r2.closed === 1 && r2.cyclic === 1 && canonEq(v2, oct5);
    console.log(`${ok2 ? 'PASS' : 'FAIL'} C2 (n=6,m=8,k=4,u3x4): ${r2.enumerated}/${r2.closed}/${r2.cyclic} assigns=${assigns.length}`);
    process.exitCode = (ok1 && ok2) ? 0 : 1;
    return;
  }

  console.error('unknown mode: ' + mode);
  process.exitCode = 2;
}

main67();
