#!/usr/bin/env node
'use strict';
// profile67.js — class-state profile engine for the direction-window closure
// family, built for the n=67 closure (and reusable as a counting vantage for
// K2541/K2542/K2545).
//
// ALGORITHM (structurally distinct from all published engines):
//   The published engines (K2541/K2542/K2545 forward DFS, 2105z/2300z
//   complementary-side DFS) enumerate vector-level subsets E of size csize
//   with a floor-sum prune (29.69B leaves at n=68) and filter closure at the
//   leaves. This engine works on the W side at the LENGTH-CLASS level:
//   within a length class every vector has the same flo12, so the budget
//   constraint depends only on the per-class counts. Per class a state
//   table (n, sx, sy) -> {count, subset masks} is built over the free pool
//   (class vectors minus the pinned directions of the assignment). A
//   profile DFS over classes with an exact suffix-min budget prune
//     - COUNTS the closed sets as products of per-class ways (no vector
//       subset is ever walked), and
//     - MATERIALIZES exactly the closed sets (each once) by branching over
//       the actual per-class subsets, then applies the published integer
//       circumcircle cyclicity test (K2541 necessity) on the chord multiset.
//   The W-side budget identity: sum flo(W) <= bound (bound = BUD_k - extraLo,
//   the published certified bound), closure: sum_{d in W} t_d w_d = 0 with
//   t_d = j+1 on pinned dirs, i.e. sum_{free} w = target = -(tv + sum w_pinned)
//   where tv = sum j*w_pinned. Every closed set of the published E-side
//   leaf filter corresponds to exactly one W here (W = domain \ E), so the
//   closed counts are directly comparable.
//
// Soundness/completeness notes:
//   - budget prune s + sufmin[i+1][rem] > effBound is a necessary condition
//     (sufmin = exact min flo of rem items from the free pools of classes
//     i+1.., per-class multiplicity capped by mfree) — never prunes a
//     feasible completion.
//   - per-class n is capped by the exact free pool size mfree_i.
//   - a t-structure with no distinct-direction assignment is VACUOUS
//     (unrealizable) and dropped from the enumeration; the dropped list is
//     reported (first appears in the chain at n=67: u2*4+u3 needs five
//     distinct unit vectors over the 4-element unit class).
//   - the profile DFS enumerates each closed set exactly once (per-class
//     subsets are disjoint across classes; each W determines its per-class
//     parts uniquely).
//
// Deterministic. stdlib only. Node >= 18.

const fs = require('fs');
const C = require('./closure_core.js');
const { PLO12, bfloor, budgetNum, buildCtx, subcaseContextsSafe, isqrt24,
  circumInt, subcaseLabel } = C;

// ---------- class framework ----------
class ClassFramework {
  constructor(ctx) {
    this.ctx = ctx;
    const l2set = [...new Set(ctx.DOM.map(v => v[2]))].sort((a, b) => a - b);
    this.classes = l2set.map(l2 => ({
      l2,
      flo: isqrt24(l2),
      idxs: ctx.DOM.map((v, i) => [v[2], i]).filter(([l]) => l === l2).map(([, i]) => i),
    }));
    this.L = this.classes.length;
    // angle rank of every domain vector
    this.angleRank = new Int32Array(ctx.NP);
    ctx.ANGLE.forEach((idx, r) => { this.angleRank[idx] = r; });
    // cache: classIdx -> Map(mask -> {cnt: Map(key->count), subs: Map(key->mask[])}
    this.cache = new Map();
    for (let i = 0; i < this.L; i++) this.cache.set(i, new Map());
  }

