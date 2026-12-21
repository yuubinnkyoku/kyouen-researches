// bb_points_ab.js — point-based branch and bound (independent third method),
// generalized from the (3,3)-specific bb_points.js of the 33m kit.
// Question: does B(a,b,m) contain a safe set of size >= N?  (q=4, forbidden =
// 4 distinct points on a common circle or line; BOTH predicates checked.)
// DFS over points in column order; prune when |S| + remaining < N.
// Usage: node bb_points_ab.js <a> <b> <m> <N> [maxsec]
// Output: JSON { found, size, witness(points), nodes, ms, timedOut }
'use strict';
const { forbidden4, forbidden4_rat } = require('./quadgen_ab.js');

function run(a, b, m, N, maxsec) {
  const C = a * b;
  const pts = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) for (let h = 0; h < m; h++)
    pts.push([x, y, h]);
  const n = pts.length;
  const deadline = maxsec > 0 ? Date.now() + maxsec * 1000 : 0;
  let nodes = 0, timedOut = false;
  const S = [];

  function safeWith(p) { // p vs all triples of S (both predicates)
    const s = S.length;
    for (let i = 0; i < s; i++) for (let j = i + 1; j < s; j++) for (let k = j + 1; k < s; k++) {
      if (forbidden4(p, S[i], S[j], S[k])) return false;
      if (forbidden4_rat(p, S[i], S[j], S[k])) return false;
    }
    return true;
  }

  function dfs(idx) {
    if (S.length >= N) return true;
    if (idx === n || S.length + (n - idx) < N) return false;
    if (deadline && ++nodes % 4096 === 0 && Date.now() > deadline) { timedOut = true; return false; }
    nodes++;
    // include
    const p = pts[idx];
    if (safeWith(p)) {
      // column cap 3 (4 vertical collinear): count same-column stones in S
      let cc = 0;
      for (const q of S) if (q[0] === p[0] && q[1] === p[1]) cc++;
      if (cc < 3) {
        S.push(p);
        if (dfs(idx + 1)) return true;
        S.pop();
      }
    }
    if (timedOut) return false;
    // exclude
    return dfs(idx + 1);
  }
  const t0 = Date.now();
  const found = dfs(0);
  return { a, b, m, N, found, size: found ? S.length : 0,
    witness: found ? S.slice() : null, nodes, ms: Date.now() - t0, timedOut };
}

if (require.main === module) {
  const [a, b, m, N, maxsec] = process.argv.slice(2);
  console.log(JSON.stringify(run(+a, +b, +m, +N, +(maxsec || 0))));
}
module.exports = { run };
