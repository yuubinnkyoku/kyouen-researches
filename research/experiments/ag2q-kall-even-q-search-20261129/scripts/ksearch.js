'use strict';
// k_all search: small complete caps covering all q+1 directions in AG(2,2^e).
// Field moduli and point labeling identical to published K1418 dircover/verify_independent:
//   POLYS = {2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89}; q=256 uses 0x11d (new, disclosed).
//   point id = y*q + x ; direction d = 0 if dx==0 else 1 + dy/dx (d in 0..q)
// Deterministic given --seed.
// Pipeline: direction-aware greedy terminals -> shrink descent -> drop-2 regrow ->
//           fixed-k swap SA (energy = N*(q+1-coveredDirs) + unattacked, temps scaled by N,
//           targeted moves toward uncovered directions).
// Every accepted terminal and every final witness is re-verified from scratch
// by verifyFull() (independent recomputation of secant incidences).

function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;  // uniform in [0,1)
  };
}

class GF {
  constructor(e, poly) {
    this.e = e; this.q = 1 << e; this.poly = poly;
    const q = this.q;
    const clmul = (a, b) => {
      let r = 0;
      while (b) {
        if (b & 1) r ^= a;
        b >>= 1;
        if (a & (q >> 1)) a = ((((a ^ (q >> 1)) << 1) ^ poly) & (q - 1));
        else a = ((a << 1) & (q - 1));
      }
      return r;
    };
    outer: for (let g = 2; g < q; g++) {
      const log = new Int32Array(q); const exp = new Int32Array(2 * q);
      let x = 1, n = 0;
      const seen = new Uint8Array(q);
      while (true) {
        if (seen[x]) break;
        seen[x] = 1;
        log[x] = n; exp[n] = x;
        n++; x = clmul(x, g);
        if (n > q) break;
      }
      if (n === q - 1) {
        log[0] = 0; exp[0] = 1;
        for (let i = q - 1; i < 2 * q; i++) exp[i] = exp[i - (q - 1)];
        this.log = log; this.exp = exp; this.g = g; break outer;
      }
    }
    if (!this.exp) throw new Error('no generator');
    const mul = new Int32Array(q * q);
    for (let a = 1; a < q; a++) {
      const la = this.log[a];
      for (let b = 1; b < q; b++) mul[a * q + b] = this.exp[la + this.log[b]];
    }
    this.mul = mul;
    const inv = new Int32Array(q);
    for (let a = 1; a < q; a++) inv[a] = this.exp[(q - 1 - this.log[a]) % (q - 1)];
    this.inv = inv;
  }
  m(a, b) { if (a === 0 || b === 0) return 0; return this.mul[a * this.q + b]; }
}