  // state tables for one class with the pinned vectors (domain indices)
  // excluded. mask = bitmask over the class idxs order.
  tableFor(ci, removedIdxs) {
    const cls = this.classes[ci];
    let mask = 0;
    for (const r of removedIdxs) {
      const pos = cls.idxs.indexOf(r);
      if (pos >= 0) mask |= (1 << pos);
    }
    let t = this.cache.get(ci).get(mask);
    if (t) return t;
    const free = cls.idxs.filter((_, pos) => !(mask & (1 << pos)));
    const cnt = new Map();   // key -> count
    const subs = new Map();  // key -> array of uint16 subset masks (over cls.idxs positions)
    cnt.set(this.key(0, 0, 0), 1);
    subs.set(this.key(0, 0, 0), [0]);
    for (let vi = 0; vi < free.length; vi++) {
      const pos = cls.idxs.indexOf(free[vi]);
      const vx = this.ctx.DOM[free[vi]][0], vy = this.ctx.DOM[free[vi]][1];
      const add = [];
      for (const [k, c] of cnt) {
        const [n, sx, sy] = this.unkey(k);
        add.push([this.key(n + 1, sx + vx, sy + vy), c, 1 << pos]);
      }
      for (const [k, c] of add) cnt.set(k, (cnt.get(k) || 0) + c);
      for (const [k, , m] of add) {
        if (!subs.has(k)) subs.set(k, []);
      }
      // rebuild subs incrementally: subsets containing the new vector
      const addSubs = [];
      for (const [k, arr] of subs) {
        const [n, sx, sy] = this.unkey(k);
        const k2 = this.key(n + 1, sx + vx, sy + vy);
        for (const m of arr) addSubs.push([k2, m | (1 << pos)]);
      }
      for (const [k2, m2] of addSubs) {
        if (!subs.has(k2)) subs.set(k2, []);
        subs.get(k2).push(m2);
      }
    }
    t = { cnt, subs, mask, freeSize: free.length };
    this.cache.get(ci).set(mask, t);
    return t;
  }

  key(n, sx, sy) { return ((n + 32) * 4096 + (sx + 2048)) * 4096 + (sy + 2048); }
  unkey(k) {
    const sy = (k % 4096) - 2048;
    const rest = (k - (k % 4096)) / 4096;
    const sx = (rest % 4096) - 2048;
    return [((rest - (rest % 4096)) / 4096) - 32, sx, sy];
  }

  // exact suffix-min flo of rem items from classes i.. (free pools)
  sufminTables(mfree) {
    const L = this.L, need = mfree.need;
    const INF = Number.MAX_SAFE_INTEGER;
    const suf = [];
    for (let i = 0; i <= L; i++) suf.push(new Float64Array(need + 1).fill(INF));
    for (let i = 0; i <= L; i++) suf[i][0] = 0;
    for (let i = L - 1; i >= 0; i--) {
      const fi = this.classes[i].flo, cap = mfree.cap[i];
      for (let c = 1; c <= need; c++) {
        let best = suf[i + 1][c];
        for (let kk = 1; kk <= Math.min(cap, c); kk++) {
          const v = kk * fi + suf[i + 1][c - kk];
          if (v < best) best = v;
        }
        suf[i][c] = best;
      }
    }
    return suf;
  }
}

