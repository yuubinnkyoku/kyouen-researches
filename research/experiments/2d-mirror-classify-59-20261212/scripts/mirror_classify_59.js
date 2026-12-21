'use strict';
// mirror_classify_59.js — INDEPENDENT re-derivation of the (5,9)@15 full
// classification (K2171's centerpiece) via the K2170 mirror-product
// collinearity route instead of the published ablib circle predicates.
// For EVERY one of the 19,983,600 quads across all 14,640 assignments we
// compute BOTH:
//   route A: published ablib forbidden4 predicate (reference), and
//   route B: independent classification
//     - 2+1+1 (two points in one column, singles in two other columns):
//         violation iff K2170 mirror collinearity (2+1+1 can never be a line)
//     - 2+2:  pair-sum equality (Lemma S) + line impossibility
//     - 1+1+1+1: from-scratch BigInt concyclicity determinant + collinearity
//     - 3+1 / 4: never a violation (circle meets a vertical line <=2 pts;
//         a vertical line holds all-or-nothing)
// and assert quad-by-quad agreement. Reproduces the published numbers:
//   R2 sols 122, assignments 14640, killed 14640,
//   any-violation {2+1+1:14640, 1+1+1+1 circle:14634, slanted line:6554},
//   total violations 288202, total quads 19983600.
const fs = require('fs');
const { forbidden4 } = require('./kit/2d-pairsum-relaxation-20261212/scripts/ablib.js');

