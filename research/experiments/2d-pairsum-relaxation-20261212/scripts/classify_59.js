'use strict';
// classify_59.js — for the machine-UNSAT column-full board (5,9)@15:
// enumerate ALL R2 relaxation solutions (pair sums all distinct + no
// horizontal 4-line), try ALL assignments of the 5 column-triples to x
// positions 0..4, and verify with BOTH ablib predicates that every
// assignment contains a forbidden quad. Classify the obstruction types.
// Rationale: R1/R2 are assignment-free necessary conditions; this shows
// concretely WHICH geometric obstruction (beyond pair sums) kills the
// smallest odd-b boundary case (the "deeper structure" behind
// position(5)=12 > (3*5+3)/2).
const fs = require('fs');
function collinear4(p1, p2, p3, p4) {
  const sub = (x, y) => [x[0] - y[0], x[1] - y[1], x[2] - y[2]];
  const cross = (x, y) => [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0]];
  const u = sub(p2, p1), v = sub(p3, p1), w = sub(p4, p1);
  const a = cross(u, v), b = cross(u, w);
  return a[0] === 0 && a[1] === 0 && a[2] === 0 && b[0] === 0 && b[1] === 0 && b[2] === 0;
}
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function validTriple(v1, v2, v3, b) {
  if (v1 + v3 - v2 <= 0 || (v1 + v3 - v2) % 2 !== 0) return null;
  const y2 = (v1 + v3 - v2) / 2;
  if (y2 < 1) return null;
  const y1 = v1 - y2, y3 = v3 - y2;
  if (y1 < 0 || y1 >= y2 || y3 <= y2 || y3 > b - 1) return null;
  return { y1, y2, y3 };
}

function enumR2(a, b) {
  const V = 2 * b - 3, T = 3 * a, slack = V - T;
  const assign = new Int8Array(V + 1);
  let usedCount = 0, unusedCount = 0, triplesFound = 0;
  const sols = [], cur = [];
  const zUse = new Int8Array(b);
  function dfs() {
    if (usedCount === T) { if (V - unusedCount === T) sols.push(cur.map(t => ({ v: [t.v1, t.v2, t.v3], g: [t.g.y1, t.g.y2, t.g.y3] }))); return; }
    let m = 1; while (m <= V && assign[m] !== 0) m++;
    if (m > V) return;
    const rem = V - usedCount - unusedCount, need = T - usedCount;
    if (rem < need || need < 3 * (a - triplesFound)) return;
    if (unusedCount < slack) { assign[m] = 2; unusedCount++; dfs(); assign[m] = 0; unusedCount--; }
    if (triplesFound < a) {
      for (let v2 = m + 1; v2 <= V - 1; v2++) {
        if (assign[v2] !== 0) continue;
        for (let v3 = v2 + 1; v3 <= V; v3++) {
          if (assign[v3] !== 0) continue;
          const g = validTriple(m, v2, v3, b);
          if (!g) continue;
          if (zUse[g.y1] + 1 > 3 || zUse[g.y2] + 1 > 3 || zUse[g.y3] + 1 > 3) continue;
          zUse[g.y1]++; zUse[g.y2]++; zUse[g.y3]++;
          assign[m] = 1; assign[v2] = 1; assign[v3] = 1;
          usedCount += 3; triplesFound++; cur.push({ v1: m, v2, v3, g });
          dfs();
          cur.pop(); triplesFound--; usedCount -= 3;
          assign[m] = 0; assign[v2] = 0; assign[v3] = 0;
          zUse[g.y1]--; zUse[g.y2]--; zUse[g.y3]--;
        }
      }
    }
  }
  dfs();
  return sols;
}

