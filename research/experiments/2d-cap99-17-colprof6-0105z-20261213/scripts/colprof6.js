// colprof6.js — colprof5 + checkpoint/resume + progress log.
//
// SEARCH LOGIC IS IDENTICAL to the published colprof5.js (node-exact):
// the traversal order, pruning, counters, and witness reporting are
// unchanged. The only additions are operational:
//   (1) dfs path recording (one {x,s,c} choice per active level),
//   (2) periodic ATOMIC checkpoint writes at dfs entries (tmp+rename),
//       taken BEFORE nodes++ so a resumed run re-counts that entry,
//   (3) resume by replaying the recorded path (pure state application,
//       no counter side effects) and calling dfs at the saved level,
//   (4) progress prints at each checkpoint.
// Counters (nodes/sumPruned/checks) are saved/restored, so a run that
// completes after any number of interruptions reports the EXACT same
// nodes/sumPruned/checks as an uninterrupted colprof5 run.
// Resume safety: the traversal is deterministic, and a checkpoint at
// dfs entry E captures "everything before E is done"; replaying E's
// path reproduces E's (m, used, cur, placed) bit-exactly because each
// recorded choice was conflict-free and okPoint-valid when originally
// applied, and OR-accumulation is order-independent.
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function popcount32(x) { x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }
function minPairs(r, c) { if (r <= c) return 0; if (r <= 2 * c) return r - c; return 2 * r - 3 * c; }

