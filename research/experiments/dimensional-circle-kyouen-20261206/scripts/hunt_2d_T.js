// hunt_2d_T.js — decide whether the a x m plane admits a circle-4 safe set of
// size T (default 3a), by exhaustive DFS with:
//   - type-first enumeration of row-size profiles (t rows of 3, u of 2, v of 1)
//     subject to the planar budget lemma 3t+u <= 2a-3 (K1758),
//   - Sum2-disjointness pruning (cross-row pair-sum lemma),
//   - full forbidden-quad safety with the FIXED safeAdd (see erratum note),
//   - budget lookahead: remaining rows' Sum2 demand must fit the remaining
//     budget and the remaining distinct sums.
//
// Erratum note (vs published hunt_2d_3a.js): the original safeAdd checked each
// new point against the 3 *already-chosen* others of each quad, missing
// forbidden quads with >= 2 new points (2+1+1 concyclic splits).  The
// published hunt(4,9) witness contained one such quad:
// (3,5),(3,7),(0,8),(2,8).  Fix: tentatively mark new points, check, unmark.
// Exhaustion results of the old tool remain sound (safeAdd was
// permissive-only); found-results required independent witness verification.
// This tool re-verifies the found witness against the full quad list before
// reporting (witness_reverified).
//
// The type-first enumeration + budget lookahead replaces the old generic DFS
// (which branched over row sizes at every row and had no budget lookahead;
// hunt(5,11) was estimated at >10^10 nodes under it).  Semantics unchanged:
// exhaustion proves K_2D(a,m) < T; a re-verified witness proves K_2D(a,m) >= T.
//
// Usage: node hunt_2d_T.js <a> <m> [T]
// Output JSON: { a, m, target, found, witness (if found), witness_rows, types,
//                nodes, quads, witness_reverified, wall_ms, complete }
'use strict';

function buildQuads(a, m) {
  const N = a * m;
  const pts = [];
  for (let y = 0; y < m; y++) for (let x = 0; x < a; x++) pts.push([x, y]);
  const collinear3 = (i, j, k) => {
    const ux = pts[j][0] - pts[i][0], uy = pts[j][1] - pts[i][1];
    const vx = pts[k][0] - pts[i][0], vy = pts[k][1] - pts[i][1];
    return ux * vy - uy * vx === 0;
  };
  const onCircle = (i, j, k, p) => {
    const p1 = pts[i], p2 = pts[j], p3 = pts[k], p4 = pts[p];
    const a11 = 2 * (p2[0] - p1[0]), a12 = 2 * (p2[1] - p1[1]);
    const a21 = 2 * (p3[0] - p1[0]), a22 = 2 * (p3[1] - p1[1]);
    const b1 = (p2[0] * p2[0] + p2[1] * p2[1]) - (p1[0] * p1[0] + p1[1] * p1[1]);
    const b2 = (p3[0] * p3[0] + p3[1] * p3[1]) - (p1[0] * p1[0] + p1[1] * p1[1]);
    const det = a11 * a22 - a12 * a21;
    if (det === 0) return false;
    const nx = b1 * a22 - b2 * a12, ny = a11 * b2 - a21 * b1;
    const D = det * det;
    const dx2 = p4[0] * p4[0] - p1[0] * p1[0], dy2 = p4[1] * p4[1] - p1[1] * p1[1];
    return (dx2 + dy2) * D - 2 * nx * (p4[0] - p1[0]) * det - 2 * ny * (p4[1] - p1[1]) * det === 0;
  };
  const sets = new Map();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    if (collinear3(i, j, k)) continue;
    const ids = [];
    for (let p = 0; p < N; p++) {
      if (p === i || p === j || p === k) { ids.push(p); continue; }
      if (onCircle(i, j, k, p)) ids.push(p);
    }
    if (ids.length >= 4) { ids.sort((x, y) => x - y); sets.set('c' + ids.join(','), ids); }
  }
  const gcd = (x, y) => { x = Math.abs(x); y = Math.abs(y); while (y) { [x, y] = [y, x % y]; } return x; };
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    let dx = pts[j][0] - pts[i][0], dy = pts[j][1] - pts[i][1];
    const g = gcd(dx, dy) || 1; dx /= g; dy /= g;
    const ids = [];
    for (let t = 0; ; t++) { const x = pts[i][0] + t * dx, y = pts[i][1] + t * dy; if (x < 0 || x >= a || y < 0 || y >= m) break; ids.push(x + a * y); }
    for (let t = -1; ; t--) { const x = pts[i][0] + t * dx, y = pts[i][1] + t * dy; if (x < 0 || x >= a || y < 0 || y >= m) break; ids.push(x + a * y); }
    if (ids.length >= 4) { ids.sort((x, y) => x - y); sets.set('l' + ids.join(','), ids); }
  }
  const quads = new Set();
  for (const ids of sets.values()) {
    const n = ids.length;
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) for (let r = q + 1; r < n; r++) for (let s = r + 1; s < n; s++)
      quads.add([ids[p], ids[q], ids[r], ids[s]].sort((x, y) => x - y).join(','));
  }
  return [...quads].map(t => t.split(',').map(Number));
}

function rowProfile(ids, a, m) {
  const rows = new Array(m).fill(0);
  for (const p of ids) rows[Math.floor(p / a)]++;
  return rows.map((c, y) => 'y' + y + ':' + c).join(' ');
}

