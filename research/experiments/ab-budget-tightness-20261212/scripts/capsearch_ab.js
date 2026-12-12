// capsearch_ab.js — exact capacity search for the curve q=4 game on B(a,b,m).
// Sound & complete over column profiles (k_i <= 3), canonical under the
// rectangle grid automorphism group; global height-flip canonicalization at
// column 0.  2+2 vertical-pair quads are handled EXACTLY by pairwise-distinct
// pair sums (chord perpendicular-bisector argument: two vertical pairs are
// concyclic iff their height sums coincide; 2+2 collinear is impossible), so
// the quad index stores only 1+1+1+1 and 2+1+1 quads, indexed by max column
// with incremental trigger arming.  Pruning: P1 armed-entry conflict, pair-sum
// disjointness, P2 one-column pair-sum lookahead, P4 global pair-sum budget.
// Mono value ordering for fast witness finding.
'use strict';
const { genQuads, forbidden4 } = require('./ablib.js');

const LOBITS = 25;
const TIMEOUT = { timeout: true };
function popcnt(x) { x = x >>> 0; let c = 0; while (x) { x &= x - 1; c++; } return c; }

function gridAutos(a, b) {
  const C = a * b;
  const id = Array.from({ length: C }, (_, i) => i);
  const xf = id.slice(); const yf = id.slice();
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) {
    xf[x * b + y] = (a - 1 - x) * b + y;
    yf[x * b + y] = x * b + (b - 1 - y);
  }
  const gens = [xf, yf];
  if (a === b) {
    const tr = id.slice();
    for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) tr[x * b + y] = y * b + x;
    gens.push(tr);
  }
  const key = p => p.join(',');
  const set = new Map([[key(id), id]]);
  const queue = [id];
  while (queue.length) {
    const p = queue.pop();
    for (const g of gens) {
      const r = new Array(C);
      for (let i = 0; i < C; i++) r[i] = p[g[i]];
      const k2 = key(r);
      if (!set.has(k2)) { set.set(k2, r); queue.push(r); }
    }
  }
  return [...set.values()];
}

function minPairs(N, C) {
  if (N <= C) return 0;
  if (N <= 2 * C) return N - C;
  if (N <= 3 * C) return 2 * N - 3 * C;
  return Infinity;
}
function nBudget(m, C) {
  const B = Math.max(0, 2 * m - 3);
  if (B >= 3 * C) return 3 * C;
  if (B >= C) return Math.min(3 * C, Math.floor((B + 3 * C) / 2));
  return Math.min(2 * C, C + B);
}

function buildOptions(m) {
  const perK = [];
  for (let k = 0; k <= 3; k++) {
    const list = [];
    const bits = [];
    (function rec(start, need) {
      if (need === 0) {
        let mask = 0, sumLo = 0, sumHi = 0;
        const sums = [];
        for (let i = 0; i < bits.length; i++) for (let j = i + 1; j < bits.length; j++) {
          const s = bits[i] + bits[j];
          sums.push(s);
          if (s < LOBITS) sumLo |= 1 << s; else sumHi |= 1 << (s - LOBITS);
        }
        let flip = 0;
        for (const h of bits) { mask |= 1 << h; flip |= 1 << (m - 1 - h); }
        list.push({ mask, sumLo, sumHi, flip, sums });
        return;
      }
      for (let h = start; h < m; h++) { bits.push(h); rec(h + 1, need - 1); bits.pop(); }
    })(0, k);
    perK.push(list);
  }
  return perK;
}

function monoScore(opt, i, k) {
  if (k < 2) return 0;
  let sc = 0;
  for (let u = 0; u < opt.sums.length; u++) sc += Math.abs(opt.sums[u] - (k * i + 1 + u));
  return sc;
}

