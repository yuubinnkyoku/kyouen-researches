'use strict';
// pairsum_relax.js — exact-cover enumeration of the PAIR-SUM RELAXATION (R1)
// of the column-full (T=3a) configuration on the a x b 2D grid (q=4 curve game).
//
// RELAXATION R1 (necessary conditions of any valid column-full config):
//  Each column has exactly 3 points at z-values y1<y2<y3 in [0,b-1].
//  Its 3 pair sums are v1=y1+y2 < v2=y1+y3 < v3=y2+y3, all in [1,2b-3].
//  Validity of the game config implies (Lemma S / K2159): all 3a pair sums
//  are pairwise DISTINCT across all columns (equal sums in two columns = a
//  2+2 circle through 4 points; within a column the three sums are distinct
//  automatically by y1<y2<y3).
//  R1 asks ONLY: can 3a distinct values of [1,2b-3] be partitioned into a
//  "geometrically valid" triples {v1<v2<v3}, where valid means there EXIST
//  0 <= y1 < y2 < y3 <= b-1 with v1=y1+y2, v2=y1+y3, v3=y2+y3
//  (equivalently y2=(v1+v3-v2)/2 integer, y1=v1-y2, y3=v3-y2 satisfying the
//  bounds)?  Column identity (which x) is irrelevant to R1.
//  R1-INFEASIBLE  =>  no valid column-full config exists  =>  UNSAT(a,b)@3a
//  (a paper-level implication; the converse does not hold).
//
// R2 adds: no horizontal 4-collinear, i.e. every z in [0,b-1] is used by at
// most 3 points overall (each column uses each z at most once; 4 points at
// the same z lie on one horizontal line).  R2-infeasible is still a paper
// implication of UNSAT.
//
// NOTE: 3+1 circles are IMPOSSIBLE in column-full configs (a circle meets a
// vertical line in <=2 points, so no circle passes through all 3 points of
// a column); vertical 4-collinear is impossible (only 3 points per column).
// So beyond R1/R2 the remaining obstructions are 2+1+1 / 1+1+1+1 circles and
// non-horizontal non-vertical lines, which R1/R2 deliberately ignore.
//
// Usage: node pairsum_relax.js <a> <b> <mode> <cap>
//   mode: r1 | r2
//   cap:  max solutions to enumerate before stopping (0 = stop at first)
// Output: JSON record with feasibility, solution count (capped), first
//   solutions (as triples + per-column z-values), node count, wall ms.
const fs = require('fs');

function validTriple(v1, v2, v3, b) {
  // returns {y1,y2,y3} or null
  if (v1 + v3 - v2 <= 0) return null;
  if ((v1 + v3 - v2) % 2 !== 0) return null;
  const y2 = (v1 + v3 - v2) / 2;
  if (y2 < 1) return null;
  const y1 = v1 - y2;
  if (y1 < 0 || y1 >= y2) return null;
  const y3 = v3 - y2;
  if (y3 <= y2 || y3 > b - 1) return null;
  return { y1, y2, y3 };
}

