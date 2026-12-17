#!/usr/bin/env node
'use strict';
// n67_closure.js — maxCircle(67) < 67: direction-window closure at n=67.
//
// Direct extension of K2541 (n=70), K2542 (n=69) and K2545 (n=68) with the
// SAME published lemmas (V/P counting side, CORNER => k in {2,3,4}, CHOP
// k-dependent budget) and the same three-step machinery:
//
//   (0) m >= 69 excluded by the counting side: P(69) > BUD_2(67)
//       (margin printed by LIST; larger than the n=68 margin).
//   (1) m = 68 excluded by K2545 (maxCircle(68) < 68) via the subset
//       argument: the 67x67 board [0,66]^2 is contained in the 68x68
//       board [0,67]^2, so a 68-point circle on the 67-board would be a
//       68-point circle on the 68-board. (The budget alone does NOT
//       exclude m=68 here: P(68) <= BUD_2(67) — this is the first closure
//       step whose chain depends on the previous theorem.)
//   (2) m = 67: k in {2,3,4}; window_k = BUD_k(67) - P(67), t-structure
//       multiset cover over the certified overestimate window, then
//       COMPLEMENT-SIDE enumeration (sum flo(W) <= bound <=> sum flo(E)
//       >= TOT - bound, E = domain \ W), closure sum(E) = assignment
//       target, then the K2541 cyclicity necessity (angle-sorted
//       accumulation polygon must be cyclic), integer circumcircle test.
//       Cyclic candidates 0 in every subcase => no m=67 circle.
//
// Domain forcing at n=67: any W element with flo12 > Lmax = BUD_2(67)-P(66)
// forces sum flo(W) >= P(66) + flo12 > BUD_2; Lmax gives the cutoff (largest
// len^2 with flo12 <= Lmax), computed exactly (flo12 monotone in len^2).
//
// Verification modes (all must PASS before any production run):
//   N70      reproduce the published K2541 n=70 counts.
//   N69      reproduce the published K2542/2105z 22-subcase table.
//   N68REG   reproduce the published K2545 94-subcase table (embedded).
//            --light (default) skips 2|t1 (21.6B, ~1000s); --full includes.
//   CONTROL  C1 (n=4, m=8) and C2 (n=6, m=8) positive controls.
//   LIST     print all n=67 constants, t-structures, labels and the
//            first-element segment counts for the t1 whales.
//
// Production modes (N67):
//   RUNALL   run all subcases except 2|t1 (unless --whale), k=4,3,2 order,
//            checkpoint-resume on the bash time cap.
//   SEG      first-element segmentation of one subcase (default 2|t1):
//            every E has a unique first element in ORDER (descending flo);
//            segments = viable first elements (root prune), disjoint and
//            complete; each segment its own checkpoint; workers take
//            segments by index modulo --nworkers. Sum over segments =
//            whole enumeration (validated on N68 2|t1 against the
//            published anchor 21,633,731,990/22,579,526/0).
//   AGGREGATE coverage check (whole record or complete segment set per
//            subcase), cyclic == 0, consts re-check, write log.json.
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

// largest len^2 among PRIM with flo12 <= lmax (flo12 monotone in len^2)
function cutoffFor(lmax) {
  let cut = 0;
  for (const v of PRIM) if (isqrt24(v[2]) <= lmax) cut = Math.max(cut, v[2]);
  return cut;
}