// Build per-(a,b,m) structures from feas-mode quads (as produced by genQuads).
function buildStructures(a, b, m, quads) {
  const DIRECT22 = !!process.env.KX_22DIRECT;
  const C = a * b;
  const trigCols = [], trigMasks = [], entMax = [], entMc = [], entN = [];
  let n22 = 0, n211 = 0, n1111 = 0;
  for (const q of quads) {
    const byCol = new Map();
    for (const [c, h] of q) byCol.set(c, (byCol.get(c) || 0) | (1 << h));
    const cols = [...byCol.keys()].sort((x, y) => x - y);
    const masks = cols.map(c => byCol.get(c));
    if (cols.length === 2) {
      n22++;
      if (DIRECT22) { trigCols.push([cols[0]]); trigMasks.push([masks[0]]); entMax.push(cols[1]); entMc.push(masks[1]); entN.push(1); }
      continue;
    }
    if (cols.length === 4) n1111++; else n211++;
    const tc = cols.slice(0, -1), tm = masks.slice(0, -1);
    trigCols.push(tc); trigMasks.push(tm);
    entMax.push(cols[cols.length - 1]); entMc.push(masks[masks.length - 1]);
    entN.push(tc.length);
  }
  const nE = entMax.length;
  const trigE = Array.from({ length: C }, () => []);
  const trigM = Array.from({ length: C }, () => []);
  for (let e = 0; e < nE; e++) for (let t = 0; t < entN[e]; t++) {
    trigE[trigCols[e][t]].push(e);
    trigM[trigCols[e][t]].push(trigMasks[e][t]);
  }
  const perK = buildOptions(m);
  const optOrder = [];
  for (let c = 0; c < C; c++) {
    const byK = [];
    for (let k = 0; k <= 3; k++) {
      const lst = perK[k].slice();
      lst.sort((o1, o2) => monoScore(o1, c, k) - monoScore(o2, c, k) || o1.mask - o2.mask);
      byK.push(lst);
    }
    optOrder.push(byK);
  }
  return {
    a, b, m, C, perK, optOrder, autos: gridAutos(a, b),
    entN, entMax, entMc, trigE, trigM,
    alive: new Int32Array(nE),
    armedByMax: Array.from({ length: C }, () => []),
    dirty: false,
    counts: { q22: n22, q211: n211, q1111: n1111 },
  };
}

function isCanon(k, autos) {
  for (const g of autos) {
    for (let i = 0; i < k.length; i++) {
      if (k[i] !== k[g[i]]) { if (k[i] < k[g[i]]) return false; break; }
    }
  }
  return true;
}
// Canonical-profile enumeration with incremental symmetry pruning.
// For each auto g, image[p] = k[g[p]]; the k >= image comparison is resolved
// incrementally: position p's comparison becomes possible at DFS step
// max(p, g(p)). A difference at position q decides only when no still-pending
// (uncompared) position exists before q. A branch is pruned as soon as some
// auto decides k < image (all extensions share the prefix, so sound).
function enumerateProfiles(C, N, autos) {
  const nA = autos.length;
  // sched[a][i] = positions p resolving at step i (p <= i, max(p,g(p))===i, g(p)!==p)
  const sched = autos.map(g => {
    const s = Array.from({ length: C }, () => []);
    for (let p = 0; p < C; p++) {
      if (g[p] === p) continue;
      const i = Math.max(p, g[p]);
      s[i].push(p);
    }
    return s;
  });
  // full pending masks
  const fullPend = autos.map(g => {
    let m = 0;
    for (let p = 0; p < C; p++) if (g[p] !== p) m |= 1 << p;
    return m;
  });
  const out = [];
  const cur = new Array(C).fill(0);
  const kfd = new Int32Array(nA).fill(-1);        // known first differing position
  const pend = new Int32Array(nA);               // pending (uncompared) position mask
  const dec = new Int8Array(nA);                 // 0 alive, 1 satisfied, -1 dead
  for (let a = 0; a < nA; a++) pend[a] = fullPend[a];
  function rec(i, rem) {
    if (i === C) {
      if (rem === 0) {
        for (let a = 0; a < nA; a++) if (dec[a] === -1) return;
        out.push(cur.slice());
      }
      return;
    }
    if (rem > 3 * (C - i)) return;
    const hi = Math.min(3, rem);
    for (let v = 0; v <= hi; v++) {
      if (rem - v > 3 * (C - 1 - i)) continue;
      cur[i] = v;
      // update auto states
      let dead = false;
      const savedKfd = [], savedPend = [], savedDec = [];
      for (let a = 0; a < nA; a++) {
        savedKfd.push(kfd[a]); savedPend.push(pend[a]); savedDec.push(dec[a]);
        if (dec[a] !== 0) continue;
        const g = autos[a];
        const sc = sched[a][i];
        for (let t = 0; t < sc.length; t++) {
          const p = sc[t];
          pend[a] &= ~(1 << p);
          if (cur[p] !== cur[g[p]] && (kfd[a] === -1 || p < kfd[a])) kfd[a] = p;
        }
        if (kfd[a] !== -1 && (pend[a] & ((1 << kfd[a]) - 1)) === 0) {
          dec[a] = cur[kfd[a]] < cur[g[kfd[a]]] ? -1 : 1;
          if (dec[a] === -1) dead = true;
        }
      }
      if (!dead) rec(i + 1, rem - v);
      for (let a = 0; a < nA; a++) { kfd[a] = savedKfd[a]; pend[a] = savedPend[a]; dec[a] = savedDec[a]; }
    }
    cur[i] = 0;
  }
  rec(0, N);
  return out;
}