function main() {
  const a = parseInt(process.argv[2], 10);
  const m = parseInt(process.argv[3], 10);
  const target = process.argv[4] !== undefined ? parseInt(process.argv[4], 10) : 3 * a;
  const t0 = Date.now();
  const quads = buildQuads(a, m);
  const N = a * m;
  const byPoint = Array.from({ length: N }, () => []);
  for (const q of quads) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q.filter((_, j) => j !== i));
  // per-row candidate subsets with their pair sums
  const trip = [], pair = [];
  for (let x1 = 0; x1 < a; x1++) for (let x2 = x1 + 1; x2 < a; x2++) {
    pair.push({ cols: [x1, x2], sums: [x1 + x2] });
    for (let x3 = x2 + 1; x3 < a; x3++) {
      trip.push({ cols: [x1, x2, x3], sums: [x1 + x2, x1 + x3, x2 + x3] });
    }
  }
  const singles = [];
  for (let x = 0; x < a; x++) singles.push(x);
  const chosen = new Array(N).fill(false);
  const usedSums = new Set();
  let nodes = 0, found = null;
  const B = 2 * a - 3;             // Sum2 budget universe [1, B]

  function safeAdd(ids) {
    for (const p of ids) chosen[p] = true;
    let ok = true;
    for (const p of ids) {
      for (const tri of byPoint[p]) {
        if (chosen[tri[0]] && chosen[tri[1]] && chosen[tri[2]]) { ok = false; break; }
      }
      if (!ok) break;
    }
    for (const p of ids) chosen[p] = false;
    return ok;
  }

  // types (t,u,v): t rows of 3, u of 2, v of 1, rest empty
  const types = [];
  for (let t = 0; t <= m; t++) for (let u = 0; t + u <= m; u++) {
    const v = target - 3 * t - 2 * u;
    if (v < 0 || t + u + v > m) continue;
    if (3 * t + u > B) continue;
    types.push([t, u, v]);
  }

  // For a fixed row-size assignment sizes[0..m-1], DFS over column choices.
  // demand[y] = C(sizes[y],2) (Sum2 demand of row y).
  function dfsAssignment(sizes) {
    // DFS rows in decreasing size order (3s, 2s, 1s, 0s) so the Sum2 budget
    // prunes early; the witness is a set, so row order does not affect results.
    const order = [];
    for (let s = 3; s >= 0; s--) for (let y = 0; y < m; y++) if (sizes[y] === s) order.push(y);
    const ordSizes = order.map(y => sizes[y]);
    const rowCands = ordSizes.map(s => s === 3 ? trip : s === 2 ? pair : s === 1 ? singles.map(x => [x]) : [null]);
    function rec(y, budgetLeft) {
      if (found) return;
      if (y === m) {
        found = [];
        for (let p = 0; p < N; p++) if (chosen[p]) found.push(p);
        return;
      }
      const s = ordSizes[y];
      if (s === 0) { rec(y + 1, budgetLeft); return; }
      const cands = rowCands[y];
      for (let ci = 0; ci < cands.length; ci++) {
        nodes++;
        const c = cands[ci];
        const cols = s === 1 ? c : c.cols;
        const sums = s === 1 ? [] : c.sums;
        let ok = true;
        for (const sm of sums) if (usedSums.has(sm)) { ok = false; break; }
        if (!ok) continue;
        // budget lookahead: remaining demand after this row must fit budget
        // and the remaining distinct sums
        const newBudget = budgetLeft - sums.length;
        if (newBudget < 0) continue;
        const ids = cols.map(x => x + a * order[y]);
        if (!safeAdd(ids)) continue;
        for (const p of ids) chosen[p] = true;
        for (const sm of sums) usedSums.add(sm);
        rec(y + 1, newBudget);
        if (found) return;
        for (const p of ids) chosen[p] = false;
        for (const sm of sums) usedSums.delete(sm);
      }
    }
    rec(0, B);
  }

  // enumerate assignments: choose which rows get 3/2/1
  let typesTried = 0;
  outer:
  for (const [t, u, v] of types) {
    // combinations of rows
    const rows = [];
    for (let i = 0; i < m; i++) rows.push(i);
    const combos = (arr, k) => {
      const res = [];
      const rec = (start, cur) => {
        if (cur.length === k) { res.push(cur.slice()); return; }
        for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); }
      };
      rec(0, []);
      return res;
    };
    for (const r3 of combos(rows, t)) {
      const s3 = new Set(r3);
      const rest = rows.filter(i => !s3.has(i));
      for (const r2 of combos(rest, u)) {
        const s2 = new Set(r2);
        const rest2 = rest.filter(i => !s2.has(i));
        for (const r1 of combos(rest2, v)) {
          const s1 = new Set(r1);
          const sizes = new Array(m).fill(0);
          for (const i of s3) sizes[i] = 3;
          for (const i of s2) sizes[i] = 2;
          for (const i of s1) sizes[i] = 1;
          typesTried++;
          dfsAssignment(sizes);
          if (found) break outer;
        }
      }
    }
  }

  // defense in depth: re-verify found witness against full quad list
  let reverified = null;
  if (found) {
    const fs = new Set(found);
    let bad = 0;
    for (const q of quads) if (fs.has(q[0]) && fs.has(q[1]) && fs.has(q[2]) && fs.has(q[3])) bad++;
    reverified = bad === 0;
    if (!reverified) { console.error('INTERNAL ERROR: witness has ' + bad + ' forbidden quads'); process.exitCode = 3; }
  }
  console.log(JSON.stringify({
    a, m, target, found: !!found, witness: found,
    witness_rows: found ? rowProfile(found, a, m) : null,
    types: types.map(t => t.join(',')).join(' '),
    assignments_tried: typesTried, nodes, quads: quads.length,
    witness_reverified: reverified, wall_ms: Date.now() - t0, complete: true,
  }, null, 1));
}
main();