// ---------- contexts ----------
function buildContext(name) {
  let nBoard, M, domFilter;
  if (name === 'N67') {
    nBoard = 67; M = 67;
    const bud2 = bfloor(67, 2);
    const lmax = bud2 - PLO12[M - 1]; // forced floor cutoff = BUD_2 - P(66)
    const cut = cutoffFor(lmax);
    domFilter = v => v[2] <= cut && isqrt24(v[2]) <= lmax;
  } else if (name === 'N68') {
    nBoard = 68; M = 68;
    const bud2 = bfloor(68, 2);
    const lmax = bud2 - PLO12[M - 1];
    domFilter = v => v[2] <= 116 && isqrt24(v[2]) <= lmax;
  } else if (name === 'N69') {
    nBoard = 69; M = 69;
    domFilter = v => v[2] <= 80;
  } else if (name === 'N70') {
    nBoard = 70; M = 70;
    domFilter = v => v[2] <= 50;
  } else if (/^N(5[6-9]|6[0-6])$/.test(name)) {
    // generic small-n direction-window context (groundwork tables n=56..66).
    // Same structure as N67: forced floor cutoff = BUD_2(n) - P(n-1).
    // NOTE: for n<67 the budget window P(m) <= BUD_2(n) may contain several
    // m>n values; each such m needs the corresponding m-closure (partial-board
    // argument). TABLE mode reports the exact dependency set per n.
    const n = Number(name.slice(1));
    nBoard = n; M = n;
    const bud2 = bfloor(n, 2);
    const lmax = bud2 - PLO12[n - 1];
    const cut = cutoffFor(lmax);
    domFilter = v => v[2] <= cut && isqrt24(v[2]) <= lmax;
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
  const ORDER = [];
  for (let i = 0; i < NP; i++) ORDER.push(i);
  ORDER.sort((a, b) => FLO[b] - FLO[a] || DOM[a][0] - DOM[b][0] || DOM[a][1] - DOM[b][1]);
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
  if (u[0] === 0) return 1;
  if (v[0] === 0) return -1;
  const c = u[1] * v[0] - v[1] * u[0];
  return c < 0 ? -1 : (c > 0 ? 1 : 0);
}

// ---------- exact integer circumcircle through verts[0] ----------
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

function subcaseContexts(ctx, k) {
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
    // vacuous: no distinct-direction assignment realizes this t-structure
    // (e.g. five unit-direction terms but only four unit directions exist);
    // the subcase covers the empty set and contributes 0/0/0.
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
    out.push({ k, label, sub, extraLo, bound, req, assigns, nAssigns: assigns.length, casesUnfiltered, vacuous: assigns.length === 0 });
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

// ---------- suffix-max table (shared by runSubcase and segmentList) ----------
function buildSufmax(ctx) {
  const NP = ctx.NP, csize = ctx.csize;
  const ORDER = ctx.ORDER, FLO = ctx.FLO;
  const DFLO = new Float64Array(NP);
  const Dvx = new Int32Array(NP), Dvy = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    DFLO[i] = FLO[ORDER[i]];
    Dvx[i] = ctx.DOM[ORDER[i]][0];
    Dvy[i] = ctx.DOM[ORDER[i]][1];
  }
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
  return { DFLO, Dvx, Dvy, sufmax };
}

// viable first elements (ORDER indices) for the complement-side DFS of sc:
// segment i = all E with first (ORDER-min) element ORDER[i]; root prune
// DFLO[i] + sufmax[i+1][csize-1] >= req. Disjoint and complete.
function segmentList(ctx, sc) {
  return prefixList(ctx, sc, 1);
}

// viable depth-d prefixes (strictly increasing ORDER indices): every leaf E
// has a unique depth-d prefix (its first d elements in ORDER); a prefix is
// viable iff the DFS would not prune it (s + sufmax[next][csize-d] >= req,
// the same prune the DFS applies at the frame the prefix creates).
// Non-viable prefixes contain zero leaves. Disjoint and complete at any
// depth d <= csize-1 (d = csize would need the leaf's no-prune edge case).
function prefixList(ctx, sc, depth) {
  const { DFLO, sufmax } = buildSufmax(ctx);
  const NP = ctx.NP, csize = ctx.csize, req = sc.req;
  const out = [];
  function rec(prefix, start, sum) {
    const d = prefix.length;
    if (d === depth) { out.push(prefix.slice()); return; }
    for (let i = start; i + (csize - d) <= NP; i++) {
      const s2 = sum + DFLO[i];
      if (s2 + sufmax[i + 1][csize - (d + 1)] < req) continue;
      rec(prefix.concat(i), i + 1, s2);
    }
  }
  rec([], 0, 0);
  return out;
}

// ---------- the core: complementary DFS for one subcase ----------
function runSubcase(ctx, sc, opts) {
  const o = opts || {};
  const NP = ctx.NP, csize = ctx.csize;
  const ORDER = ctx.ORDER, DOM = ctx.DOM, FLO = ctx.FLO;
  const { DFLO, Dvx, Dvy, sufmax } = buildSufmax(ctx);
  const req = sc.req;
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
  const r = runSubcase(ctx, sc, {
    deadlineMs: capMs, resume: ex.resume, ckptPath: ex.ckptPath,
    ckptEveryMs: ex.ckptEveryMs, fix: ex.fix,
  });
  const rec = {
    k: sc.k, label: sc.label, fix: ex.fix || [], seg: ex.seg,
    enumerated: r.enumerated, closed: r.closed, cyclic: r.cyclic,
    degenerate: r.degenerate, ms: r.ms, nAssigns: sc.nAssigns,
    extraLo: sc.extraLo, req: sc.req, timedOut: r.timedOut, depth: ex.depth,
  };
  if (r.ckpt) rec.ckpt = r.ckpt;
  return rec;
}
function ckptPathFor(appendf, k, label, seg, depth) {
  const dir = path.join(path.dirname(path.resolve(appendf)), 'ckpt');
  fs.mkdirSync(dir, { recursive: true });
  const sfx = seg !== undefined && seg !== null ? '_D' + (depth || 1) + 'S' + seg : '_whole';
  return path.join(dir, `k${k}_${label.replace(/[^A-Za-z0-9+]/g, '_')}${sfx}.json`);
}

// ---------- records ----------
function readDone(appendf) {
  const done = new Map();
  const all = new Map();
  for (const f of String(appendf).split(',')) {
    if (!f) continue;
    let lines;
    try { lines = fs.readFileSync(f, 'utf8').split('\n'); } catch (e) { continue; }
    for (const line of lines) {
      if (!line.trim()) continue;
      let r;
      try { r = JSON.parse(line); } catch (e) { continue; }
      if (!r || typeof r.k === 'undefined' || typeof r.label !== 'string') continue;
      const segKey = (r.seg !== undefined && r.seg !== null) ? '|D' + (r.depth || 1) + 'S' + r.seg : '';
      const key = r.k + '|' + r.label + segKey;
      all.set(key, r);
      if (!r.timedOut) done.set(key, r);
    }
  }
  return { all, done };
}

// ---------- n=67 constants ----------
function n67Consts(expect) {
  // expect: optional object of published/derived expectations to assert
  const ctx = buildContext('N67');
  const bud = { 2: bfloor(67, 2), 3: bfloor(67, 3), 4: bfloor(67, 4) };
  const lmax = bud[2] - PLO12[66];
  const cut = cutoffFor(lmax);
  const vals = {
    'P(66)': PLO12[66],
    'P(67)': PLO12[67],
    'P(68)': PLO12[68],
    'P(69)': PLO12[69],
    'BUD_2': bud[2],
    'BUD_3': bud[3],
    'BUD_4': bud[4],
    'm>=69 margin': PLO12[69] - bud[2],
    'window k4': bud[4] - PLO12[67],
    'window k3': bud[3] - PLO12[67],
    'window k2': bud[2] - PLO12[67],
    'Lmax = BUD_2 - P(66)': lmax,
    'cutoff len^2': cut,
    'flo12(cutoff)': isqrt24(cut),
    'flo12(cutoff+1)': isqrt24(cut + 1),
    'domain size': ctx.NP,
    'csize': ctx.csize,
    'TOT': ctx.TOT,
    'm=68 budget window (P(68) <= BUD_2)': PLO12[68] <= bud[2],
  };
  const checks = [];
  const eq = (name, a, b) => checks.push([name, a === b, a, b]);
  // structural checks (independent of expectations)
  eq('P(68) published', PLO12[68], 261870156704656);
  eq('P(69) published', PLO12[69], 267701108599501);
  eq('P(70) published', PLO12[70], 273532060494346);
  eq('m>=69 excluded', PLO12[69] > bud[2], true);
  eq('m=68 needs K2545 (budget window open)', PLO12[68] <= bud[2], true);
  eq('flo12(cutoff) <= Lmax', isqrt24(cut) <= lmax, true);
  // the next EXISTING primitive length above the cutoff (len^2 values with
  // no sum-of-two-squares representation do not occur as vector lengths)
  const nexts = PRIM.filter(v => v[2] > cut);
  vals['next existing len^2 above cutoff'] = nexts.length ? nexts[0][2] : null;
  vals['flo12(next existing)'] = nexts.length ? isqrt24(nexts[0][2]) : null;
  vals['gap (cutoff, next) nonprimitive len^2'] = nexts.length ? nexts[0][2] - cut - 1 : null;
  eq('flo12(next existing len^2) > Lmax', nexts.length === 0 || isqrt24(nexts[0][2]) > lmax, true);
  eq('domain = {flo12 <= Lmax}', PRIM.filter(v => isqrt24(v[2]) <= lmax).length, ctx.NP);
  const tstr = {};
  for (const k of [4, 3, 2]) {
    const subs = subcaseContexts(ctx, k);
    tstr[k] = {
      nonempty: subs.length - 1,
      casesUnfiltered: subs.filter(s => s.sub.length).reduce((a, s) => a + s.casesUnfiltered, 0) + 1,
      assignsValid: subs.reduce((a, s) => a + s.nAssigns, 0),
      nSubs: subs.length,
    };
  }
  vals['k4 t-structures (nonempty)'] = tstr[4].nonempty;
  vals['k3 t-structures (nonempty)'] = tstr[3].nonempty;
  vals['k2 t-structures (nonempty)'] = tstr[2].nonempty;
  vals['k4 case expansion'] = tstr[4].casesUnfiltered;
  vals['k3 case expansion'] = tstr[3].casesUnfiltered;
  vals['k2 case expansion'] = tstr[2].casesUnfiltered;
  vals['k4 valid assignments'] = tstr[4].assignsValid;
  vals['k3 valid assignments'] = tstr[3].assignsValid;
  vals['k2 valid assignments'] = tstr[2].assignsValid;
  if (expect) {
    for (const [name, val] of Object.entries(expect)) eq(name, vals[name], val);
  }
  const bad = checks.filter(c => !c[1]);
  return { ctx, checks, vals, tstr, ok: bad.length === 0, bad, bud };
}

// ---------- K2545 published reference (94 subcases) ----------
// from research/experiments/circle-68-direction-window-closure-xcheck-2300z-20261216/output/k2545-reference.json
// (itself transcribed from the K2545 kit results.jsonl @ 27f68858)
const K2545_REF = [{"k":4,"label":"L13x2","enum":70,"closed":0,"cyclic":0},{"k":4,"label":"L10x2","enum":2198,"closed":16,"cyclic":0},{"k":4,"label":"q2","enum":328748,"closed":4224,"cyclic":0},{"k":4,"label":"d3","enum":23142,"closed":136,"cyclic":0},{"k":4,"label":"d2","enum":8564552,"closed":48924,"cyclic":0},{"k":4,"label":"d2+q2","enum":70,"closed":0,"cyclic":0},{"k":4,"label":"d2+d2","enum":23142,"closed":220,"cyclic":0},{"k":4,"label":"u4","enum":7574,"closed":16,"cyclic":0},{"k":4,"label":"u3","enum":979090,"closed":6808,"cyclic":0},{"k":4,"label":"u3+d2","enum":518,"closed":0,"cyclic":0},{"k":4,"label":"u2","enum":37872664,"closed":224368,"cyclic":0},{"k":4,"label":"u2+q2","enum":1750,"closed":128,"cyclic":0},{"k":4,"label":"u2+d2","enum":127484,"closed":4928,"cyclic":0},{"k":4,"label":"u2+u3","enum":7574,"closed":144,"cyclic":0},{"k":4,"label":"u2+u2","enum":979090,"closed":10576,"cyclic":0},{"k":4,"label":"u2+u2+d2","enum":518,"closed":32,"cyclic":0},{"k":4,"label":"u2+u2+u2","enum":7574,"closed":48,"cyclic":0},{"k":4,"label":"t1","enum":926267228,"closed":1041328,"cyclic":0},{"k":3,"label":"L17x2","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"L13x2","enum":7574,"closed":64,"cyclic":0},{"k":3,"label":"L10x2","enum":66108,"closed":1040,"cyclic":0},{"k":3,"label":"q2","enum":3876658,"closed":42712,"cyclic":0},{"k":3,"label":"d4","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"d3","enum":328748,"closed":2516,"cyclic":0},{"k":3,"label":"d2","enum":70976710,"closed":379220,"cyclic":0},{"k":3,"label":"d2+q2","enum":6678,"closed":248,"cyclic":0},{"k":3,"label":"d2+d3","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"d2+d2","enum":328748,"closed":4236,"cyclic":0},{"k":3,"label":"d2+d2+d2","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"u5","enum":518,"closed":4,"cyclic":0},{"k":3,"label":"u4","enum":127484,"closed":1136,"cyclic":0},{"k":3,"label":"u3","enum":8564552,"closed":48120,"cyclic":0},{"k":3,"label":"u3+q2","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"u3+d2","enum":23142,"closed":560,"cyclic":0},{"k":3,"label":"u3+u3","enum":518,"closed":20,"cyclic":0},{"k":3,"label":"u2","enum":265230748,"closed":1235512,"cyclic":0},{"k":3,"label":"u2+L10x2","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"u2+q2","enum":38444,"closed":2312,"cyclic":0},{"k":3,"label":"u2+d3","enum":1750,"closed":80,"cyclic":0},{"k":3,"label":"u2+d2","enum":1661170,"closed":36144,"cyclic":0},{"k":3,"label":"u2+d2+d2","enum":1750,"closed":112,"cyclic":0},{"k":3,"label":"u2+u4","enum":518,"closed":0,"cyclic":0},{"k":3,"label":"u2+u3","enum":127484,"closed":3672,"cyclic":0},{"k":3,"label":"u2+u2","enum":8564552,"closed":73244,"cyclic":0},{"k":3,"label":"u2+u2+q2","enum":70,"closed":0,"cyclic":0},{"k":3,"label":"u2+u2+d2","enum":23142,"closed":856,"cyclic":0},{"k":3,"label":"u2+u2+u3","enum":518,"closed":0,"cyclic":0},{"k":3,"label":"u2+u2+u2","enum":127484,"closed":1256,"cyclic":0},{"k":3,"label":"u2+u2+u2+u2","enum":518,"closed":6,"cyclic":0},{"k":3,"label":"t1","enum":4609269082,"closed":4990622,"cyclic":0},{"k":2,"label":"t1","enum":21633731990,"closed":22579526,"cyclic":0},{"k":2,"label":"L17x2","enum":9814,"closed":104,"cyclic":0},{"k":2,"label":"L13x2","enum":127484,"closed":2024,"cyclic":0},{"k":2,"label":"L10x2","enum":979090,"closed":13216,"cyclic":0},{"k":2,"label":"q3","enum":966,"closed":0,"cyclic":0},{"k":2,"label":"q2","enum":31476120,"closed":344120,"cyclic":0},{"k":2,"label":"q2+q2","enum":966,"closed":28,"cyclic":0},{"k":2,"label":"d4","enum":6678,"closed":56,"cyclic":0},{"k":2,"label":"d3","enum":3835442,"closed":23864,"cyclic":0},{"k":2,"label":"d2","enum":443210780,"closed":2172480,"cyclic":0},{"k":2,"label":"d2+L10x2","enum":518,"closed":24,"cyclic":0},{"k":2,"label":"d2+q2","enum":114044,"closed":7680,"cyclic":0},{"k":2,"label":"d2+d3","enum":6678,"closed":300,"cyclic":0},{"k":2,"label":"d2+d2","enum":3835442,"closed":37152,"cyclic":0},{"k":2,"label":"d2+d2+d2","enum":6678,"closed":108,"cyclic":0},{"k":2,"label":"u5","enum":23142,"closed":140,"cyclic":0},{"k":2,"label":"u4","enum":1661170,"closed":8840,"cyclic":0},{"k":2,"label":"u4+d2","enum":1750,"closed":72,"cyclic":0},{"k":2,"label":"u3","enum":70976710,"closed":374872,"cyclic":0},{"k":2,"label":"u3+q2","enum":6678,"closed":264,"cyclic":0},{"k":2,"label":"u3+d3","enum":70,"closed":0,"cyclic":0},{"k":2,"label":"u3+d2","enum":328748,"closed":9504,"cyclic":0},{"k":2,"label":"u3+d2+d2","enum":70,"closed":44,"cyclic":0},{"k":2,"label":"u3+u3","enum":23142,"closed":220,"cyclic":0},{"k":2,"label":"u2","enum":1462653674,"closed":6826720,"cyclic":0},{"k":2,"label":"u2+L13x2","enum":518,"closed":16,"cyclic":0},{"k":2,"label":"u2+L10x2","enum":7574,"closed":280,"cyclic":0},{"k":2,"label":"u2+q2","enum":787724,"closed":37608,"cyclic":0},{"k":2,"label":"u2+d3","enum":38444,"closed":1272,"cyclic":0},{"k":2,"label":"u2+d2","enum":16975752,"closed":371120,"cyclic":0},{"k":2,"label":"u2+d2+q2","enum":518,"closed":88,"cyclic":0},{"k":2,"label":"u2+d2+d2","enum":38444,"closed":2216,"cyclic":0},{"k":2,"label":"u2+u4","enum":23142,"closed":416,"cyclic":0},{"k":2,"label":"u2+u3","enum":1661170,"closed":27064,"cyclic":0},{"k":2,"label":"u2+u3+d2","enum":1750,"closed":224,"cyclic":0},{"k":2,"label":"u2+u2","enum":70976710,"closed":571624,"cyclic":0},{"k":2,"label":"u2+u2+q2","enum":6678,"closed":376,"cyclic":0},{"k":2,"label":"u2+u2+d3","enum":70,"closed":16,"cyclic":0},{"k":2,"label":"u2+u2+d2","enum":328748,"closed":15844,"cyclic":0},{"k":2,"label":"u2+u2+d2+d2","enum":70,"closed":24,"cyclic":0},{"k":2,"label":"u2+u2+u3","enum":23142,"closed":416,"cyclic":0},{"k":2,"label":"u2+u2+u2","enum":1661170,"closed":9080,"cyclic":0},{"k":2,"label":"u2+u2+u2+d2","enum":1750,"closed":80,"cyclic":0},{"k":2,"label":"u2+u2+u2+u2","enum":23142,"closed":42,"cyclic":0}];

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
  for (const key of ['k', 'budget', 'cap', 'worker', 'nworkers', 'seg', 'depth', 'only', 'skipseg']) if (opts[key] !== undefined) opts[key] = Number(opts[key]);
  return opts;
}