function makeSearcher(st, prof, deadline) {
  if (st.dirty) {
    st.alive.fill(0);
    for (let i = 0; i < st.C; i++) st.armedByMax[i].length = 0;
    st.dirty = false;
  }
  const { C, m, entN, entMax, entMc, trigE, trigM, alive, armedByMax, optOrder, perK } = st;
  const cols = new Uint32Array(C);
  const k = prof;
  const remPairs = new Int32Array(C + 1);
  for (let i = C; i >= 0; i--) remPairs[i] = i === C ? 0 : remPairs[i + 1] + (k[i] * (k[i] - 1)) / 2;
  const usable = Math.max(0, 2 * m - 3);
  const NOFLIP = !!process.env.KX_NOFLIP, NOP2 = !!process.env.KX_NOP2, NOP4 = !!process.env.KX_NOP4, NOSUM = !!process.env.KX_NOSUM;
  let nodes = 0, uLo = 0, uHi = 0;
  function dfs(c) {
    if (((++nodes) & 1023) === 0 && Date.now() > deadline) throw TIMEOUT;
    if (c === C) return true;
    const kk = k[c];
    const opts = optOrder[c][kk];
    const armed = armedByMax[c];
    for (let oi = 0; oi < opts.length; oi++) {
      const opt = opts[oi];
      const S = opt.mask;
      if (c === 0 && !NOFLIP && S > opt.flip) continue;
      if (!NOSUM && ((opt.sumLo & uLo) | (opt.sumHi & uHi))) continue;
      let bad = false;
      for (let t = 0; t < armed.length; t++) if ((entMc[armed[t]] & S) === entMc[armed[t]]) { bad = true; break; }
      if (bad) continue;
      if (!NOP2 && c + 1 < C && k[c + 1] >= 2) {
        const kn = k[c + 1], nlo = uLo | opt.sumLo, nhi = uHi | opt.sumHi;
        let ok = false;
        for (let i = 0; i < perK[kn].length; i++) {
          const o2 = perK[kn][i];
          if (!((o2.sumLo & nlo) | (o2.sumHi & nhi))) { ok = true; break; }
        }
        if (!ok) continue;
      }
      const rp = remPairs[c + 1];
      if (!NOP4 && rp > 0) {
        const usedCnt = popcnt(uLo | opt.sumLo) + popcnt(uHi | opt.sumHi);
        if (rp > usable - usedCnt) continue;
      }
      cols[c] = S; uLo |= opt.sumLo; uHi |= opt.sumHi;
      const fired = [], armedMaxes = [];
      const tE = trigE[c], tM = trigM[c], nT = tE.length;
      for (let t = 0; t < nT; t++) {
        if ((tM[t] & S) === tM[t]) {
          const e = tE[t];
          if (++alive[e] === entN[e]) { armedByMax[entMax[e]].push(e); armedMaxes.push(entMax[e]); }
          fired.push(e);
        }
      }
      if (dfs(c + 1)) return true;
      for (let j = armedMaxes.length - 1; j >= 0; j--) armedByMax[armedMaxes[j]].pop();
      for (let j = fired.length - 1; j >= 0; j--) alive[fired[j]]--;
      cols[c] = 0; uLo &= ~opt.sumLo; uHi &= ~opt.sumHi;
    }
    return false;
  }
  function dfsTop(c) {
    try {
      const r = dfs(c);
      if (r) st.dirty = true;
      return r;
    } catch (e) {
      st.dirty = true;
      throw e;
    }
  }
  return {
    dfs: dfsTop,
    nodes: () => nodes,
    cols: () => cols,
  };
}

