// For a given root pair (r1,r2), find all integer fibers (u,v):
//   conic: 2u^2 - v^2 + s*v - 2s*u - 2 = 0        (s = r1+r2)
//   cubic: 3(v-u)(uv+2) = P*(v-2u)               (P = r1*r2)
// A fiber (u,v) yields off-line points (u,v,r1),(u,v,r2) on D=0.
// Method: iterate u in [-2s, 2s], solve conic as quadratic in v (disc must be
// perfect square), then check cubic exactly with BigInt.
// Usage: node e2_fiber_solve.js r1 r2
const r1 = parseInt(process.argv[2]), r2 = parseInt(process.argv[3]);
const s = r1 + r2, P = r1 * r2;
console.log(`# root pair (${r1},${r2}): s=${s} P=${P}`);
const found = [];
const UMAX = Math.abs(2 * s) + 10;
for (let u = -UMAX; u <= UMAX; u++) {
  // conic: v^2 - s*v + (2s*u + 2 - 2u^2) = 0
  const cB = -s, cC = 2 * s * u + 2 - 2 * u * u;
  const disc = cB * cB - 4 * cC;
  if (disc < 0) continue;
  const sq = Math.sqrt(disc), k = Math.round(sq);
  if (k * k !== disc) continue;
  for (const num of [-cB + k, -cB - k]) {
    if (num % 2 !== 0) continue;
    const v = num / 2;
    // exact cubic check
    const lhs = 3n * BigInt(v - u) * BigInt(u * v + 2);
    const rhs = BigInt(P) * BigInt(v - 2 * u);
    if (lhs === rhs) found.push([u, v]);
  }
}
console.log(`# fibers: ${found.length}`);
for (const [u, v] of found) {
  const span1 = Math.max(0, u, v, r1) - Math.min(0, u, v, r1);
  const span2 = Math.max(0, u, v, r2) - Math.min(0, u, v, r2);
  console.log(`  fiber (${u},${v}): points (${u},${v},${r1}) span ${span1}, (${u},${v},${r2}) span ${span2}`);
}
