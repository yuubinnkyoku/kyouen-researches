// box_capacity_bb7.js — exact circle-4 capacity of a 3D box: complete B&B with
//   CHECKPOINT/RESUME (iterative DFS), robust to environment resets.
//   Bounds = bb4 (slice + slab-partition families from k2d/kbox tables) PLUS
//   bb5's budget-theorem prunes from K1755, GENERALIZED TO ALL 3 AXES:
//   (iv) AXIS-ROW PAIR-SUM (Sum2) DISJOINTNESS (universal for safe sets).
//        For each axis o, consider the lines parallel to o ("o-rows").
//        Two pairs lying on two distinct parallel o-rows with equal sums of
//        the coordinate along o are always concyclic (the two lines are
//        coplanar; in that plane the equal midpoints give a common chord
//        bisector and the center is solvable on it), hence forbidden.
//        Therefore, for each axis o, the pair-sum sets Sum2(o-row) are
//        mutually disjoint across ALL o-rows of the box and lie in
//        [1, 2*L_o-3] (L_o = box length along o). For a=2 (x-axis) this
//        reproduces K1755's corollary "at most one fully occupied cell".
//        (iv-a) hard pre-check: skip p if any new pair sum (any axis) is used;
//        (iv-b) SUM-BUDGET bound per axis: future points <= emptyAlive(o-rows)
//               + (2*L_o-3 - used_o); prune when size + that <= best for ANY o.
//   (v)  missing K_2D entries => no cap for that family (sound; bb3's NaN bug fixed).
//   Seed (argv[5]) only raises the pruning threshold (never installed into the
//   search state).
//
// Env: CKPT=<file>  checkpoint path (resume if exists; removed on completion)
//      T=<seconds>  soft time limit (default 260; on expiry writes checkpoint
//                   and prints {complete:false,...} to stdout, exit code 3)
//      CKPT_MS=<ms> checkpoint interval (default 15000)
//
// Usage: node box_capacity_bb6.js <catalog.json> <k2d_table.json> <kbox_table.json> [seed.json]

'use strict';
const fs = require('fs');