function colProf6(a, b, T, deadlineMs, opts) {
  opts = opts || {};
  const ckptMs = opts.ckptMs || 30000;
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const W = Math.ceil(n / 32);
  const SW = Math.ceil((2 * b - 2) / 32);
  const bitOf = (i) => { const w = new Array(W).fill(0); w[i >> 5] |= 1 << (i & 31); return w; };
  const trig = Array.from({ length: n }, () => []);
  for (const [i, j, k, l] of quads) {
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    const or3 = (x, y, z) => { const m = new Array(W); for (let t = 0; t < W; t++) m[t] = x[t] | y[t] | z[t]; return m; };
    trig[i].push(or3(bj, bk, bl));
    trig[j].push(or3(bi, bk, bl));
    trig[k].push(or3(bi, bj, bl));
    trig[l].push(or3(bi, bj, bk));
  }
  const kmax = Math.min(3, b);
  const subs = [];
  for (let x = 0; x < a; x++) {
    const bySize = [{ pts: [], sm: new Array(SW).fill(0) }];
    for (let s = 1; s <= kmax; s++) {
      const lst = [];
      const rec = (start, acc) => {
        if (acc.length === s) {
          const sm = new Array(SW).fill(0);
          for (let i = 0; i < s; i++) for (let j = i+1; j < s; j++) { const s2 = acc[i] + acc[j]; sm[(s2 - 1) >> 5] |= 1 << ((s2 - 1) & 31); }
          lst.push({ pts: acc.map(z => x * b + z), sm });
          return;
        }
        for (let z = start; z < b; z++) rec(z + 1, [...acc, z]);
      };
      rec(0, []);
      bySize.push(lst);
    }
    subs.push(bySize);
  }
  const sumAvailMask = [];
  for (let t = 0; t < SW; t++) {
    const lo = 32 * t + 1, hi = Math.min(32 * t + 32, 2 * b - 3);
    let m = 0;
    for (let s = lo; s <= hi; s++) m |= 1 << ((s - 1) & 31);
    sumAvailMask.push(m);
  }
  const countFreeSums = (used) => { let c = 0; for (let t = 0; t < SW; t++) c += popcount32(sumAvailMask[t] & ~used[t]); return c; };
  let nodes = 0, sumPruned = 0, checks = 0, witness = null;
  const cur = [];
  const path = []; // {x, s, c} for levels 0..depth-1
  function okPoint(p, m) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) {
      checks++;
      const t = tl[i];
      let fire = true;
      for (let w = 0; w < W; w++) if ((t[w] & m[w]) !== t[w]) { fire = false; break; }
      if (fire) return false;
    }
    return true;
  }
  const t0 = Date.now();
  let lastCkpt = t0, ckptWrites = 0, ckptErrors = 0, wallPriorMs = 0;
  function writeCkpt(x, placed) {
    if (!opts.ckptPath) return;
    try {
      const obj = { engine: 'colprof6', a, b, T, x, placed,
        path: path.map(p => ({ x: p.x, s: p.s, c: p.c })),
        nodes, sumPruned, checks, wallMs: (Date.now() - t0) + wallPriorMs, ts: Date.now() };
      const tmp = opts.ckptPath + '.tmp';
      fs.writeFileSync(tmp, JSON.stringify(obj));
      fs.renameSync(tmp, opts.ckptPath);
      ckptWrites++;
    } catch (e) { ckptErrors++; }
  }
  // dfs(x, placed, m, used, startChoice):
  //   startChoice === null → normal full exploration of this subtree.
  //   startChoice === {s, c} → RESUME mode: silently apply the recorded
  //     choice (no counting: its pre-choice iterations are already included
  //     in the restored counters), recurse with the next recorded choice
  //     (or null at the deepest level), and after the child returns,
  //     continue this level's loop from just after the recorded choice,
  //     WITH counting. This reconstructs the full ancestor chain so that
  //     exhausting the deepest frame unwinds into the parents' remaining
  //     loops exactly like the original run.
  function dfs(x, placed, m, used, startChoice) {
    if (witness !== null) return;
    if (placed === T) { witness = cur.slice(); return; }
    if (x === a) return;
    const now = Date.now();
    if (!startChoice) {
      // chain-replay ancestor frames (startChoice != null) were already
      // counted in the restored counters: skip their nodes++ and never
      // checkpoint mid-replay (a partial-path ckpt would be unsound).
      if (now - lastCkpt >= ckptMs) {
        writeCkpt(x, placed);
        const wallTot = (now - t0) + wallPriorMs;
        console.log(`[ckpt] wall=${(wallTot/1000)|0}s nodes=${nodes} sumPruned=${sumPruned} depth=${path.length} x=${x} placed=${placed} rate=${(nodes/(wallTot/1000)).toFixed(0)}/s writes=${ckptWrites} errs=${ckptErrors}`);
        lastCkpt = now;
      }
      nodes++;
      if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    }
    const remCols = a - x, remPts = T - placed;
    if (remPts > remCols * kmax) return;
    if (countFreeSums(used) < minPairs(remPts, remCols)) { sumPruned++; return; }
    const bySize = subs[x];
    if (startChoice) {
      // --- resume: apply recorded choice, no counting ---
      const lstR = bySize[startChoice.s];
      const entR = lstR[startChoice.c];
      let mmR = m.slice(), pushedR = 0;
      for (const p of entR.pts) { const bb = bitOf(p); for (let w = 0; w < W; w++) mmR[w] |= bb[w]; cur.push(p); pushedR++; }
      const usedR = used.slice();
      for (let t = 0; t < SW; t++) usedR[t] |= entR.sm[t];
      path.push({ x, s: startChoice.s, c: startChoice.c });
      dfs(x + 1, placed + entR.pts.length, mmR, usedR, startChoice.next);
      path.pop();
      for (let i = 0; i < pushedR; i++) cur.pop();
      if (witness !== null) return;
    }
    const sTop = startChoice ? startChoice.s : Math.min(kmax, remPts);
    for (let s = sTop; s >= 0; s--) {
      if (remPts - s > (remCols - 1) * kmax) continue;
      const cTop = (startChoice && s === startChoice.s) ? startChoice.c + 1 : 0;
      const lst = bySize[s];
      for (let c = cTop; c < lst.length; c++) {
        const { pts, sm } = lst[c];
        let conflict = false;
        for (let t = 0; t < SW; t++) if (sm[t] & used[t]) { conflict = true; break; }
        if (conflict) { sumPruned++; continue; }
        let ok = true, mm = m.slice(), pushed = 0;
        for (let pi = 0; pi < pts.length; pi++) {
          if (!okPoint(pts[pi], mm)) { ok = false; break; }
          const bb = bitOf(pts[pi]);
          for (let w = 0; w < W; w++) mm[w] |= bb[w];
          cur.push(pts[pi]); pushed++;
        }
        if (ok) {
          const used2 = used.slice();
          for (let t = 0; t < SW; t++) used2[t] |= sm[t];
          path.push({ x, s, c });
          dfs(x + 1, placed + s, mm, used2, null);
          path.pop();
        }
        for (let i = 0; i < pushed; i++) cur.pop();
        if (witness !== null) return;
      }
    }
  }
  // --- resume ---
  let resumed = false;
  let resumeChain = null;
  if (opts.ckptPath && fs.existsSync(opts.ckptPath)) {
    let st = null;
    try { st = JSON.parse(fs.readFileSync(opts.ckptPath, 'utf8')); } catch (e) { st = null; }
    if (st && st.engine === 'colprof6' && st.a === a && st.b === b && st.T === T &&
        Array.isArray(st.path) && st.path.length === st.x &&
        st.path.every((p, i) => p.x === i) &&
        st.placed === st.path.reduce((u, p) => u + p.s, 0)) {
      // build the startChoice chain: level i gets {s, c, next: level i+1 or null}
      let chain = null, chainOk = true;
      for (let i = st.path.length - 1; i >= 0; i--) {
        const p = st.path[i];
        const lst = subs[p.x][p.s];
        if (!lst || p.c < 0 || p.c >= lst.length) { chainOk = false; break; }
        chain = { s: p.s, c: p.c, next: chain };
      }
      if (chainOk) {
        nodes = st.nodes; sumPruned = st.sumPruned; checks = st.checks;
        wallPriorMs = st.wallMs || 0;
        resumed = true;
        resumeChain = chain;
        console.log(`[resume] ckpt nodes=${nodes} depth=${st.path.length} x=${st.x} placed=${st.placed} wallPrior=${(wallPriorMs/1000)|0}s`);
      } else {
        console.log('[resume] ckpt rejected (bad choice indices) — starting fresh');
      }
    } else if (st) {
      console.log('[resume] ckpt rejected (schema/mismatch) — starting fresh');
    }
  }
  let status;
  try {
    dfs(0, 0, new Array(W).fill(0), new Array(SW).fill(0), resumeChain);
    status = witness !== null ? 'SAT' : 'UNSAT';
  } catch (e) {
    if (e.message !== 'TIMEOUT') throw e;
    status = 'TIMEOUT';
  }
  return { a, b, T, status, nodes, sumPruned, checks, ms: (Date.now() - t0) + wallPriorMs,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc, engine: 'colprof6', maskWords: W,
    resumed, ckptWrites, ckptErrors };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
  const maxsec = +(process.argv[5] || 280);
  const out = process.argv[6] || null;
  const ckpt = process.argv[7] || null;
  const ckptMs = +(process.env.CKPT_MS || 30000);
  const res = colProf6(a, b, T, Date.now() + maxsec * 1000, { ckptPath: ckpt, ckptMs });
  console.log(`(${a},${b}) colprof6 T=${T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} checks=${res.checks} ms=${res.ms} verified=${res.witnessVerified} resumed=${res.resumed} ckptWrites=${res.ckptWrites}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colProf6 };