class Engine {
  constructor(gf) {
    this.gf = gf; this.q = gf.q; this.N = this.q * this.q;
    this.cnt = new Int32Array(this.N);   // secant count through point (endpoints excluded)
    this.inS = new Uint8Array(this.N);
    this.cover = new Int32Array(this.q + 1);
    this.S = [];
    this.U = 0;             // #{v not in S : cnt[v]==0} (unattacked == addable)
    this.covered = 0;        // #{d : cover[d]>0}
    this.pool = []; this.poolPos = new Int32Array(this.N).fill(-1);
  }
  reset() {
    this.cnt.fill(0); this.inS.fill(0); this.cover.fill(0);
    this.S.length = 0; this.U = 0; this.covered = 0;
    this.pool.length = 0; this.poolPos.fill(-1);
    for (let v = 0; v < this.N; v++) this.poolPush(v);
    this.U = this.N;
  }
  poolPush(v) { if (this.poolPos[v] === -1) { this.poolPos[v] = this.pool.length; this.pool.push(v); } }
  poolDel(v) {
    const p = this.poolPos[v];
    if (p !== -1) {
      const last = this.pool.pop(); this.poolPos[v] = -1;
      if (p < this.pool.length) { this.pool[p] = last; this.poolPos[last] = p; }
    }
  }
  sweepLine(x1, y1, x2, y2, delta) {
    const gf = this.gf, q = this.q;
    const dx = x1 ^ x2, dy = y1 ^ y2;
    const cnt = this.cnt, inS = this.inS;
    if (dx === 0) {
      for (let y = 0; y < q; y++) {
        if (y === y1 || y === y2) continue;
        const v = y * q + x1;
        const c = (cnt[v] += delta);
        if (!inS[v]) {
          if (delta > 0 && c === 1) { this.U--; this.poolDel(v); }
          else if (delta < 0 && c === 0) { this.U++; this.poolPush(v); }
        }
      }
      const c0 = (this.cover[0] += delta);
      if (delta > 0 && c0 === 1) this.covered++;
      else if (delta < 0 && c0 === 0) this.covered--;
      return;
    }
    const d = 1 + gf.m(dy, gf.inv[dx]);
    const mul = gf.mul;
    for (let t = 2; t < q; t++) {
      const x = x1 ^ mul[t * q + dx];
      const y = y1 ^ mul[t * q + dy];
      const v = y * q + x;
      const c = (cnt[v] += delta);
      if (!inS[v]) {
        if (delta > 0 && c === 1) { this.U--; this.poolDel(v); }
        else if (delta < 0 && c === 0) { this.U++; this.poolPush(v); }
      }
    }
    const cd = (this.cover[d] += delta);
    if (delta > 0 && cd === 1) this.covered++;
    else if (delta < 0 && cd === 0) this.covered--;
  }
  add(p) {
    const q = this.q, x1 = p % q, y1 = (p / q) | 0;
    if (this.cnt[p] !== 0) throw new Error('add attacked point');
    for (const s of this.S) {
      this.sweepLine(x1, y1, s % q, (s / q) | 0, +1);
    }
    this.S.push(p); this.inS[p] = 1;
    if (this.poolPos[p] !== -1) { this.poolDel(p); if (this.cnt[p] === 0) this.U--; }
  }
  remove(p) {
    const q = this.q, x1 = p % q, y1 = (p / q) | 0;
    const idx = this.S.indexOf(p);
    if (idx < 0) throw new Error('remove absent');
    this.S.splice(idx, 1);
    this.inS[p] = 0;
    for (const s of this.S) {
      this.sweepLine(x1, y1, s % q, (s / q) | 0, -1);
    }
    if (this.cnt[p] === 0) { this.U++; this.poolPush(p); }
  }
  // scratch full verification, independent of the incremental bookkeeping
  verifyFull(pts) {
    const gf = this.gf, q = this.q;
    const inSet = new Uint8Array(this.N);
    for (const p of pts) inSet[p] = 1;
    const cnt = new Int32Array(this.N);
    const cover = new Int32Array(q + 1);
    const n = pts.length;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      const p = pts[i], s = pts[j];
      const x1 = p % q, y1 = (p / q) | 0, x2 = s % q, y2 = (s / q) | 0;
      const dx = x1 ^ x2, dy = y1 ^ y2;
      let d;
      if (dx === 0) {
        d = 0;
        for (let y = 0; y < q; y++) { const v = y * q + x1; if (v !== p && v !== s) cnt[v]++; }
      } else {
        d = 1 + gf.m(dy, gf.inv[dx]);
        const mul = gf.mul;
        for (let t = 0; t < q; t++) {
          const x = x1 ^ mul[t * q + dx], y = y1 ^ mul[t * q + dy];
          const v = y * q + x; if (v !== p && v !== s) cnt[v]++;
        }
      }
      cover[d]++;
    }
    let complete = true, D = 0;
    for (let d2 = 0; d2 <= q; d2++) if (cover[d2] > 0) D++;
    for (let v = 0; v < this.N; v++) if (!inSet[v] && cnt[v] === 0) { complete = false; break; }
    return { complete, D };
  }
}

function grow(eng, rng, mode) {
  while (eng.pool.length > 0) {
    let pick;
    if (mode === 1 && eng.covered < eng.q + 1) {
      const SAMPLE = 24;
      let bestGain = -1; const bestList = [];
      for (let a = 0; a < SAMPLE; a++) {
        const r = eng.pool[(rng() * eng.pool.length) | 0];
        const x1 = r % eng.q, y1 = (r / eng.q) | 0;
        const seenDirs = new Set();
        for (const s of eng.S) {
          const dx = x1 ^ (s % eng.q), dy = y1 ^ ((s / eng.q) | 0);
          const d = dx === 0 ? 0 : 1 + eng.gf.m(dy, eng.gf.inv[dx]);
          seenDirs.add(d);
        }
        let gain = 0;
        seenDirs.forEach(d => { if (eng.cover[d] === 0) gain++; });
        if (gain > bestGain) { bestGain = gain; bestList.length = 0; bestList.push(r); }
        else if (gain === bestGain) bestList.push(r);
      }
      pick = bestList[(rng() * bestList.length) | 0];
      if (bestGain === 0 && rng() < 0.5) pick = eng.pool[(rng() * eng.pool.length) | 0];
    } else {
      pick = eng.pool[(rng() * eng.pool.length) | 0];
    }
    if (pick === undefined) throw new Error('undefined pick');
    eng.add(pick);
  }
}

