// planar_capacity_ckpt.js — exact circle-4 maximum safe size K_2D(a,b) of an a x b planar
// integer grid (forbidden: 4 distinct grid points on a common circle or line).
// Same search semantics as research/experiments/dimensional-circle-kyouen-20261206/scripts/planar_capacity.js
// (pinned sha256 c9f98b44e64913b13a2247fd01c8087e2b5a9f4f50970248f6eb79c5e218e8f9), but with
// an explicit-stack DFS and periodic checkpoint/resume so long runs survive environment resets.
// New code (not a modification of the pinned script); cross-validated against it on small boxes.
//
// Usage: node planar_capacity_ckpt.js <a> <b> <ckptFile> [ckptIntervalMs]
// Output: single JSON on stdout (same fields as planar_capacity.js plus ckpt info).

'use strict';
const { quadForbidden } = require('./quad_geometry.js');

function buildCatalog(a, b) {
  const N = a * b;
  const pts = [];
  for (let y = 0; y < b; y++) for (let x = 0; x < a; x++) pts.push([x, y]);
  const collinear3 = (i, j, k) => {
    const ux = pts[j][0] - pts[i][0], uy = pts[j][1] - pts[i][1];
    const vx = pts[k][0] - pts[i][0], vy = pts[k][1] - pts[i][1];
    return ux * vy - uy * vx === 0;
  };
  const sets = new Map();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    if (collinear3(i, j, k)) continue;
    const ids = [];
    for (let p = 0; p < N; p++) {
      if (p === i || p === j || p === k) { ids.push(p); continue; }
      if (quadForbidden(pts[i], pts[j], pts[k], pts[p])) ids.push(p);
    }
    if (ids.length >= 4) { ids.sort((x, y) => x - y); sets.set('c' + ids.join(','), ids); }
  }
  const gcd = (x, y) => { x = Math.abs(x); y = Math.abs(y); while (y) { [x, y] = [y, x % y]; } return x; };
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    let dx = pts[j][0] - pts[i][0], dy = pts[j][1] - pts[i][1];
    const g = gcd(dx, dy) || 1; dx /= g; dy /= g;
    const ids = [];
    for (let t = 0; ; t++) {
      const x = pts[i][0] + t * dx, y = pts[i][1] + t * dy;
      if (x < 0 || x >= a || y < 0 || y >= b) break;
      ids.push(x + a * y);
    }
    for (let t = -1; ; t--) {
      const x = pts[i][0] + t * dx, y = pts[i][1] + t * dy;
      if (x < 0 || x >= a || y < 0 || y >= b) break;
      ids.push(x + a * y);
    }
    if (ids.length >= 4) { ids.sort((x, y) => x - y); sets.set('l' + ids.join(','), ids); }
  }
  const quads = new Set();
  for (const ids of sets.values()) {
    const n = ids.length;
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) for (let r = q + 1; r < n; r++) for (let s = r + 1; s < n; s++)
      quads.add([ids[p], ids[q], ids[r], ids[s]].sort((x, y) => x - y).join(','));
  }
  const quadList = [...quads].map(t => t.split(',').map(Number));
  const byPoint = Array.from({ length: N }, () => []);
  for (const q of quadList) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q.filter((_, j) => j !== i));
  return { N, quadList, byPoint };
}

function main() {
  const a = parseInt(process.argv[2], 10);
  const b = parseInt(process.argv[3], 10);
  const ckptFile = process.argv[4];
  const ckptMs = parseInt(process.argv[5] || '60000', 10);
  const { N, quadList, byPoint } = buildCatalog(a, b);
  const chosen = new Array(N).fill(false);
  let best = 0, bestSet = null, nodes = 0;
  // stack frames: {idx, size, st: 0=fresh,1=include-branch-active,2=exclude-branch-active, inc}
  let stack = [{ idx: 0, size: 0, st: 0, inc: false }];
  let resumed = false, ckptWrites = 0;
  const t0 = Date.now();
  let lastCkpt = t0;

  function completes(p) {
    for (const o of byPoint[p]) if (chosen[o[0]] && chosen[o[1]] && chosen[o[2]]) return true;
    return false;
  }
  function saveCkpt() {
    const fs = require('fs');
    const state = {
      a, b, N, n_forbidden_quads: quadList.length,
      best, bestSet, nodes,
      stack: stack.map(f => [f.idx, f.size, f.st, f.inc ? 1 : 0]),
      chosen: chosen.map(v => v ? 1 : 0),
      wall: Date.now() - t0, ckptWrites: ckptWrites + 1
    };
    const tmp = ckptFile + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify(state));
    fs.renameSync(tmp, ckptFile);
    ckptWrites++;
    lastCkpt = Date.now();
  }
  function tryLoadCkpt() {
    try {
      const fs = require('fs');
      const st = JSON.parse(fs.readFileSync(ckptFile, 'utf8'));
      if (st.a !== a || st.b !== b || st.N !== N || st.n_forbidden_quads !== quadList.length) return false;
      best = st.best; bestSet = st.bestSet; nodes = st.nodes;
      stack = st.stack.map((f) => ({ idx: f[0], size: f[1], st: f[2], inc: f[3] === 1 }));
      for (let i = 0; i < N; i++) chosen[i] = st.chosen[i] === 1;
      resumed = true;
      return true;
    } catch (e) { return false; }
  }
  tryLoadCkpt();

  while (stack.length > 0) {
    if (Date.now() - lastCkpt >= ckptMs) saveCkpt();
    const f = stack[stack.length - 1];
    if (f.st === 0) {
      nodes++;
      f.st = 1;
      if (f.size + (N - f.idx) <= best) { /* prune: fall through to pop via st=2 with no branches */ f.st = 3; continue; }
      if (!completes(f.idx)) {
        f.inc = true;
        chosen[f.idx] = true;
        if (f.size + 1 > best) { best = f.size + 1; bestSet = chosen.map((v, i) => v ? i : -1).filter(i => i >= 0); }
        stack.push({ idx: f.idx + 1, size: f.size + 1, st: 0, inc: false });
      } else {
        // cannot include; go to exclude branch directly
        f.st = 2;
        stack.push({ idx: f.idx + 1, size: f.size, st: 0, inc: false });
      }
    } else if (f.st === 1) {
      // include branch returned; undo and launch exclude branch
      if (f.inc) { chosen[f.idx] = false; f.inc = false; }
      f.st = 2;
      if (f.size + (N - f.idx) > best) stack.push({ idx: f.idx + 1, size: f.size, st: 0, inc: false });
      else f.st = 3;
    } else {
      // st 2 or 3: done
      stack.pop();
    }
  }
  saveCkpt();
  console.log(JSON.stringify({
    box: [a, b], n_points: N, n_forbidden_quads: quadList.length,
    capacity: best, witness: bestSet, nodes,
    wall_ms: Date.now() - t0, complete: true, resumed, ckpt_writes: ckptWrites
  }, null, 1));
}
main();