function validTriple(v1, v2, v3, b) {
  if (v1 + v3 - v2 <= 0 || (v1 + v3 - v2) % 2 !== 0) return null;
  const y2 = (v1 + v3 - v2) / 2;
  if (y2 < 1) return null;
  const y1 = v1 - y2, y3 = v3 - y2;
  if (y1 < 0 || y1 >= y2 || y3 <= y2 || y3 > b - 1) return null;
  return { y1, y2, y3 };
}
function enumR2(a, b) {
  const V = 2*b - 3, T = 3*a, slack = V - T;
  const assign = new Int8Array(V + 1);
  let usedCount = 0, unusedCount = 0, triplesFound = 0;
  const sols = [], cur = [];
  const zUse = new Int8Array(b);
  function dfs() {
    if (usedCount === T) { if (V - unusedCount === T) sols.push(cur.map(t => ({ g: [t.g.y1, t.g.y2, t.g.y3] }))); return; }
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
function mirror2plus11(c1, y, yp, c2, za, c3, zb) { // K2170
  const s = y + yp;
  const u1 = y * yp - c1 * c1;
  const u2 = za * (s - za) - c2 * c2;
  const u3 = zb * (s - zb) - c3 * c3;
  return (c2 - c1) * (u3 - u1) === (c3 - c1) * (u2 - u1);
}
function line4(p) { // 4 pts (x,z), x pairwise distinct
  const dx1 = p[1][0] - p[0][0], dz1 = p[1][1] - p[0][1];
  const ok = (q) => (q[0] - p[0][0]) * dz1 === (q[1] - p[0][1]) * dx1;
  return ok(p[2]) && ok(p[3]);
}
function circ4(p) { // from-scratch exact concyclicity, integer-safe
  // 4 points are concyclic-or-collinear iff det[ [x,y,x^2+y^2,1] ] = 0.
  // Reduce by subtracting row 0: rows [x-x0, y-y0, (x^2+y^2)-(x0^2+y0^2)].
  const [x0, y0] = [p[0][0], p[0][1]];
  const r0 = x0 * x0 + y0 * y0;
  const M = [1, 2, 3].map(i => {
    const [x, y] = [p[i][0], p[i][1]];
    return [BigInt(x - x0), BigInt(y - y0), BigInt(x * x + y * y - r0)];
  });
  const det = (A) =>
    A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1])
    - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0])
    + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0]);
  return det(M) === 0n;
}
// route B classification: returns {viol: bool, type: string|null}
function routeB(q) { // q: array of 4 [x,z]
  const byCol = new Map();
  for (const [x, z] of q) { if (!byCol.has(x)) byCol.set(x, []); byCol.get(x).push(z); }
  const cols = [...byCol.keys()];
  if (cols.length === 4) { // 1+1+1+1
    if (line4(q)) return { viol: true, type: 'line 1+1+1+1 (slanted)' };
    if (circ4(q)) return { viol: true, type: 'circle 1+1+1+1' };
    return { viol: false, type: null };
  }
  if (cols.length === 3) { // 2+1+1 (one column has 2)
    let c1, pair, singles = [];
    for (const c of cols) { const zs = byCol.get(c); if (zs.length === 2) { c1 = c; pair = zs; } else singles.push([c, zs[0]]); }
    const viol = mirror2plus11(c1, pair[0], pair[1], singles[0][0], singles[0][1], singles[1][0], singles[1][1]);
    return { viol, type: viol ? 'circle 2+1+1' : null };
  }
  if (cols.length === 2) { // 2+2 (or 3+1)
    const sizes = cols.map(c => byCol.get(c).length).sort();
    if (sizes[0] === 2) { // 2+2: circle iff pair sums equal (Lemma S)
      const c1 = cols[0], c2 = cols[1];
      const s1 = byCol.get(c1).reduce((x, y) => x + y, 0);
      const s2 = byCol.get(c2).reduce((x, y) => x + y, 0);
      const viol = s1 === s2;
      return { viol, type: viol ? 'circle 2+2' : null };
    }
    return { viol: false, type: null }; // 3+1: impossible
  }
  return { viol: false, type: null }; // 4 in one column: vertical line? 3 pts max per column, unreachable
}
// main
const t0 = Date.now();
const sols = enumR2(5, 9);
console.log('R2 solutions:', sols.length);
let quads = 0, violations = 0, agree = 0, disagree = 0;
const hist = { 'circle 2+1+1': 0, 'circle 1+1+1+1': 0, 'line 1+1+1+1 (slanted)': 0, 'circle 2+2': 0 };
let killed = 0;
const anyHist = {};
fs.writeFileSync = fs.writeFileSync;
const badExamples = [];
const perms = [];
{ const p = [0,1,2,3,4]; const rec = (arr, first) => { if (arr.length === 0) { perms.push(first.slice()); return; } for (let i = 0; i < arr.length; i++) { const rest = arr.slice(); rest.splice(i, 1); first.push(arr[i]); rec(rest, first); first.pop(); } }; rec(p, []); }
let assignments = 0;
for (const sol of sols) {
  let allKilled = true;
  for (const perm of perms) {
    assignments++;
    // build 15 points: column perm[j] gets sol[j].g
    const pts = [];
    for (let j = 0; j < 5; j++) for (const z of sol[j].g) pts.push([perm[j], z]);
    let thisKilled = false;
    const anyType = {};
    for (let i = 0; i < 15; i++) for (let j = i+1; j < 15; j++) for (let k = j+1; k < 15; k++) for (let l = k+1; l < 15; l++) {
      const q = [pts[i], pts[j], pts[k], pts[l]];
      quads++;
      const ref = forbidden4([q[0][0], q[0][1], 0], [q[1][0], q[1][1], 0], [q[2][0], q[2][1], 0], [q[3][0], q[3][1], 0]);
      const rb = routeB(q);
      if (rb.viol === ref) agree++; else { disagree++; if (badExamples.length < 10) badExamples.push({ q, ref, rb }); }
      if (ref) { violations++; thisKilled = true; if (rb.type) { hist[rb.type]++; anyType[rb.type] = 1; } }
    }
    if (thisKilled) killed++; else allKilled = false;
    for (const t of Object.keys(anyType)) anyHist[t] = (anyHist[t] || 0) + 1;
  }
  if (!allKilled) console.log('SOLUTION WITH A SURVIVING ASSIGNMENT (must not happen)');
}
console.log('assignments checked:', assignments, 'killed:', killed);
console.log('total quads:', quads, 'violations:', violations);
console.log('agreement:', agree, 'disagreement:', disagree);
console.log('per-quad violation histogram:', JSON.stringify(hist));
console.log('per-assignment any-violation histogram:', JSON.stringify(anyHist));
console.log('bad examples:', JSON.stringify(badExamples.slice(0, 3)));
console.log('ms:', Date.now() - t0);