// Search all canonical profiles for a witness of size N on B(a,b,m).
function searchCapacity(a, b, m, N, st, deadlineMs) {
  const profiles = enumerateProfiles(st.C, N, st.autos);
  let total = 0;
  let pi = 0;
  for (const prof of profiles) {
    if ((++pi & 255) === 0 && Date.now() > deadlineMs) return { status: 'TIMEOUT', nodes: total, profiles: profiles.length };
    const s = makeSearcher(st, prof, deadlineMs);
    try {
      if (s.dfs(0)) return { status: 'SAT', witness: Array.from(s.cols()), profile: prof, nodes: s.nodes(), profiles: profiles.length };
    } catch (e) {
      if (e === TIMEOUT) return { status: 'TIMEOUT', nodes: s.nodes(), profiles: profiles.length };
      throw e;
    }
    total += s.nodes();
  }
  return { status: 'UNSAT', nodes: total, profiles: profiles.length };
}

if (require.main === module) {
  const mode = process.argv[2];
  const fs = require('fs');
  if (mode === 'budget') {
    const C = +process.argv[3], m1 = +process.argv[4], m2 = +process.argv[5];
    for (let m = m1; m <= m2; m++) console.log(`m=${m} C=${C} N_budget=${nBudget(m, C)}`);
  } else if (mode === 'single') {
    const a = +process.argv[3], b = +process.argv[4], m = +process.argv[5];
    const maxsec = +process.argv[6], N = +process.argv[7], out = process.argv[8];
    const g = genQuads(a, b, m, forbidden4, 'feas');
    const st = buildStructures(a, b, m, g.quads);
    const t0 = Date.now();
    const res = searchCapacity(a, b, m, N, st, Date.now() + maxsec * 1000);
    res.a = a; res.b = b; res.m = m; res.N = N; res.elapsed = Date.now() - t0;
    res.quadsFeas = g.count; res.quadCounts = st.counts;
    if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
    console.log(JSON.stringify({ status: res.status, N, nodes: res.nodes, elapsed: res.elapsed }));
    if (res.status === 'SAT') console.log('cols=[' + res.witness.join(',') + ']');
  } else if (mode === 'capacity') {
    const a = +process.argv[3], b = +process.argv[4], m = +process.argv[5];
    const perSec = +process.argv[6], out = process.argv[7];
    const C = a * b;
    const g = genQuads(a, b, m, forbidden4, 'feas');
    const st = buildStructures(a, b, m, g.quads);
    let N = nBudget(m, C);
    const gaps = [];
    while (N >= 0) {
      const t0 = Date.now();
      const res = searchCapacity(a, b, m, N, st, Date.now() + perSec * 1000);
      console.error(`N=${N} ${res.status} nodes=${res.nodes} ${((Date.now() - t0) / 1000).toFixed(1)}s`);
      if (res.status === 'SAT') {
        const rec = { a, b, m, N, capacity: gaps.length ? undefined : N, lowerBound: N, gaps, budgetTight: N === nBudget(m, C), saturated: N === 3 * C, witness: res.witness, k: res.profile, nodes: res.nodes };
        if (out) fs.writeFileSync(out, JSON.stringify(rec, null, 1));
        console.log(JSON.stringify({ capacity: rec.capacity, lowerBound: N, gaps, saturated: rec.saturated }));
        console.log('cols=[' + res.witness.join(',') + ']');
        break;
      }
      if (res.status === 'TIMEOUT') gaps.push(N);
      N--;
    }
  } else {
    console.error('modes: budget <C> <m1> <m2> | single <a> <b> <m> <maxsec> <N> <out> | capacity <a> <b> <m> <perSec> <out>');
    process.exit(1);
  }
}
module.exports = { gridAutos, minPairs, nBudget, buildStructures, enumerateProfiles, searchCapacity, makeSearcher, LOBITS };
