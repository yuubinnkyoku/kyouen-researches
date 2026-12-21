// extend5.js -- try to extend a safe 12-stone witness of B(4,5,5) (3 stones in each
// x-slice 0..3) by one more full x-slice (3 stones at x=4) inside B(5,5,5).
// If an extension exists, the resulting 15-stone safe witness proves
// K(5,5,5) = 15 = 3*min (with the slice upper bound).
// The check is direct geometry: every triple must be non-collinear and every
// quadruple non-coplanar (scalar triple product, exact integers).
// Usage: node extend5.js   (base witness is the capCubeG (4,5,5) T=12 witness)
'use strict';
const t0 = Date.now();
const B = 5, C = 5; // y,z dims of the slice grid
const base = [[0,0,4],[0,1,0],[0,1,2],[1,1,1],[1,3,0],[1,4,3],[2,0,4],[2,2,1],[2,4,1],[3,0,0],[3,2,3],[3,4,4]];
const X = 4; // new slice
const sub3 = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const gy = p => Math.floor(p / C), gz = p => p % C;

// candidate 3-subsets of the 5x5 grid, no 3 collinear
const subs = [];
for (let p1 = 0; p1 < B*C; p1++) for (let p2 = p1+1; p2 < B*C; p2++) for (let p3 = p2+1; p3 < B*C; p3++) {
  if ((gy(p2)-gy(p1))*(gz(p3)-gz(p1)) === (gz(p2)-gz(p1))*(gy(p3)-gy(p1))) continue;
  subs.push([p1, p2, p3]);
}
console.error(`candidates: ${subs.length}`);

function safe(P) {
  const n = P.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) {
    const u = sub3(P[j], P[i]);
    for (let k = j+1; k < n; k++) {
      const v = sub3(P[k], P[i]);
      const w = cross(u, v);
      if (w[0] === 0 && w[1] === 0 && w[2] === 0) return false;
      for (let l = k+1; l < n; l++) if (dot(w, sub3(P[l], P[i])) === 0) return false;
    }
  }
  return true;
}
let found = null;
let tried = 0;
for (const s of subs) {
  tried++;
  const P = base.concat(s.map(p => [X, gy(p), gz(p)]));
  if (safe(P)) { found = P; break; }
}
const out = { base_size: base.length, tried, found: !!found, wall_ms: Date.now() - t0 };
if (found) { out.witness = found; out.verify = safe(found) ? 'OK' : 'FAIL'; }
console.log(JSON.stringify(out));