function classifyQuad(pts, quad) {
  // pts: array of [x,y,0]; quad: 4 indices
  const xs = quad.map(i => pts[i][0]);
  const colCount = {};
  for (const x of xs) colCount[x] = (colCount[x] || 0) + 1;
  const counts = Object.values(colCount).sort((p, q) => q - p);
  const split = counts.join('+');
  const ys = quad.map(i => pts[i][1]);
  const allSameY = ys.every(y => y === ys[0]);
  const forbidden = quad.some((_, idx) => false) || true; // caller checks predicate
  return { split, allSameY };
}

function perms(arr) {
  if (arr.length <= 1) return [arr];
  const out = [];
  for (let i = 0; i < arr.length; i++) {
    const rest = arr.slice(0, i).concat(arr.slice(i + 1));
    for (const p of perms(rest)) out.push([arr[i]].concat(p));
  }
  return out;
}

const a = 5, b = 9;
const sols = enumR2(a, b);
console.log(`R2 solutions: ${sols.length}`);

// dedupe solutions by canonical triple-multiset key (the enumeration may
// produce each set-partition once already since values are consumed in
// increasing order; verify)
const seen = new Set();
const uniq = [];
for (const s of sols) {
  const key = s.map(t => t.v.join(',')).sort().join('|');
  if (!seen.has(key)) { seen.add(key); uniq.push(s); }
}
console.log(`unique set-partitions: ${uniq.length}`);

let assignmentsChecked = 0, assignmentsKilled = 0;
const hist = {};   // obstruction type -> count of assignments whose FIRST found violation is of this type
const histAny = {}; // obstruction type -> count of assignments containing at least one
const perSolutionMinViol = [];
let totalQuads = 0, totalViol = 0;

for (const sol of uniq) {
  const P = perms([0, 1, 2, 3, 4]);
  let minViolForSol = null;
  let killedCount = 0;
  for (const perm of P) {
    // place triple sol[perm[x]]... wait: perm assigns which triple goes to column x? perms of triple indices
    // perm[x] = triple index placed at column x
    const pts = [];
    for (let x = 0; x < 5; x++) {
      const g = sol[perm[x]].g;
      for (const z of g) pts.push([x, z, 0]);
    }
    // check all C(15,4)
    assignmentsChecked++;
    const N = pts.length;
    const types = [];
    for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) for (let l = k + 1; l < N; l++) {
      totalQuads++;
      const quad = [i, j, k, l];
      const bad = forbidden4(pts[i], pts[j], pts[k], pts[l]) || forbidden4_rat(pts[i], pts[j], pts[k], pts[l]);
      if (bad) {
        totalViol++;
        const c = classifyQuad(pts, quad);
        let type;
        const isLine = collinear4(pts[i], pts[j], pts[k], pts[l]);
        if (c.split === '2+1+1') type = 'circle 2+1+1';   // cannot be a line (2 pts share a column => line is vertical, no other column on it)
        else if (c.split === '1+1+1+1') type = isLine ? 'line 1+1+1+1 (slanted)' : 'circle 1+1+1+1';
        else type = 'split ' + c.split + (isLine ? ' line' : ' circle');
        types.push(type);
      }
    }
    if (types.length > 0) {
      assignmentsKilled++; killedCount++;
      for (const t of new Set(types)) histAny[t] = (histAny[t] || 0) + 1;
      const first = types[0];
      hist[first] = (hist[first] || 0) + 1;
    }
  }
  perSolutionMinViol.push({ sol: sol.map(t => t.v), killedCount, totalAssignments: P.length });
}

console.log(`assignments checked: ${assignmentsChecked}, killed (>=1 violation): ${assignmentsKilled}`);
console.log(`total quads checked: ${totalQuads}, violations: ${totalViol}`);
console.log('first-violation histogram:', JSON.stringify(hist, null, 1));
console.log('any-violation histogram:', JSON.stringify(histAny, null, 1));
const fullKill = perSolutionMinViol.filter(s => s.killedCount === s.totalAssignments).length;
console.log(`solutions where ALL assignments are killed: ${fullKill}/${uniq.length}`);
// distinguish 1+1+1+1 line vs circle more carefully on samples
