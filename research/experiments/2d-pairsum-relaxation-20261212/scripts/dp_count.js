'use strict';
// dp_count.js — INDEPENDENT recount of R1 (pair-sum relaxation) solution
// counts via subset DP (memoized push-style over value-consumption masks),
// structurally different from pairsum_relax.js's DFS-with-slack-budget.
// State: (mask of consumed values, skipsLeft). The smallest unconsumed value
// m is canonical: either it is skipped (m unused, skipsLeft>0) or it is the
// v1 of the next triple. Same triple-validity predicate as the game needs
// (independent reimplementation here).
// Usage: node dp_count.js <a> <b>
const V2 = (a, b) => 2 * b - 3;

function validTriple2(v1, v2, v3, b) {
  const d = v1 + v3 - v2;
  if (d <= 0 || d % 2 !== 0) return false;
  const y2 = d / 2;
  if (y2 < 1) return false;
  const y1 = v1 - y2, y3 = v3 - y2;
  return y1 >= 0 && y1 < y2 && y3 > y2 && y3 <= b - 1;
}

function dpCount(a, b) {
  const V = V2(a, b), T = 3 * a, slack = V - T;
  if (slack < 0) return { count: -1, note: 'negative slack' };
  // memo[(mask, skips)] — use Int32Array of size (1<<V) * (slack+1)
  const W = slack + 1;
  const memo = new Int32Array((1 << V) * W).fill(-1);
  // precompute valid triples starting at each m
  const trips = [];
  for (let m = 1; m <= V; m++) {
    const tm = [];
    for (let v2 = m + 1; v2 <= V; v2++) for (let v3 = v2 + 1; v3 <= V; v3++)
      if (validTriple2(m, v2, v3, b)) tm.push([v2, v3]);
    trips[m] = tm;
  }
  let steps = 0;
  function rec(mask, s) {
    const idx = mask * W + s;
    if (memo[idx] !== -1) return memo[idx];
    steps++;
    const used = popcount(mask);
    if (used === V) { memo[idx] = (s === 0) ? 1 : 0; return memo[idx]; }
    if (V - used < 3 * ((T - (used - (slack - s))) / 3)) { /* fallthrough generic */ }
    const needTriples = Math.round((T - (used - (slack - s))) / 3);
    if (needTriples < 0 || V - used < needTriples * 3 + (s)) { memo[idx] = 0; return 0; }
    // smallest unconsumed value
    let m = 1;
    while (m <= V && (mask >> (m - 1)) & 1) m++;
    let total = 0;
    if (m <= V) {
      if (s > 0) total += rec(mask | (1 << (m - 1)), s - 1);
      for (const [v2, v3] of trips[m]) {
        if ((mask >> (v2 - 1)) & 1) continue;
        if ((mask >> (v3 - 1)) & 1) continue;
        total += rec(mask | (1 << (m - 1)) | (1 << (v2 - 1)) | (1 << (v3 - 1)), s);
      }
    }
    memo[idx] = total;
    return total;
  }
  function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
  const t0 = Date.now();
  const count = rec(0, slack);
  return { count, steps, ms: Date.now() - t0, V, T, slack };
}

const [a, b] = [+process.argv[2], +process.argv[3]];
const r = dpCount(a, b);
console.log(`(${a},${b})@${3 * a} R1-dp: count=${r.count} V=${r.V} T=${r.T} slack=${r.slack} steps=${r.steps} ms=${r.ms}`);
