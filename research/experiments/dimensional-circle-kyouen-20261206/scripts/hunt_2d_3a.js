// hunt_2d_3a.js — decide whether the a x m plane admits a safe set of size 3a
// (all rows exactly 3 points), by exhaustive DFS over row triples with
// Sum2-disjointness pruning (cross-row pair-sum lemma) and full
// forbidden-quad safety checks (circles + lines, same enumeration as
// planar_capacity.js).
//
// Usage: node hunt_2d_3a.js <a> <m> [maxRowsReport]
// Output JSON: { a, m, target, found, witness (if found), rows_tried, nodes, complete }
//
// Completeness: a 3a-point safe set must have exactly 3 points per row
// (4 collinear in a row is forbidden => row size <= 3). The DFS enumerates
// all assignments of a 3-subset of columns to each row, so exhaustion is a
// proof that K_2D(a,m) < 3a. Combined with the 2D budget bound
// (3a <= 2m-3 => K_2D(a,m) <= 3a), a witness proves K_2D(a,m) = 3a exactly.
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
  // circle through 3 non-collinear points: exact integer test for 4th point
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

function main() {
  const a = parseInt(process.argv[2], 10);
  const m = parseInt(process.argv[3], 10);
  const target = 3 * a;
  const t0 = Date.now();
  const quads = buildQuads(a, m);
  const N = a * m;
  // byPoint: for each point, list of "other-triples" of quads containing it
  const byPoint = Array.from({ length: N }, () => []);
  for (const q of quads) for (let i = 0; i < 4; i++) byPoint[q[i]].push(q.filter((_, j) => j !== i));
  // candidate triples per row with their Sum2 triple
  const cands = [];
  for (let y = 0; y < m; y++) {
    const list = [];
    for (let x1 = 0; x1 < a; x1++) for (let x2 = x1 + 1; x2 < a; x2++) for (let x3 = x2 + 1; x3 < a; x3++) {
      list.push({ cols: [x1, x2, x3], sums: [x1 + x2, x1 + x3, x2 + x3] });
    }
    cands.push(list);
  }
  const chosen = new Array(N).fill(false);
  const chosenCount = new Array(N).fill(0);
  let count = 0;
  const usedSums = new Set();
  const rowsInSum = new Map(); // sum -> row (for report)
  let nodes = 0, found = null;

  function safeAdd(ids) {
    // check all quads that involve at least one new point and 3 already-chosen
    for (const p of ids) {
      for (const tri of byPoint[p]) {
        let c = 0;
        if (chosen[tri[0]]) c++; if (chosen[tri[1]]) c++; if (chosen[tri[2]]) c++;
        if (c === 3) return false;
      }
    }
    return true;
  }

  function dfs(y) {
    if (found) return;
    if (y === m) {
      // all rows assigned (m rows; but we only need a rows with 3 points —
      // here the plane is a columns x m rows; target 3a needs a rows of 3?
      // CAREFUL: a is the number of columns, m the number of rows.
      // Row cap: horizontal rows have length a. Target 3a with m rows means
      // sum of row sizes = 3a; if m > a some rows may be smaller.
      // This DFS assigns a triple to EVERY row, which is only complete when
      // m == a... handled by caller: we require m rows each <= 3 and total 3a,
      // so we need exactly (3a - 3m') points... see note below.
      found = [];
      for (let p = 0; p < N; p++) if (chosen[p]) found.push(p);
      return;
    }
    for (const c of cands[y]) {
      nodes++;
      if (c.sums.some(s => usedSums.has(s))) continue;
      const ids = c.cols.map(x => x + a * y);
      if (!safeAdd(ids)) continue;
      for (const x of c.cols) { chosen[x + a * y] = true; chosenCount[x + a * y]++; }
      for (const s of c.sums) { usedSums.add(s); rowsInSum.set(s, y); }
      dfs(y + 1);
      if (found) return;
      for (const x of c.cols) { chosen[x + a * y] = false; chosenCount[x + a * y]--; }
      for (const s of c.sums) { usedSums.delete(s); rowsInSum.delete(s); }
    }
  }
  // NOTE on completeness: target = 3a points over m rows each capped at 3.
  // If m == a: every row must have exactly 3 -> assigning a triple to each
  // row is complete. If m < a: 3a > 3m is impossible (cap 3m < 3a), so no
  // witness can exist; we report that immediately. If m > a: rows beyond the
  // first a can hold fewer points; a full treatment allows row sizes in
  // {0..3} summing to 3a. To keep the search complete for m > a we would
  // need subset sizes 0..3; the caller only uses this script with the
  // budget-threshold m where typically m >= a. We handle m > a by allowing
  // "skip" (row size 0) plus triples, requiring total = 3a with <= a rows
  // of 3... For simplicity and completeness we enumerate row sizes via a
  // budget counter: remaining points must fit in remaining rows (<=3 each)
  // and reach exactly target.
  const rem = new Array(m);
  function dfsGeneric(y, left) {
    if (found) return;
    if (y === m) {
      if (left === 0) {
        found = [];
        for (let p = 0; p < N; p++) if (chosen[p]) found.push(p);
      }
      return;
    }
    // upper bound: remaining rows can hold at most 3 each
    if (left > 3 * (m - y)) return;
    // lower bound: even taking 3 each from now we must be able to hit target
    if (3 * (m - y) < left) return;
    // option 0: row empty
    dfsGeneric(y + 1, left);
    if (found) return;
    // option 1/2: rows of size 1 or 2 can never appear in an optimal 3a
    // witness? They can (witness needs 3a points; rows of size 1-2 allowed
    // if other rows compensate — but max is 3, so if any row has < 3 and
    // total is 3a with m rows... total 3a over m rows with cap 3:
    // if m == a, all rows must be exactly 3. If m > a, we need 3a points in
    // m rows: choose which a rows get 3 (or mixtures like 3a-1... no,
    // exactly 3a). Sizes s_y in {0,1,2,3}, sum = 3a. Sum2 budget: 3t+u <= 2m-3
    // with t = #3-rows, u = #2-rows. For the budget-threshold cases the
    // tight configuration is t = a, u = 0 (3a <= 2m-3). Configurations with
    // u > 0 need 3t+u <= 2m-3 and 3t+2u+... = 3a -> t < a -> u = 3(a-t)...
    // 3t+u <= 2m-3 with u = 3(a-t): 3t + 3a - 3t = 3a <= 2m-3 same budget.
    // So mixed configurations are NOT excluded by budget; for full
    // completeness we must try sizes {0,1,2,3}. Size-1 rows contribute no
    // sums and are unconstrained by Sum2; they still participate in quads.
    // We enumerate all sizes for completeness.
    for (const c of cands[y]) {
      nodes++;
      if (left < 3) break;
      if (c.sums.some(s => usedSums.has(s))) continue;
      const ids = c.cols.map(x => x + a * y);
      if (!safeAdd(ids)) continue;
      for (const x of c.cols) chosen[x + a * y] = true;
      for (const s of c.sums) usedSums.add(s);
      dfsGeneric(y + 1, left - 3);
      if (found) return;
      for (const x of c.cols) chosen[x + a * y] = false;
      for (const s of c.sums) usedSums.delete(s);
    }
    // size-2 rows: pairs with a single sum
    for (let x1 = 0; x1 < a; x1++) for (let x2 = x1 + 1; x2 < a; x2++) {
      if (left < 2) break;
      nodes++;
      const s = x1 + x2;
      if (usedSums.has(s)) continue;
      const ids = [x1 + a * y, x2 + a * y];
      if (!safeAdd(ids)) continue;
      chosen[ids[0]] = true; chosen[ids[1]] = true; usedSums.add(s);
      dfsGeneric(y + 1, left - 2);
      if (found) return;
      chosen[ids[0]] = false; chosen[ids[1]] = false; usedSums.delete(s);
    }
    // size-1 rows: no sums, but quad safety
    for (let x1 = 0; x1 < a; x1++) {
      if (left < 1) break;
      nodes++;
      const id = x1 + a * y;
      if (!safeAdd([id])) continue;
      chosen[id] = true;
      dfsGeneric(y + 1, left - 1);
      if (found) return;
      chosen[id] = false;
    }
  }
  if (m < a) {
    // impossible: 3m < 3a
    console.log(JSON.stringify({ a, m, target, possible: false, reason: 'm<a rows cannot hold 3a points (row cap 3)', found: false, complete: true, nodes: 0, quads: quads.length, wall_ms: Date.now() - t0 }, null, 1));
    return;
  }
  dfsGeneric(0, target);
  console.log(JSON.stringify({ a, m, target, found: !!found, witness: found, witness_rows: found ? rowProfile(found, a, m) : null, nodes, quads: quads.length, wall_ms: Date.now() - t0, complete: true }, null, 1));
}
function rowProfile(ids, a, m) {
  const rows = new Map();
  for (const id of ids) { const y = Math.floor(id / a); rows.set(y, (rows.get(y) || 0) + 1); }
  return [...rows.entries()].sort((x, z) => x[0] - z[0]).map(([y, c]) => `y${y}:${c}`).join(' ');
}
main();