function solve(a, b, mode, cap) {
  const V = 2 * b - 3;
  const T = 3 * a;              // number of values that must be used
  const slack = V - T;
  if (slack < 0) return { feasible: false, reason: 'negative slack (Lemma S)', solutions: 0, nodes: 0, ms: 0, slack, V, T };
  // K2166 sum-parity precheck (slack 0 only): used sum = V(V+1)/2 must be even
  // (each triple's values sum to 2(y1+y2+y3)). Disable with argv "noprecheck"
  // to force the full DFS (independent machine confirmation of the theorem).
  if (process.argv[6] !== 'noprecheck' && slack === 0 && (V * (V + 1) / 2) % 2 !== 0)
    return { feasible: false, reason: 'sum-parity (K2166): V(V+1)/2 odd with slack 0', solutions: 0, nodes: 0, ms: 0, slack, V, T, parityPrecheck: true };
  const t0 = Date.now();
  // state: assign[v] = 0 unknown, 1 used, 2 unused
  const assign = new Int8Array(V + 1);
  let usedCount = 0, unusedCount = 0, triplesFound = 0;
  let nodes = 0, solutions = 0;
  const sols = [];
  const curTriples = [];
  const zUse = new Int8Array(b);   // for R2: count of points at each z
  const zCap = mode === 'r2' ? 3 : 1e9;

  function recordSolution() {
    solutions++;
    if (sols.length < 20) {
      sols.push({
        triples: curTriples.map(t => [t.v1, t.v2, t.v3]),
        columns: curTriples.map(t => [t.g.y1, t.g.y2, t.g.y3]),
      });
    }
  }

  function dfs() {
    nodes++;
    if (solutions >= cap && cap > 0) return;
    if (usedCount === T) {
      // all triples placed; every remaining unknown value is necessarily
      // unused (usedCount + unusedCount + unknowns = V, so the unused
      // budget slack - unusedCount always exactly covers the unknowns).
      recordSolution();
      return;
    }
    // find smallest unassigned value
    let m = 1;
    while (m <= V && assign[m] !== 0) m++;
    if (m > V) return;
    const remainingValues = V - usedCount - unusedCount;      // unknowns
    const needValues = T - usedCount;
    if (remainingValues < needValues) return;                  // not enough values left
    const remainingTriples = a - triplesFound;
    if (needValues < 3 * remainingTriples) return;
    // parity prune: each triple uses an even number of odd values (0 or 2),
    // unused values arbitrary => used-odd count must have parity == 0 ... only
    // bound by remaining; cheap prune: count odds among unknowns
    // (kept simple: skip)
    // Option 1: m is unused
    if (unusedCount < slack) {
      assign[m] = 2; unusedCount++;
      dfs();
      assign[m] = 0; unusedCount--;
    }
    // Option 2: m is v1 of a new triple
    if (triplesFound < a) {
      for (let v2 = m + 1; v2 <= V - 1; v2++) {
        if (assign[v2] !== 0) continue;
        for (let v3 = v2 + 1; v3 <= V; v3++) {
          if (assign[v3] !== 0) continue;
          const g = validTriple(m, v2, v3, b);
          if (!g) continue;
          if (mode === 'r2') {
            if (zUse[g.y1] + 1 > zCap || zUse[g.y2] + 1 > zCap || zUse[g.y3] + 1 > zCap) continue;
            zUse[g.y1]++; zUse[g.y2]++; zUse[g.y3]++;
            assign[m] = 1; assign[v2] = 1; assign[v3] = 1;
            usedCount += 3; triplesFound++;
            curTriples.push({ v1: m, v2, v3, g });
            dfs();
            curTriples.pop();
            triplesFound--; usedCount -= 3;
            assign[m] = 0; assign[v2] = 0; assign[v3] = 0;
            zUse[g.y1]--; zUse[g.y2]--; zUse[g.y3]--;
          } else {
            assign[m] = 1; assign[v2] = 1; assign[v3] = 1;
            usedCount += 3; triplesFound++;
            curTriples.push({ v1: m, v2, v3, g });
            dfs();
            curTriples.pop();
            triplesFound--; usedCount -= 3;
            assign[m] = 0; assign[v2] = 0; assign[v3] = 0;
          }
          if (solutions >= cap && cap > 0) return;
        }
      }
    }
  }
  dfs();
  return {
    feasible: solutions > 0,
    solutions, nodes, ms: Date.now() - t0,
    slack, V, T, mode,
    capped: solutions >= cap && cap > 0,
    sampleSolutions: sols,
  };
}

const [a, b, mode, capStr] = [ +process.argv[2], +process.argv[3], process.argv[4] || 'r1', process.argv[5] || '1' ];
const cap = +capStr || 1;
const res = solve(a, b, mode, cap);
res.a = a; res.b = b; res.date = new Date().toISOString();
const tag = `${mode}_a${a}_b${b}`;
const fn = `output/relax_${tag}.json`;
fs.writeFileSync(fn, JSON.stringify(res, null, 1));
console.log(`(${a},${b})@${3*a} R1/${mode}: ${res.feasible ? 'FEASIBLE' : 'INFEASIBLE'} solutions=${res.solutions}${res.capped ? '+' : ''} slack=${res.slack} nodes=${res.nodes} ms=${res.ms} -> ${fn}`);
