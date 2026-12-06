// planar_capacity.js — exact circle-4 maximum safe size K_2D(a,b) of an a x b planar
// integer grid (forbidden: 4 distinct grid points on a common circle or line).
// Used (i) as a calibration against the known K_n values (3,3)->5, (4,4)->7, (5,5)->9
// and (ii) as the per-slice cap in the 3D slice bound.
//
// Catalog: circles through >= 4 grid points + lines with >= 4 points; B&B same as 3D.
// Usage: node planar_capacity.js <a> <b>

'use strict';
const { quadForbidden } = require('./quad_geometry.js');

function main() {
  const a = parseInt(process.argv[2], 10);
  const b = parseInt(process.argv[3], 10);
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
    const g = gcd(dx, dy) || 1;
    dx /= g; dy /= g;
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
  const chosen = new Array(N).fill(false);
  let best = 0, bestSet = null, nodes = 0;
  const t0 = Date.now();
  function completes(p) {
    for (const o of byPoint[p]) if (chosen[o[0]] && chosen[o[1]] && chosen[o[2]]) return true;
    return false;
  }
  function rec(idx, size) {
    nodes++;
    if (size + (N - idx) <= best) return;
    if (idx >= N) return;
    if (!completes(idx)) {
      chosen[idx] = true;
      if (size + 1 > best) { best = size + 1; bestSet = chosen.map((v, i) => v ? i : -1).filter(i => i >= 0); }
      rec(idx + 1, size + 1);
      chosen[idx] = false;
    }
    rec(idx + 1, size);
  }
  rec(0, 0);
  console.log(JSON.stringify({
    box: [a, b], n_points: N, n_forbidden_quads: quadList.length,
    capacity: best, witness: bestSet, nodes, wall_ms: Date.now() - t0, complete: true,
  }, null, 1));
}
main();