function main() {
  const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const k2d = fs.existsSync(process.argv[3]) ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : {};
  const kbox = fs.existsSync(process.argv[4]) ? JSON.parse(fs.readFileSync(process.argv[4], 'utf8')) : {};
  const [a, b, c] = cat.box;
  const N = cat.n_points;
  const quads = cat.quads;
  const byPoint = Array.from({ length: N }, () => []);
  for (const q of quads) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q.filter((_, j) => j !== i));
  const chosen = new Array(N).fill(false);
  let best = 0, bestSet = null, nodes = 0, sumPrunes = 0, wallTotal = 0;
  const t0 = Date.now();

  const CKPT = process.env.CKPT || null;
  const T_LIMIT = parseInt(process.env.T || '260', 10);
  const CKPT_MS = parseInt(process.env.CKPT_MS || '15000', 10);

  // geometry: p = x + a*y + a*b*z
  const coord = Array.from({ length: N }, (_, p) => [p % a, Math.floor(p / a) % b, Math.floor(p / (a * b))]);
  const xOf = new Array(N), yOf = new Array(N), zOf = new Array(N);
  for (let p = 0; p < N; p++) { xOf[p] = coord[p][0]; yOf[p] = coord[p][1]; zOf[p] = coord[p][2]; }
  // per-axis row structures: axis o has rows = lines parallel to o
  // (dims is declared later for the slab families; here we only need lengths)
  const lenAx = [a, b, c];
  const nRowsAx = [b * c, a * c, a * b];
  const rowIdAx = [new Array(N), new Array(N), new Array(N)];
  const coordAx = [xOf, yOf, zOf];
  for (let p = 0; p < N; p++) {
    rowIdAx[0][p] = yOf[p] + b * zOf[p]; // x-rows: fixed (y,z)
    rowIdAx[1][p] = xOf[p] + a * zOf[p]; // y-rows: fixed (x,z)
    rowIdAx[2][p] = xOf[p] + a * yOf[p]; // z-rows: fixed (x,y)
  }
  const rowChosenAx = [0, 1, 2].map(o => Array.from({ length: nRowsAx[o] }, () => []));
  const rowCntAx = [0, 1, 2].map(o => new Array(nRowsAx[o]).fill(0));
  const SUM_MAX = [0, 1, 2].map(o => lenAx[o] >= 2 ? 2 * lenAx[o] - 3 : 0);
  const usedSum = [0, 1, 2].map(o => new Array(2 * lenAx[o]).fill(false));
  const usedCount = [0, 0, 0];

  // optional verified seed (threshold only)
  let seedInfo = null;
  const seedFile = process.argv[5];
  if (seedFile) {
    const seed = JSON.parse(fs.readFileSync(seedFile, 'utf8'));
    const S = new Set(seed.witness);
    if (S.size !== seed.witness.length) throw new Error('seed has duplicates');
    for (const p of seed.witness) if (p < 0 || p >= N) throw new Error('seed point out of range');
    for (const q of quads) {
      let cnt = 0; for (const x of q) if (S.has(x)) cnt++;
      if (cnt >= 4) throw new Error('SEED UNSAFE: quad ' + JSON.stringify(q));
    }
    best = S.size; bestSet = seed.witness.slice();
    seedInfo = { size: S.size, file: seedFile };
  }

  // slab capacity lookup (from bb4)
  const slabK = (d1, d2, d3) => {
    const s = [d1, d2, d3].sort((x, y) => x - y);
    if (s[0] === 0) return 0;
    if (s[0] === 1) {
      const v = k2d[s[1] + 'x' + s[2]];
      return v === undefined ? Infinity : v;
    }
    const v = kbox[s[0] + 'x' + s[1] + 'x' + s[2]];
    return v === undefined ? Infinity : v;
  };
  const families = [];
  const dims = [a, b, c];
  for (let o = 0; o < 3; o++) {
    const L = dims[o];
    {
      const groups = [];
      for (let v = 0; v < L; v++) {
        const dd = dims.slice(); dd[o] = 1;
        groups.push({ vals: [v], K: slabK(dd[0], dd[1], dd[2]) });
      }
      families.push({ axis: o, groups });
    }
    const splits2 = [];
    for (let i = 1; i <= L - 1; i++) splits2.push([[0, i], [i, L]]);
    const splits3 = [];
    for (let i = 1; i <= L - 2; i++) for (let j = i + 1; j <= L - 1; j++) splits3.push([[0, i], [i, j], [j, L]]);
    for (const sp of splits2.concat(splits3)) {
      const groups = sp.map(([lo, hi]) => {
        const dd = dims.slice(); dd[o] = hi - lo;
        const vals = []; for (let v = lo; v < hi; v++) vals.push(v);
        return { vals, K: slabK(dd[0], dd[1], dd[2]) };
      });
      families.push({ axis: o, groups });
    }
  }
  const fams = [];
  for (const f of families) {
    if (f.groups.some(g => !isFinite(g.K))) continue;
    const gOf = new Array(N);
    for (let p = 0; p < N; p++) {
      const av = coord[p][f.axis];
      gOf[p] = f.groups.findIndex(g => g.vals.includes(av));
    }
    fams.push({ gOf, Ks: f.groups.map(g => g.K), label: f.axis + ':' + f.groups.map(g => g.vals.length).join('+') });
  }

  function completes(p) {
    for (const o of byPoint[p]) if (chosen[o[0]] && chosen[o[1]] && chosen[o[2]]) return true;
    return false;
  }

  function bound(idx, size) {
    if (size + (N - idx) <= best) return false;
    const alive = new Array(N);
    for (let p = idx; p < N; p++) alive[p] = !completes(p);
    // (iv-b) per-axis sum-budget bound
    for (let o = 0; o < 3; o++) {
      const rowAlive = new Array(nRowsAx[o]).fill(false);
      for (let p = idx; p < N; p++) if (alive[p]) rowAlive[rowIdAx[o][p]] = true;
      let emptyAlive = 0;
      for (let r = 0; r < nRowsAx[o]; r++) if (rowAlive[r] && rowCntAx[o][r] === 0) emptyAlive++;
      if (size + emptyAlive + (SUM_MAX[o] - usedCount[o]) <= best) { sumPrunes++; return false; }
    }
    let bestB = N - idx;
    for (const f of fams) {
      const cnt = new Array(f.Ks.length).fill(0);
      for (let p = idx; p < N; p++) if (alive[p]) cnt[f.gOf[p]]++;
      let s = 0;
      for (let g = 0; g < f.Ks.length; g++) s += Math.min(cnt[g], f.Ks[g]);
      if (s < bestB) bestB = s;
      if (size + bestB <= best) return false;
    }
    return size + bestB > best;
  }

  function rowSumsFree(p) {
    for (let o = 0; o < 3; o++) {
      const r = rowIdAx[o][p], cp = coordAx[o][p];
      const cs = rowChosenAx[o][r];
      for (let i = 0; i < cs.length; i++) if (usedSum[o][cp + cs[i]]) return false;
    }
    return true;
  }
  function choose(p) {
    chosen[p] = true;
    for (let o = 0; o < 3; o++) {
      const r = rowIdAx[o][p], cp = coordAx[o][p];
      const cs = rowChosenAx[o][r];
      for (let i = 0; i < cs.length; i++) { usedSum[o][cp + cs[i]] = true; usedCount[o]++; }
      cs.push(cp); rowCntAx[o][r]++;
    }
  }
  function unchoose(p) {
    chosen[p] = false;
    for (let o = 0; o < 3; o++) {
      const r = rowIdAx[o][p], cp = coordAx[o][p];
      rowChosenAx[o][r].pop(); rowCntAx[o][r]--;
      const cs = rowChosenAx[o][r];
      for (let i = 0; i < cs.length; i++) { usedSum[o][cp + cs[i]] = false; usedCount[o]--; }
    }
  }

  // ---- checkpoint / resume ----
  // frame states: 0=ENTER, 1=INC_ACTIVE(chosen, child not pushed), 2=INC_DONE(chosen,
  // child pushed), 3=EXCL_TODO(not chosen, exclude child not pushed), 4=DONE
  let stack = [];
  let resumed = false;
  if (CKPT && fs.existsSync(CKPT)) {
    const ck = JSON.parse(fs.readFileSync(CKPT, 'utf8'));
    if (JSON.stringify(ck.box) !== JSON.stringify(cat.box)) throw new Error('checkpoint box mismatch');
    stack = ck.stack.map(f => ({ idx: f[0], size: f[1], state: f[2] }));
    best = ck.best; bestSet = ck.bestSet; nodes = ck.nodes; sumPrunes = ck.sumPrunes;
    wallTotal = ck.wallTotal || 0;
    // replay chosen set (frames with state 1 or 2, bottom -> top)
    for (const f of stack) if (f.state === 1 || f.state === 2) choose(f.idx);
    resumed = true;
    process.stderr.write('resumed from checkpoint: depth=' + stack.length + ' best=' + best + ' nodes=' + nodes + '\n');
  } else {
    stack = [{ idx: 0, size: 0, state: 0 }];
  }

  function writeCkpt(final) {
    if (!CKPT) return;
    const ck = {
      v: 1, box: cat.box, final: !!final,
      stack: stack.map(f => [f.idx, f.size, f.state]),
      best, bestSet, nodes, sumPrunes, wallTotal: wallTotal + (Date.now() - t0),
    };
    const tmp = CKPT + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(ck));
    fs.renameSync(tmp, CKPT);
  }

  let lastCk = Date.now();
  let finished = false;
  while (stack.length > 0) {
    const f = stack[stack.length - 1];
    if (f.state === 0) {
      nodes++;
      if (!bound(f.idx, f.size) || f.idx >= N) { stack.pop(); continue; }
      if (rowSumsFree(f.idx) && !completes(f.idx)) {
        choose(f.idx);
        if (f.size + 1 > best) {
          best = f.size + 1;
          bestSet = chosen.map((v, i) => v ? i : -1).filter(i => i >= 0);
        }
        f.state = 1;
      } else {
        f.state = 3;
      }
    } else if (f.state === 1) {
      stack.push({ idx: f.idx + 1, size: f.size + 1, state: 0 });
      f.state = 2;
    } else if (f.state === 2) {
      unchoose(f.idx);
      f.state = 3;
    } else if (f.state === 3) {
      stack.push({ idx: f.idx + 1, size: f.size, state: 0 });
      f.state = 4;
    } else {
      stack.pop();
    }
    const now = Date.now();
    if (now - lastCk >= CKPT_MS) {
      lastCk = now;
      writeCkpt(false);
      process.stderr.write('progress: depth=' + stack.length + ' best=' + best + ' nodes=' + nodes +
        ' sumPrunes=' + sumPrunes + ' elapsed=' + (wallTotal + now - t0) + 'ms\n');
    }
    if (CKPT && (now - t0) >= T_LIMIT * 1000) {
      writeCkpt(false);
      console.log(JSON.stringify({
        box: cat.box, capacity: best, witness: bestSet, nodes, sumPrunes,
        wall_ms: wallTotal + (now - t0), complete: false, resumed,
        checkpoint: CKPT, depth: stack.length,
      }, null, 1));
      process.exitCode = 3;
      return;
    }
  }
  finished = true;
  if (CKPT && fs.existsSync(CKPT)) fs.unlinkSync(CKPT);
  console.log(JSON.stringify({
    box: cat.box, n_points: N, n_forbidden_quads: quads.length,
    capacity: best, witness: bestSet, nodes, sum_budget_prunes: sumPrunes,
    sum_max_axes: { x: SUM_MAX[0], y: SUM_MAX[1], z: SUM_MAX[2] },
    wall_ms: wallTotal + (Date.now() - t0), complete: true, resumed,
    seed: seedInfo, bound_families: fams.length,
    k2d_used: { 'x-slices': b + 'x' + c + ':' + k2d[b + 'x' + c], 'y-slices': a + 'x' + c + ':' + k2d[a + 'x' + c], 'z-slices': a + 'x' + b + ':' + k2d[a + 'x' + b] },
  }, null, 1));
}
main();