function main() {
  const argv = process.argv.slice(2);
  const mode = argv[0] || 'LIST';
  const opts = parseArgs(argv.slice(1));

  if (mode === 'LIST') {
    const c = n67Consts();
    for (const [name, val] of Object.entries(c.vals)) console.log(`${name}: ${val}`);
    for (const [name, ok, a, b] of c.checks) {
      console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: ${a}${ok ? '' : ' (expect ' + b + ')'}`);
    }
    if (!c.ok) { process.exitCode = 1; return; }
    for (const k of [4, 3, 2]) {
      const subs = subcaseContexts(c.ctx, k);
      const cases = subs.reduce((a, s) => a + s.nAssigns, 0);
      console.log(`k=${k}: ${subs.length} subcases, ${cases} assignments`);
      console.log('  ' + subs.map(s => s.label).join(' '));
      const t1 = subs.find(s => s.label === 't1');
      const segs = segmentList(c.ctx, t1);
      const segs2 = prefixList(c.ctx, t1, 2);
      console.log(`  t1 viable first elements: ${segs.length} (depth-2 prefixes: ${segs2.length})`);
    }
    return;
  }

  if (mode === 'TABLE') {
    // TABLE [--n 66,65,...] : direction-window constant tables for smaller n.
    // Deterministic. Per n: budgets, P values, budget-window membership for
    // m>n (each such m needs the m-closure via the partial-board argument),
    // windows, Lmax, cutoff, domain, subcase counts per k.
    const ns = (opts.n || '66,65,64,63,62').split(',').map(Number);
    const nosubs = !!opts.nosubs; // subcase expansion OOMs for n<=64 k<=3 here
    // Extended primitive table per n: the global PRIM (rmax=14) covers the
    // n=67 domain (cutoff len^2=157), but smaller n have wider Lmax and need
    // larger coordinates (e.g. N62 needs len^2 up to ~417, i.e. rmax>=21).
    // Domain constants MUST use the extended table; P(m) values stay on the
    // global table (the m shortest primitives are all short, len^2<=~34).
    const tableFor = (n) => {
      const bud2 = bfloor(n, 2);
      const lmax = bud2 - PLO12[n - 1];
      const rmax = Math.ceil(lmax / 1e12) + 1;
      const ext = buildPrimitives(rmax);
      const dom = ext.filter(v => isqrt24(v[2]) <= lmax);
      const cut = dom.reduce((m, v) => Math.max(m, v[2]), 0);
      const nexts = ext.filter(v => v[2] > cut);
      const inv = dom.reduce((a, v) => [a[0] + v[0], a[1] + v[1]], [0, 0]);
      const tot = dom.reduce((a, v) => a + isqrt24(v[2]), 0);
      return { bud2, lmax, rmax, ext, dom, cut, nexts, inv, tot };
    };
    for (const n of ns) {
      const t = tableFor(n);
      const ctx = buildContext('N' + n);
      const bud = { 2: t.bud2, 3: bfloor(n, 3), 4: bfloor(n, 4) };
      const lmax = t.lmax;
      const cut = t.cut;
      console.log(`=== N${n} ===`);
      console.log(`P(${n - 1}): ${PLO12[n - 1]}`);
      console.log(`P(${n}): ${PLO12[n]}`);
      for (let m = n + 1; m <= n + 3; m++) console.log(`P(${m}): ${PLO12[m]}`);
      console.log(`BUD_2: ${bud[2]}`);
      console.log(`BUD_3: ${bud[3]}`);
      console.log(`BUD_4: ${bud[4]}`);
      const deps = [];
      for (let m = n + 1; m <= 70 && PLO12[m] <= bud[2]; m++) deps.push(m);
      console.log(`budget-window m>n (need m-closure): ${deps.length ? deps.join(',') : 'none'}`);
      let firstExcl = null;
      for (let m = n + 1; m <= 71; m++) if (PLO12[m] > bud[2]) { firstExcl = m; break; }
      console.log(`first m excluded by budget: ${firstExcl} (margin ${PLO12[firstExcl] - bud[2]})`);
      console.log(`window k4: ${bud[4] - PLO12[n]}`);
      console.log(`window k3: ${bud[3] - PLO12[n]}`);
      console.log(`window k2: ${bud[2] - PLO12[n]}`);
      console.log(`Lmax = BUD_2 - P(${n - 1}): ${lmax}`);
      console.log(`table rmax: ${t.rmax} (ext primitives: ${t.ext.length})`);
      console.log(`cutoff len^2: ${cut}`);
      console.log(`flo12(cutoff): ${isqrt24(cut)}`);
      const nexts = t.nexts;
      console.log(`next existing len^2 above cutoff: ${nexts.length ? nexts[0][2] : null}`);
      console.log(`flo12(next existing): ${nexts.length ? isqrt24(nexts[0][2]) : null}`);
      console.log(`PASS flo12(next existing) > Lmax: ${nexts.length === 0 || isqrt24(nexts[0][2]) > lmax}`);
      console.log(`PASS domain inverse-closed: ${t.inv[0] === 0 && t.inv[1] === 0}`);
      console.log(`domain size: ${t.dom.length}`);
      console.log(`csize: ${t.dom.length - n}`);
      console.log(`TOT: ${t.tot}`);
      for (const k of [4, 3, 2]) {
        if (nosubs) { console.log(`k=${k}: subs skipped (--nosubs)`); continue; }
        if (ctx.NP !== t.dom.length) { console.log(`k=${k}: subs deferred (global-PRIM domain ${ctx.NP} != extended domain ${t.dom.length})`); continue; }
        const subs = subcaseContexts(ctx, k);
        const cases = subs.reduce((a, s) => a + s.nAssigns, 0);
        const vac = subs.filter(s => s.vacuous).length;
        console.log(`k=${k}: ${subs.length} subcases (${vac} vacuous), ${cases} assignments`);
      }
    }
    return;
  }

  if (mode === 'N70') { n70Suite(); return; }
  if (mode === 'N69') { n69Suite(); return; }
  if (mode === 'N68REG') { n68Reg(opts); return; }
  if (mode === 'CONTROL') { controlSuite(); return; }

  if (mode === 'RUNALL') {
    const c = n67Consts(EXPECT67);
    if (!c.ok) { console.log('CONSTS FAIL — refusing to run'); c.bad.forEach(b => console.log('  ' + b[0] + ': ' + b[2] + ' expect ' + b[3])); process.exitCode = 1; return; }
    const ctx = c.ctx;
    const appendf = opts.append || path.join(__dirname, '..', 'output', 'results-n67.jsonl');
    const budget = (opts.budget || 240) * 1000;
    const cap = (opts.cap || 240) * 1000;
    const recs = readDone(appendf);
    const tEnd = Date.now() + budget;
    const fd = fs.openSync(appendf, 'a');
    let ran = 0;
    outer:
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(ctx, k)) {
        if (k === 2 && sc.label === 't1' && !opts.whale) continue; // SEG territory
        const key = k + '|' + sc.label;
        const rec = recs.all.get(key);
        if (rec && !rec.timedOut) continue;
        if (sc.vacuous) {
          const r = { k, label: sc.label, fix: [], enumerated: 0, closed: 0, cyclic: 0, degenerate: 0, ms: 0, nAssigns: 0, extraLo: sc.extraLo, req: sc.req, timedOut: false, vacuous: true };
          fs.writeSync(fd, JSON.stringify(r) + '\n');
          console.log(`VAC k=${k} ${sc.label}: 0/0/0 (no distinct-direction assignment)`);
          continue;
        }
        if (ran > 0 && Date.now() > tEnd) { console.log(`BUDGET reached (next: ${key})`); break outer; }
        let resume = null;
        const cpath = ckptPathFor(appendf, k, sc.label);
        if (rec && rec.timedOut && rec.ckpt) {
          try { resume = JSON.parse(fs.readFileSync(rec.ckpt, 'utf8')); } catch (e) { resume = null; }
        } else if (!rec) {
          try { if (fs.existsSync(cpath)) resume = JSON.parse(fs.readFileSync(cpath, 'utf8')); } catch (e) { resume = null; }
        }
        const remain = tEnd - Date.now();
        const capUse = Math.max(1000, Math.min(cap, remain));
        const r = runChunk(ctx, sc, capUse, { resume, ckptPath: cpath });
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

  if (mode === 'SEG') {
    // SEG --k 2 --label t1 [--ctx N67] [--worker W --nworkers N] [--cap 240] [--budget 240]
    //      --append my.jsonl --read all,files --list
    const ctxName = opts.ctx || 'N67';
    const ctx = buildContext(ctxName);
    const k = opts.k || 2;
    const label = opts.label || 't1';
    const sc = subcaseContexts(ctx, k).find(s => s.label === label);
    if (!sc) { console.error('no subcase ' + k + '|' + label); process.exitCode = 2; return; }
    if (sc.vacuous) {
      if (opts.list) { console.log(JSON.stringify({ k, label, nSegs: 0, segs: [], vacuous: true })); return; }
      const appendf0 = opts.append || path.join(__dirname, '..', 'output', 'results-n67-s0.jsonl');
      const fd0 = fs.openSync(appendf0, 'a');
      fs.writeSync(fd0, JSON.stringify({ k, label, fix: [], enumerated: 0, closed: 0, cyclic: 0, degenerate: 0, ms: 0, nAssigns: 0, extraLo: sc.extraLo, req: sc.req, timedOut: false, vacuous: true }) + '\n');
      fs.closeSync(fd0);
      console.log(`VAC k=${k} ${label}: 0/0/0 (no distinct-direction assignment)`);
      return;
    }
    const depth = opts.depth || 1;
    const segs = prefixList(ctx, sc, depth);
    if (opts.list) {
      console.log(JSON.stringify({ k, label, depth, nSegs: segs.length, segs: segs.slice(0, 4000) }));
      return;
    }
    const nworkers = opts.nworkers || 1;
    const worker = opts.worker || 0;
    const appendf = opts.append || path.join(__dirname, '..', 'output', `results-n67-s${worker}.jsonl`);
    const readf = opts.read || appendf;
    const cap = (opts.cap || 240) * 1000;
    const budget = (opts.budget || 240) * 1000;
    const recs = readDone(readf);
    const tEnd = Date.now() + budget;
    const fd = fs.openSync(appendf, 'a');
    let ran = 0;
    for (let si = worker; si < segs.length; si += nworkers) {
      if (opts.only !== undefined && si !== opts.only) continue;
      if (opts.skipseg !== undefined && si === opts.skipseg) continue;
      const key = k + '|' + label + '|D' + depth + 'S' + si;
      const rec = recs.all.get(key);
      if (rec && !rec.timedOut) continue;
      if (ran > 0 && Date.now() > tEnd) { console.log(`BUDGET reached (next seg ${si})`); break; }
      let resume = null;
      const cpath = ckptPathFor(appendf, k, label, si, depth);
      if (rec && rec.timedOut && rec.ckpt) {
        try { resume = JSON.parse(fs.readFileSync(rec.ckpt, 'utf8')); } catch (e) { resume = null; }
      } else if (!rec) {
        // orphan ckpt from a process killed before its record write: same
        // segment (path-keyed), atomic tmp+rename saves -> safe to resume
        try { if (fs.existsSync(cpath)) resume = JSON.parse(fs.readFileSync(cpath, 'utf8')); } catch (e) { resume = null; }
      }
      const remain = tEnd - Date.now();
      const capUse = Math.max(1000, Math.min(cap, remain));
      const r = runChunk(ctx, sc, capUse, { resume, ckptPath: cpath, fix: segs[si], seg: si, depth });
      fs.writeSync(fd, JSON.stringify(r) + '\n');
      ran++;
      if (!r.timedOut) {
        console.log(`DONE seg ${si}/${segs.length}: ${r.enumerated}/${r.closed}/${r.cyclic} (${r.ms}ms)`);
      } else {
        console.log(`CKPT seg ${si}/${segs.length}: ${r.enumerated} so far (${r.ms}ms cumulative)`);
      }
    }
    fs.closeSync(fd);
    console.log(`SEG worker ${worker}: ${ran} segment runs this call`);
    return;
  }

  if (mode === 'AGGREGATE') {
    const c = n67Consts(EXPECT67);
    const appendf = opts.append || path.join(__dirname, '..', 'output', 'results-n67.jsonl');
    const outf = opts.out || path.join(__dirname, '..', 'output', 'log.json');
    const done = readDone(appendf).done;
    const agg = {};
    let coverageOk = true;
    let totalEnum = 0, totalClosed = 0, totalCyclic = 0, totalDeg = 0;
    const missing = [];
    const segCovered = {};
    for (const k of [4, 3, 2]) {
      for (const sc of subcaseContexts(c.ctx, k)) {
        const key = k + '|' + sc.label;
        if (sc.vacuous) {
          agg[key] = { enumerated: 0, closed: 0, cyclic: 0, degenerate: 0, nAssigns: 0, ms: 0, mode: 'vacuous' };
          continue;
        }
        const whole = done.get(key);
        if (whole) {
          agg[key] = { enumerated: whole.enumerated, closed: whole.closed, cyclic: whole.cyclic, degenerate: whole.degenerate, nAssigns: whole.nAssigns, ms: whole.ms, mode: 'whole' };
          totalEnum += whole.enumerated; totalClosed += whole.closed; totalCyclic += whole.cyclic; totalDeg += whole.degenerate;
          continue;
        }
        let covered = null;
        const depthList = (opts.depths ? String(opts.depths).split(',').map(Number) : [1, 2, 3]);
        for (const depth of depthList) {
          const segs = prefixList(c.ctx, sc, depth);
          if (!segs.length || segs.length > 500000) continue;
          let en = 0, cl = 0, cy = 0, dg = 0, ms = 0, nHave = 0;
          for (let si = 0; si < segs.length; si++) {
            const r = done.get(key + '|D' + depth + 'S' + si);
            if (!r) { nHave = -1; break; }
            nHave++; en += r.enumerated; cl += r.closed; cy += r.cyclic; dg += r.degenerate; ms += r.ms;
          }
          if (nHave === segs.length) { covered = { en, cl, cy, dg, ms, nSegs: segs.length, depth }; break; }
        }
        if (covered) {
          agg[key] = { enumerated: covered.en, closed: covered.cl, cyclic: covered.cy, degenerate: covered.dg, nAssigns: sc.nAssigns, ms: covered.ms, mode: 'segments', nSegs: covered.nSegs, depth: covered.depth };
          segCovered[key] = covered.nSegs;
          totalEnum += covered.en; totalClosed += covered.cl; totalCyclic += covered.cy; totalDeg += covered.dg;
        } else {
          coverageOk = false;
          missing.push(key + '(no complete segment cover)');
        }
      }
    }
    const nSub = Object.keys(agg).length;
    const cyclicOk = totalCyclic === 0;
    const constsOk = c.ok;
    const allPass = coverageOk && cyclicOk && constsOk && nSub === c.tstr[4].nSubs + c.tstr[3].nSubs + c.tstr[2].nSubs;
    const log = {
      meta: {
        kit: 'circle-67-direction-window-closure-0045z-20261217',
        generated: new Date().toISOString(),
        mode: 'aggregate',
        append: appendf,
        coverageOk, cyclicOk, constsOk, nSub,
        nSubsExpected: c.tstr[4].nSubs + c.tstr[3].nSubs + c.tstr[2].nSubs,
      },
      allPass,
      conclusion: allPass ? 'maxCircle(67) < 67' : 'INCOMPLETE',
      totals: { enumerated: totalEnum, closed: totalClosed, cyclic: totalCyclic, degenerate: totalDeg },
      consts: c.checks.map(x => ({ name: x[0], pass: x[1], value: x[2] })),
      values: c.vals,
      subcases: agg,
      segmentCovered: segCovered,
      missing: missing.slice(0, 200),
    };
    fs.writeFileSync(outf, JSON.stringify(log, null, 1) + '\n');
    console.log(`coverageOk=${coverageOk} nSub=${nSub}/${log.meta.nSubsExpected} missing=${missing.length} cyclicOk=${cyclicOk} constsOk=${constsOk}`);
    console.log(`TOTAL enumerated=${totalEnum} closed=${totalClosed} cyclic=${totalCyclic} degenerate=${totalDeg}`);
    console.log('CONCLUSION: ' + log.conclusion);
    process.exitCode = allPass ? 0 : 1;
    return;
  }

  console.error('unknown mode: ' + mode);
  process.exitCode = 2;
}

// EXPECT67: derived constants locked after the first LIST run (determinism anchor)
const EXPECT67 = {
 "P(66)": 250208252914966,
 "P(67)": 256039204809811,
 "P(68)": 261870156704656,
 "P(69)": 267701108599501,
 "BUD_2": 262828431372549,
 "BUD_3": 262242647058823,
 "BUD_4": 261656862745098,
 "m>=69 margin": 4872677226952,
 "window k4": 5617657935287,
 "window k3": 6203442249012,
 "window k2": 6789226562738,
 "Lmax = BUD_2 - P(66)": 12620178457583,
 "cutoff len^2": 157,
 "flo12(cutoff)": 12529964086141,
 "next existing len^2 above cutoff": 169,
 "flo12(next existing)": 13000000000000,
 "domain size": 304,
 "csize": 237,
 "TOT": 2536104900126924,
 "k4 t-structures (nonempty)": 76,
 "k3 t-structures (nonempty)": 116,
 "k2 t-structures (nonempty)": 168,
 "k4 case expansion": 2144,
 "k3 case expansion": 4033,
 "k2 case expansion": 7977,
 "k4 valid assignments": 1948,
 "k3 valid assignments": 3643,
 "k2 valid assignments": 6979
};

// ---------- regression suites ----------
function n70Suite() {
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
}

function n69Suite() {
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
}

function n68Reg(opts) {
  if (!K2545_REF) { console.error('K2545_REF not embedded'); process.exitCode = 2; return; }
  const ctx = buildContext('N68');
  let pass = 0, bad = 0;
  const full = !!opts.full;
  const consts = [
    ['P(68)', PLO12[68], 261870156704656],
    ['P(69)', PLO12[69], 267701108599501],
    ['BUD_2', bfloor(68, 2), 266828431372549],
    ['BUD_3', bfloor(68, 3), 266242647058823],
    ['BUD_4', bfloor(68, 4), 265656862745098],
    ['m>=69 margin', PLO12[69] - bfloor(68, 2), 872677226952],
    ['window k4', bfloor(68, 4) - PLO12[68], 3786706040442],
    ['window k3', bfloor(68, 3) - PLO12[68], 4372490354167],
    ['window k2', bfloor(68, 2) - PLO12[68], 4958274667893],
    ['Lmax = BUD_2 - P(67)', bfloor(68, 2) - PLO12[67], 10789226562738],
    ['domain', ctx.NP, 224], ['csize', ctx.csize, 156],
  ];
  for (const [name, a, b] of consts) {
    const ok = a === b;
    console.log(`${ok ? 'PASS' : 'FAIL'} N68 const ${name}: ${a}${ok ? '' : ' (expect ' + b + ')'}`);
    ok ? pass++ : bad++;
  }
  for (const e of K2545_REF) {
    if (e.k === 2 && e.label === 't1' && !full) { console.log('SKIP N68 2|t1 (use --full)'); continue; }
    if (opts.k && e.k !== opts.k) continue;
    const sc = subcaseContexts(ctx, e.k).find(s => s.label === e.label);
    if (!sc) { console.log(`FAIL N68 ${e.k}|${e.label}: NO SUBCASE`); bad++; continue; }
    const r = runSubcase(ctx, sc, {});
    const ok = r.enumerated === e.enum && r.closed === e.closed && r.cyclic === e.cyclic;
    console.log(`${ok ? 'PASS' : 'FAIL'} N68 ${e.k}|${e.label}: ${r.enumerated}/${r.closed}/${r.cyclic} (expect ${e.enum}/${e.closed}/${e.cyclic})`);
    ok ? pass++ : bad++;
  }
  console.log(`N68REG: pass=${pass} bad=${bad} (full=${full})`);
  process.exitCode = bad ? 1 : 0;
}

function controlSuite() {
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
}

// ---------- control helpers ----------
function controlVerts(ctx, assign) {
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