function greedyTerminal(eng, rng, mode) {
  eng.reset();
  grow(eng, rng, mode);
  return eng.S.slice();
}

function tryShrink(eng, rng) {
  let improved = true;
  while (improved) {
    improved = false;
    const order = eng.S.slice();
    for (let i = order.length - 1; i > 0; i--) { const j = (rng() * (i + 1)) | 0; [order[i], order[j]] = [order[j], order[i]]; }
    for (const p of order) {
      eng.remove(p);
      if (eng.U === 0 && eng.covered === eng.q + 1) { improved = true; break; }
      eng.add(p);
    }
  }
  return eng.S.slice();
}

function saFixedK(eng, initPts, k, iters, tScale, rng) {
  eng.reset();
  for (const p of initPts) eng.add(p);
  while (eng.S.length > k) {
    eng.remove(eng.S[(rng() * eng.S.length) | 0]);
  }
  const N = eng.N, q = eng.q;
  const E = () => N * (q + 1 - eng.covered) + eng.U;
  let best = null, bestE = Infinity;
  let T = tScale * N;
  const tEnd = Math.max(1.0, 0.01 * N);
  const alpha = Math.pow(tEnd / (tScale * N), 1 / iters);
  const SAMPLE_R = 8;
  for (let it = 0; it < iters; it++) {
    T *= alpha;
    const e0 = E();
    if (e0 < bestE) { bestE = e0; best = eng.S.slice(); }
    if (e0 === 0) return { found: true, pts: eng.S.slice() };
    if (eng.pool.length === 0) continue;
    let r = -1;
    if (eng.covered < q + 1 && rng() < 0.6) {
      let bestGain = -1;
      for (let a = 0; a < SAMPLE_R; a++) {
        const cand = eng.pool[(rng() * eng.pool.length) | 0];
        const x1 = cand % q, y1 = (cand / q) | 0;
        let gain = 0;
        for (const s of eng.S) {
          const dx = x1 ^ (s % q), dy = y1 ^ ((s / q) | 0);
          const d = dx === 0 ? 0 : 1 + eng.gf.m(dy, eng.gf.inv[dx]);
          if (eng.cover[d] === 0) { gain++; if (gain > bestGain) break; }
        }
        if (gain > bestGain) { bestGain = gain; r = cand; }
      }
      if (r === -1) r = eng.pool[(rng() * eng.pool.length) | 0];
    } else {
      r = eng.pool[(rng() * eng.pool.length) | 0];
    }
    const p = eng.S[(rng() * eng.S.length) | 0];
    eng.remove(p);
    if (eng.cnt[r] !== 0) { eng.add(p); continue; }
    eng.add(r);
    const e1 = E();
    if (e1 <= e0 || rng() < Math.exp((e0 - e1) / T)) {
      // keep
    } else {
      eng.remove(r); eng.add(p);
    }
  }
  return { found: false, best, bestE };
}