// ---------- per-assignment counting / materialization ----------
// sc: subcase context; assign: {dirs, jmap, tv}
// returns {closed, cyclic, degenerate, visited, cycHits}
function runAssignment(fw, sc, assign, opts) {
  const o = opts || {};
  const ctx = fw.ctx;
  const M = ctx.M;
  const pinned = assign.dirs;
  const need = M - pinned.length;
  // free flo budget
  let pinnedFlo = 0, pinnedWx = 0, pinnedWy = 0;
  for (const d of pinned) {
    pinnedFlo += ctx.FLO[d];
    pinnedWx += ctx.DOM[d][0]; pinnedWy += ctx.DOM[d][1];
  }
  const effBound = sc.bound - pinnedFlo;
  const tx = -assign.tv[0] - pinnedWx, ty = -assign.tv[1] - pinnedWy;
  // per-class free caps + tables
  const L = fw.L;
  const caps = new Int32Array(L);
  const tables = [];
  for (let ci = 0; ci < L; ci++) {
    const t = fw.tableFor(ci, pinned);
    caps[ci] = t.freeSize;
    tables.push(t);
  }
  const mfree = { cap: caps, need };
  const suf = fw.sufminTables(mfree);
  // group states by n for speed
  const byN = tables.map(t => {
    const g = new Map();
    for (const [k, c] of t.cnt) {
      const n = fw.unkey(k)[0];
      if (!g.has(n)) g.set(n, []);
      const [ , sx, sy] = fw.unkey(k);
      g.get(n).push([sx, sy, c, k]);
    }
    for (const [, arr] of g) arr.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    return g;
  });

  const materialize = !!o.materialize;
  let closed = 0, cyclic = 0, degenerate = 0, visited = 0;
  const cycHits = [];
  // cyclic check state
  const inW = new Uint8Array(ctx.NP);
  const vx = new Int32Array(ctx.NP + 2), vy = new Int32Array(ctx.NP + 2);

  function cyclicCheck() {
    // W = free (inW=1) + pinned (inW=1 via caller) ; jmap weights
    let x = 0, y = 0, nv = 1;
    vx[0] = 0; vy[0] = 0;
    for (let p = 0; p < ctx.NP; p++) {
      const idx = ctx.ANGLE[p];
      if (!inW[idx]) continue;
      const mult = assign.jmap.has(idx) ? assign.jmap.get(idx) + 1 : 1;
      x += mult * ctx.DOM[idx][0];
      y += mult * ctx.DOM[idx][1];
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
      for (let p = 0; p < ctx.NP; p++) { const idx = ctx.ANGLE[p]; if (inW[idx]) W.push(idx); }
      cycHits.push({ W, dirs: pinned, jmap: [...assign.jmap.entries()] });
    }
  }

  const choice = new Array(L).fill(null); // per class: subset mask (materialize)

  const prog = o.progress ? { fn: o.progress, mask: (1 << 24) - 1 } : null;
  function rec(i, rem, s, sx, sy, prod) {
    visited++;
    if (prog && (visited & prog.mask) === 0) prog.fn(closed, visited);
    if (rem === 0) {
      if (sx === tx && sy === ty) {
        closed += materialize ? 1 : prod;
        if (materialize) {
          // build W
          for (let ci = 0; ci < L; ci++) {
            if (choice[ci] !== null) {
              for (let pos = 0; pos < fw.classes[ci].idxs.length; pos++) {
                if (choice[ci] & (1 << pos)) inW[fw.classes[ci].idxs[pos]] = 1;
              }
            }
          }
          for (const d of pinned) inW[d] = 1;
          cyclicCheck();
          for (let ci = 0; ci < L; ci++) {
            if (choice[ci] !== null) {
              for (let pos = 0; pos < fw.classes[ci].idxs.length; pos++) {
                if (choice[ci] & (1 << pos)) inW[fw.classes[ci].idxs[pos]] = 0;
              }
            }
          }
          for (const d of pinned) inW[d] = 0;
        }
      }
      return;
    }
    if (i >= L) return;
    if (s + suf[i][rem] > effBound) return;
    const g = byN[i];
    const fi = fw.classes[i].flo;
    const cap = Math.min(caps[i], rem);
    for (let n = 0; n <= cap; n++) {
      const ns = s + n * fi;
      if (ns + suf[i + 1][rem - n] > effBound) continue;
      const states = g.get(n);
      if (!states) continue;
      if (!materialize) {
        for (const [ax, ay, ways] of states) {
          rec(i + 1, rem - n, ns, sx + ax, sy + ay, prod * ways);
        }
      } else {
        const subsByState = tables[i].subs;
        for (const [ax, ay, , k] of states) {
          const subs = subsByState.get(k) || [];
          for (const m of subs) {
            choice[i] = m;
            rec(i + 1, rem - n, ns, sx + ax, sy + ay, prod);
          }
          choice[i] = null;
        }
      }
    }
  }
  rec(0, need, 0, 0, 0, 1);
  return { closed, cyclic, degenerate, visited, cycHits };
}

module.exports = { ClassFramework, runAssignment };
