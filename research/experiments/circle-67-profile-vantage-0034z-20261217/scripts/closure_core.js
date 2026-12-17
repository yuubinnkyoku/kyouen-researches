'use strict';
// closure_core.js — shared core for the direction-window closure family
// (K2541 n=70 / K2542 n=69 / K2545 n=68), generalized to arbitrary (nBoard, M).
// Extracted verbatim in semantics from the published 2150z engine
// (scripts/n68_closure.js, blob f1f207f0d972052977db575b9f52adf888018814):
// primitives, isqrt24, PLO12 prefix sums, budget, domain forcing by
// Lmax = BUD_2 - P(M-1), t-structure decomposition, assignment builder,
// exact integer circumcircle, angle comparator.
const E12 = 1e12;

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
  let r = Math.round(Math.sqrt(v2) * 1e12);
  const target = BigInt(v2) * 10n ** 24n;
  let rb = BigInt(r);
  while (rb * rb > target) rb--;
  while ((rb + 1n) * (rb + 1n) <= target) rb++;
  return Number(rb);
}

const PLO12 = [0];
{
  let s = 0;
  for (const v of PRIM) { s += isqrt24(v[2]); PLO12.push(s); }
}

function budgetNum(nBoard, k) { return 4 * (nBoard - 1) * 408 - 239 * k; }
function bfloor(nBoard, k) { return Math.floor(budgetNum(nBoard, k) * E12 / 408); }

// context for board nBoard, target m = M.
// domain forcing: any W element with flo > Lmax = BUD_2 - P(M-1) forces
// sum flo(W) >= P(M-1) + flo > BUD_2 >= BUD_k for all k in {2,3,4}.
function buildCtx(nBoard, M) {
  const bud2 = bfloor(nBoard, 2);
  const lmax = bud2 - PLO12[M - 1];
  const DOM = PRIM.filter(v => isqrt24(v[2]) <= lmax);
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
  return { nBoard, M, bud2, lmax, NP, csize, DOM, FLO, TOT, ORDER, ANGLE };
}

// context with an explicit length cap (control contexts only, mirrors the
// published C1/C2 domFilter; the Lmax forcing argument is not applied)
function buildCtxCap(nBoard, M, l2cap) {
  const DOM = PRIM.filter(v => v[2] <= l2cap);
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
  return { nBoard, M, bud2: bfloor(nBoard, 2), lmax: null, NP, csize, DOM, FLO, TOT, ORDER, ANGLE };
}

function angleCmpIdx(DOM) { return (ia, ib) => angleCmp(DOM[ia], DOM[ib]); }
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

// exact integer circumcircle through verts[0] (published 2150z semantics)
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
  if (!foundB) return { cyc: false, deg: true };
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
  return [[]].concat(out);
}

function subcaseLabel(sub) {
  if (!sub.length) return 't1';
  const c = { 1: 'u', 2: 'd', 5: 'q' };
  return sub.map(([j, L2]) => (c[L2] || ('L' + L2 + 'x')) + (j + 1)).join('+');
}

function combinations(n, k) {
  const out = [];
  if (k === 0) { out.push([]); return out; }
  const cur = [];
  function rec(start) {
    if (cur.length === k) { out.push(cur.slice()); return; }
    for (let i = start; i < n && n - i >= k - cur.length; i++) {
      cur.push(i); rec(i + 1); cur.pop();
    }
  }
  rec(0);
  return out;
}
function comb(n, k) {
  if (k === 0) return 1;
  if (k > n) return 0;
  let r = 1;
  for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1);
  return r;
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

// per-k subcase contexts (published semantics; windowHi = bfloor - P(M)).
// Generalization beyond the published n<=68 engines: a t-structure whose
// terms cannot be assigned distinct directions within its length classes
// (e.g. five unit-vector terms over the 4-element unit class) has NO valid
// assignment, hence is unrealizable and VACUOUS. The published engines threw
// on this (it never triggers for n<=68 windows); here vacuous subcases are
// dropped from the enumeration and reported separately — the t-structure
// cover remains complete because a vacuous structure admits no realization.
function subcaseContextsSafe(ctx, k) {
  const windowHi = bfloor(ctx.nBoard, k) - PLO12[ctx.M];
  const subs = decompose(ctx, windowHi);
  const out = [];
  const vacuous = [];
  for (const sub of subs) {
    const label = subcaseLabel(sub);
    const extraLo = sub.reduce((a, [j, L2]) => a + isqrt24(j * j * L2), 0);
    const bound = Math.floor((budgetNum(ctx.nBoard, k) * E12 - 408 * extraLo) / 408);
    if (bound > bfloor(ctx.nBoard, k)) throw new Error('bound exceeds budget');
    const req = ctx.TOT - bound;
    const assigns = buildAssignments(ctx, sub);
    if (!assigns.length) { vacuous.push({ label, reason: 'no distinct-direction assignment' }); continue; }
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
  return { subs: out, vacuous };
}

function subcaseContexts(ctx, k) {
  const r = subcaseContextsSafe(ctx, k);
  if (r.vacuous.length) throw new Error('vacuous subcases at n=' + ctx.nBoard + ' (use subcaseContextsSafe)');
  return r.subs;
}

module.exports = {
  E12, PRIM, isqrt24, PLO12, budgetNum, bfloor, buildCtx, buildCtxCap, angleCmp,
  circumInt, lengthClassVecs, decompose, subcaseLabel, combinations, comb,
  buildAssignments, subcaseContexts, subcaseContextsSafe,
};