function main() {
  const args = process.argv.slice(2);
  const opt = {};
  for (let i = 0; i < args.length; i += 2) opt[args[i]] = args[i + 1];
  const e = parseInt(opt['--e']), poly = parseInt(opt['--poly']);
  const q = 1 << e;
  const seed = parseInt(opt['--seed'] || '1');
  const greedyRestarts = parseInt(opt['--greedy'] || '200');
  const saIters = parseInt(opt['--saiters'] || '100000');
  const saRuns = parseInt(opt['--saruns'] || '8');
  const regrowTries = parseInt(opt['--regrow'] || '40');
  const timeBudgetMs = parseInt(opt['--time'] || '240000');
  const tag = opt['--tag'] || ('q' + q + '_s' + seed);
  const rng = mulberry32(seed);
  const gf = new GF(e, poly);
  const eng = new Engine(gf);
  const tStart = Date.now();

  let best = null, bestK = Infinity;
  const termHist = {};
  for (let r = 0; r < greedyRestarts; r++) {
    if (Date.now() - tStart > timeBudgetMs * 0.6) break;
    const mode = (r % 2 === 0) ? 1 : 2;
    let pts = greedyTerminal(eng, rng, mode);
    pts = tryShrink(eng, rng);
    const vf = eng.verifyFull(pts);
    if (!vf.complete) throw new Error('greedy terminal not complete k=' + pts.length);
    const key = String(pts.length) + (vf.D === q + 1 ? '' : 'x');
    termHist[key] = (termHist[key] || 0) + 1;
    if (vf.D === q + 1 && pts.length < bestK) { bestK = pts.length; best = pts.slice(); }
  }
  const greedyPhase = { restarts_done: Object.values(termHist).reduce((a, b) => a + b, 0), hist: termHist, bestK: best === null ? null : bestK };

  const saLog = [];
  const saDiag = [];
  const regrowCounts = {};
  let noProgress = 0;
  while (Date.now() - tStart < timeBudgetMs && noProgress < 2 && best !== null) {
    let improved = false;
    for (let t = 0; t < regrowTries && !improved; t++) {
      if (Date.now() - tStart > timeBudgetMs) break;
      eng.reset();
      const init = best.slice();
      for (let dd = 0; dd < 2; dd++) init.splice((rng() * init.length) | 0, 1);
      for (const p of init) eng.add(p);
      grow(eng, rng, (t % 2 === 0) ? 1 : 2);
      const pts = tryShrink(eng, rng);
      const vf = eng.verifyFull(pts);
      if (!vf.complete) throw new Error('regrow terminal not complete');
      const key = String(pts.length) + (vf.D === q + 1 ? '' : 'x');
      regrowCounts[key] = (regrowCounts[key] || 0) + 1;
      if (vf.D === q + 1 && pts.length < bestK) {
        bestK = pts.length; best = pts; improved = true;
        saLog.push({ via: 'regrow', k: bestK });
      }
    }
    if (improved) { noProgress = 0; continue; }
    const kTarget = bestK - 1;
    let found = null;
    for (let run = 0; run < saRuns && !found; run++) {
      if (Date.now() - tStart > timeBudgetMs) break;
      let init;
      if (run % 2 === 0 && best) {
        init = best.slice();
        while (init.length > kTarget) init.splice((rng() * init.length) | 0, 1);
      } else {
        eng.reset();
        init = [];
        while (init.length < kTarget && eng.pool.length > 0) {
          const p = eng.pool[(rng() * eng.pool.length) | 0];
          eng.add(p); init.push(p);
        }
      }
      const tScale = (run % 3 === 0 ? 2.0 : run % 3 === 1 ? 0.6 : 0.15);
      const res = saFixedK(eng, init, kTarget, saIters, tScale, rng);
      if (!res.found && res.bestE !== undefined) {
        saDiag.push({ k: kTarget, run, tScale, bestE: res.bestE });
      }
      if (res.found) {
        const vf = eng.verifyFull(res.pts);
        if (!vf.complete || vf.D !== q + 1 || res.pts.length !== kTarget) throw new Error('SA verify failed');
        found = res.pts;
      }
    }
    if (found) {
      bestK = kTarget; best = found;
      saLog.push({ via: 'sa', k: kTarget });
      noProgress = 0;
    } else {
      saLog.push({ via: 'sa', k: kTarget, found: false });
      noProgress++;
    }
  }
  const vf = eng.verifyFull(best);
  const out = {
    tag,
    mode: 'diraware-greedy+shrink + drop2-regrow + fixed-k targeted swap-SA',
    q, e, field_poly: '0x' + poly.toString(16),
    seed, params: { greedy_restarts_requested: greedyRestarts, sa_iters: saIters, sa_runs_per_k: saRuns, regrow_tries: regrowTries, time_budget_ms: timeBudgetMs },
    greedy: greedyPhase,
    regrow_hist: regrowCounts,
    sa_ladder: saLog,
    sa_diag: saDiag.slice(0, 80),
    best_k: best === null ? null : bestK,
    witness: best === null ? null : { k: bestK, points_xy: best.map(p => [p % q, (p / q) | 0]) },
    final_verify: vf,
    wall_ms: Date.now() - tStart,
  };
  require('fs').writeFileSync('out/run_' + tag + '.json', JSON.stringify(out));
  console.log(JSON.stringify({ tag, best_k: out.best_k, verify: vf, wall_ms: out.wall_ms, greedy_best: greedyPhase.bestK }));
}
main();
