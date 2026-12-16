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

function main() {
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
    // k2 u2: folded (all 4 assignments) and per-assignment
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
    // consts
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
    // published 2105z xcheck table (blob 0a989d4399b59044efd5945ae342fc2df339a6fd)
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
    // C1: n=4, m=8, k=4, t1 — the s=3 chopped square must be detected
    const ctx1 = buildContext('C1');
    const sc1 = subcaseContexts(ctx1, 4).find(s => s.label === 't1');
    const r1 = runSubcase(ctx1, sc1, {});
    const oct3 = [[1, 0], [2, 0], [3, 1], [3, 2], [2, 3], [1, 3], [0, 2], [0, 1]];
    const v1 = controlVerts(ctx1, sc1.assigns[0]);
    const ok1 = r1.enumerated === 1 && r1.closed === 1 && r1.cyclic === 1 && canonEq(v1, oct3);
    console.log(`${ok1 ? 'PASS' : 'FAIL'} C1 (n=4,m=8,k=4): ${r1.enumerated}/${r1.closed}/${r1.cyclic}`);
    // C2: n=6, m=8, k=4, u3 x4 — the s=5 chopped square through the
    // multi-term assignment machinery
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

  if (mode === 'RUNALL') {
    const c = n68Consts();
    if (!c.ok) { console.log('CONSTS FAIL — refusing to run'); process.exitCode = 1; return; }
    const ctx = c.ctx;
    const appendf = opts.append || path.join(__dirname, '..', 'output', 'results.jsonl');
    const budget = (opts.budget || 240) * 1000;
    const cap = (opts.cap || 240) * 1000;
    const recs = readDone(appendf);
    const tEnd = Date.now() + budget;
    const fd = fs.openSync(appendf, 'a');
    let ran = 0;
    outer:
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(ctx, k)) {
        const key = k + '|' + sc.label;
        const rec = recs.all.get(key);
        if (rec && !rec.timedOut) continue; // done
        if (ran > 0 && Date.now() > tEnd) { console.log(`BUDGET reached (next: ${key})`); break outer; }
        let resume = null;
        if (rec && rec.timedOut && rec.ckpt) {
          try { resume = JSON.parse(fs.readFileSync(rec.ckpt, 'utf8')); } catch (e) { resume = null; }
        }
        const r = runChunk(ctx, sc, cap, { resume, ckptPath: ckptPathFor(appendf, k, sc.label) });
        fs.writeSync(fd, JSON.stringify(r) + '\n');
        ran++;
        if (!r.timedOut) {
          console.log(`DONE k=${k} ${sc.label}: ${r.enumerated}/${r.closed}/${r.cyclic} (${r.ms}ms)`);
        } else {
          console.log(`CKPT k=${k} ${sc.label}: ${r.enumerated} so far (${r.ms}ms cumulative)`);
        }
      }
    }
    fs.closeSync(fd);
    console.log(`RUNALL: ${ran} subcase runs this call`);
    return;
  }

  if (mode === 'AGGREGATE') {
    const c = n68Consts();
    const appendf = opts.append || path.join(__dirname, '..', 'output', 'results.jsonl');
    const outf = opts.out || path.join(__dirname, '..', 'output', 'log.json');
    const done = readDone(appendf).done;
    const agg = {};
    let coverageOk = true;
    let totalEnum = 0, totalClosed = 0, totalCyclic = 0, totalDeg = 0;
    const missing = [];
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(c.ctx, k)) {
        const key = k + '|' + sc.label;
        const r = done.get(key);
        if (!r) { coverageOk = false; missing.push(key); continue; }
        agg[key] = { enumerated: r.enumerated, closed: r.closed, cyclic: r.cyclic, degenerate: r.degenerate, nAssigns: r.nAssigns, ms: r.ms };
        totalEnum += r.enumerated; totalClosed += r.closed; totalCyclic += r.cyclic; totalDeg += r.degenerate;
      }
    }
    const nSub = Object.keys(agg).length;
    // published anchors (2000z feasibility probe, commit 170592ce)
    const anchor = { '4|t1': [926267228, 1041328], '3|t1': [4609269082, 4990622] };
    let anchorOk = true;
    for (const key of Object.keys(anchor)) {
      const a = agg[key];
      const ok = a && a.enumerated === anchor[key][0] && a.closed === anchor[key][1];
      if (!ok) { anchorOk = false; console.log(`ANCHOR MISMATCH ${key}: got ${a ? a.enumerated + '/' + a.closed : 'missing'} expect ${anchor[key].join('/')}`); }
    }
    const cyclicOk = totalCyclic === 0 && nSub === 94;
    const constsOk = c.ok;
    const allPass = coverageOk && anchorOk && cyclicOk && constsOk;
    const log = {
      meta: {
        kit: 'circle-68-direction-window-closure-2150z-20261216',
        generated: new Date().toISOString(),
        mode: 'aggregate',
        append: appendf,
        coverageOk, anchorOk, cyclicOk, constsOk, nSub,
      },
      allPass,
      conclusion: allPass ? 'maxCircle(68) < 68' : 'INCOMPLETE',
      totals: { enumerated: totalEnum, closed: totalClosed, cyclic: totalCyclic, degenerate: totalDeg },
      consts: c.checks.map(x => ({ name: x[0], pass: x[1], value: x[2] })),
      anchors: { '4|t1': anchor['4|t1'], '3|t1': anchor['3|t1'] },
      subcases: agg,
      missing: missing.slice(0, 100),
    };
    fs.writeFileSync(outf, JSON.stringify(log, null, 1) + '\n');
    console.log(`coverageOk=${coverageOk} nSub=${nSub} missing=${missing.length} anchorOk=${anchorOk} cyclicOk=${cyclicOk} constsOk=${constsOk}`);
    console.log(`TOTAL enumerated=${totalEnum} closed=${totalClosed} cyclic=${totalCyclic} degenerate=${totalDeg}`);
    console.log('CONCLUSION: ' + log.conclusion);
    process.exitCode = allPass ? 0 : 1;
    return;
  }

  console.error('unknown mode: ' + mode);
  process.exitCode = 2;
}

// ---------- control helpers ----------
function controlVerts(ctx, assign) {
  // angle-sorted accumulation of the chord multiset (E empty)
  const jmap = assign.jmap;
  const chords = [];
  for (const p of ctx.ANGLE) {
    const mult = jmap.has(p) ? jmap.get(p) + 1 : 1;
    chords.push([mult * ctx.DOM[p][0], mult * ctx.DOM[p][1]]);
  }
  let x = 0, y = 0;
  const verts = [[0, 0]];
  for (const [cx, cy] of chords) { x += cx; y += cy; verts.push([x, y]); }
  if (x !== 0 || y !== 0) throw new Error('not closed');
  return verts.slice(0, -1);
}
function canon(verts) {
  const mx = Math.min(...verts.map(p => p[0]));
  const my = Math.min(...verts.map(p => p[1]));
  return verts.map(p => [p[0] - mx, p[1] - my]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
}
function canonEq(a, b) {
  const ca = canon(a), cb = canon(b);
  return ca.length === cb.length && ca.every((p, i) => p[0] === cb[i][0] && p[1] === cb[i][1]);
}

main();
