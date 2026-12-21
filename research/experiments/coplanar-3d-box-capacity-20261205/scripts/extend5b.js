// extend5b.js -- try extending the (4,5,5) 12-witness by a full x-slice at x=4,
// over all 16 symmetry variants of the base that preserve the sub-box position
// (x-reflection x->3-x, and the D4 group on (y,z): flips and swap).
// Each variant is a genuinely different 12-stone base; success of any gives a
// 15-stone safe witness of B(5,5,5). Failure of all is only a heuristic negative.
'use strict';
const t0 = Date.now();
const B = 5, C = 5;
const base0 = [[0,0,4],[0,1,0],[0,1,2],[1,1,1],[1,3,0],[1,4,3],[2,0,4],[2,2,1],[2,4,1],[3,0,0],[3,2,3],[3,4,4]];
const sub3 = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const gy = p => Math.floor(p / C), gz = p => p % C;
const subs = [];
for (let p1 = 0; p1 < B*C; p1++) for (let p2 = p1+1; p2 < B*C; p2++) for (let p3 = p2+1; p3 < B*C; p3++) {
  if ((gy(p2)-gy(p1))*(gz(p3)-gz(p1)) === (gz(p2)-gz(p1))*(gy(p3)-gy(p1))) continue;
  subs.push([p1, p2, p3]);
}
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
// variants: x-reflection {id, rx} x D4 on (y,z) {id, fy, fz, fyz, swap, swap.fy, swap.fz, swap.fyz}
const variants = [];
const xr = [(x, y, z) => [x, y, z], (x, y, z) => [3 - x, y, z]];
const d4 = [
  (y, z) => [y, z], (y, z) => [4 - y, z], (y, z) => [y, 4 - z], (y, z) => [4 - y, 4 - z],
  (y, z) => [z, y], (y, z) => [z, 4 - y], (y, z) => [4 - z, y], (y, z) => [4 - z, 4 - y],
];
for (const fx of xr) for (const g of d4) {
  variants.push(base0.map(([x, y, z]) => { const [yy, zz] = g(y, z); return fx(x, yy, zz); }));
}
let found = null, triedTotal = 0;
const fails = [];
for (let vi = 0; vi < variants.length; vi++) {
  let tried = 0;
  for (const s of subs) {
    tried++; triedTotal++;
    const P = variants[vi].concat(s.map(p => [4, gy(p), gz(p)]));
    if (safe(P)) { found = { variant: vi, witness: P }; break; }
  }
  fails.push(tried);
  if (found) break;
}
const out = { variants: variants.length, triedTotal, found: !!found, per_variant_tried: fails, wall_ms: Date.now() - t0 };
if (found) { out.witness = found.witness; out.variant = found.variant; out.verify = safe(found.witness) ? 'OK' : 'FAIL'; }
console.log(JSON.stringify(out));

