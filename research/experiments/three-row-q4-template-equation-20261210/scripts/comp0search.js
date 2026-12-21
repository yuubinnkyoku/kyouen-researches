// comp0search.js: Diophantine search for comp0 configurations of the (1,2,3)
// family (three 211 atoms covering a {3,2,1} union, no 220).
//
// Normalization (WLOG by horizontal translation, checked covariant): the
// single r1 point is c = (0,0); rows are y=0 (r1), y=1 (r2), y=2 (r3).
// Every 211 atom inside U contains c. Type-X atoms have an r3 pair {u,v} and
// one r2 point b: proper circle iff (TX)  (u-2b)(v-2b) = 2(b^2+1).
// Type-Y atoms have the r2 pair {b1,b2} and one r3 point a: circle G through
// c,(b1,1),(b2,1) has row-2 roots {a, a'} with sum b1+b2, product 2b1b2+2,
// so a is a root of  x^2 - (b1+b2)x + (2b1b2+2) = 0   (disc b1^2-6b1b2+b2^2-8).
//
// Case analysis on x = #type-X among the 3 atoms (proved in the session):
//   x=0: all three on G -> G meets row 2 in >= 3 points: impossible.
//   x=3: r2 coverage (2,1) forces two circles through the same b; they share
//        c, b, and one a-point -> same circle -> 3 points of row 2 on it:
//        impossible.
//   x=1: the two type-Y are on G with roots {a_i,a_j}; the type-X pair must
//        contain the third point a_k and one root a_r; but the (TX) partner
//        of a_r at either b_w is unique and (a_r, other root) satisfies (TX)
//        at BOTH b1 and b2 (all on G), so the partner is the other root:
//        a_k is never covered: impossible.
//   x=2 (the only open case): atoms D1={c,(a_s,2),(a_j,2),(b1,1)},
//        D2={c,(a_s,2),(a_k,2),(b2,1)} (pairs share a_s; w1=w2 would force
//        D1=D2), G-atom={c,(b1,1),(b2,1),(a_i,2)} with a_i in {a_s,a_j,a_k}:
//        (i)  (a_s-2b1)(a_j-2b1) = 2(b1^2+1)
//        (ii) (a_s-2b2)(a_k-2b2) = 2(b2^2+1)
//        (iii) a_i is a root of the G-quadratic.
// This script searches integer solutions of the x=2 system (and re-checks
// x=1 empirically) over |b| <= BMAX.
'use strict';
const BMAX = parseInt(process.env.BMAX || '3000', 10);

function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
// unique (TX) partner of u at row-1 point b, or null
function partner(u, b) {
  const d = u - 2 * b;
  if (d === 0) return null;
  const num = 2 * (b * b + 1);
  if (num % d !== 0) return null;
  return 2 * b + num / d;
}
// roots of the G-quadratic for (b1,b2): [r1,r2] or null
function groots(b1, b2) {
  const D = b1 * b1 - 6 * b1 * b2 + b2 * b2 - 8;
  const t = isqrt(D);
  if (t < 0 || t * t !== D) return null;
  if ((b1 + b2 + t) % 2 !== 0) return null;
  return [(b1 + b2 - t) / 2, (b1 + b2 + t) / 2];
}

// sanity: (TX) <=> det4zero on a sample
function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}
{
  let checked = 0, bad = 0;
  for (let b = -20; b <= 20; b++) for (let u = -20; u <= 20; u++) {
    const v = partner(u, b);
    if (v === null) continue;
    const tx = ((u - 2 * b) * (v - 2 * b) === 2 * (b * b + 1));
    const dz = det4zero([[0, 0], [u, 2], [v, 2], [b, 1]]);
    checked++;
    if (tx !== dz || !dz) bad++;
  }
  console.log('# (TX)<->det4zero sample check: ' + checked + ' cases, mismatches/degenerates: ' + bad);
}

let nx1 = 0, nx2 = 0, sols = [];
for (let b1 = -BMAX; b1 <= BMAX; b1++) for (let b2 = -BMAX; b2 <= BMAX; b2++) {
  if (b1 === b2) continue;
  const rs = groots(b1, b2);
  if (rs === null) continue;
  const [ri, rj] = rs;
  // x=1 empirical re-check: partner of each root at each b must be the other root
  for (const [ar, b] of [[ri, b1], [ri, b2], [rj, b1], [rj, b2]]) {
    const v = partner(ar, b);
    if (v !== null && v !== ri && v !== rj) { nx1++; console.log('X1 COUNTEREXAMPLE b1=' + b1 + ' b2=' + b2 + ' ar=' + ar + ' b=' + b + ' v=' + v); }
  }
  // x=2: a_i in {a_s, a_j, a_k}
  for (const ai of rs) {
    // case a_i = a_s
    {
      const aj = partner(ai, b1), ak = partner(ai, b2);
      if (aj !== null && ak !== null && aj !== ai && ak !== ai && aj !== ak) {
        nx2++; sols.push({ case: 's', b1, b2, a_s: ai, a_j: aj, a_k: ak, a_i: ai });
      }
    }
    // case a_i = a_j: solve (i) for a_s
    {
      const as = partner(ai, b1);
      if (as !== null) {
        const ak = partner(as, b2);
        if (ak !== null && as !== ai && ak !== as && ak !== ai) {
          nx2++; sols.push({ case: 'j', b1, b2, a_s: as, a_j: ai, a_k: ak, a_i: ai });
        }
      }
    }
    // case a_i = a_k: solve (ii) for a_s
    {
      const as = partner(ai, b2);
      if (as !== null) {
        const aj = partner(as, b1);
        if (aj !== null && as !== ai && aj !== as && aj !== ai) {
          nx2++; sols.push({ case: 'k', b1, b2, a_s: as, a_j: aj, a_k: ai, a_i: ai });
        }
      }
    }
  }
}
console.log('# BMAX=' + BMAX + ': x=1 counterexamples=' + nx1 + ', x=2 solutions=' + nx2);
for (const s of sols.slice(0, 40)) console.log('SOL ' + JSON.stringify(s));
if (sols.length > 40) console.log('... ' + (sols.length - 40) + ' more');
// verify each x=2 solution with det4zero and print grid extent
for (const s of sols.slice(0, 40)) {
  const { b1, b2, a_s, a_j, a_k, a_i } = s;
  const ok1 = det4zero([[0, 0], [a_s, 2], [a_j, 2], [b1, 1]]);
  const ok2 = det4zero([[0, 0], [a_s, 2], [a_k, 2], [b2, 1]]);
  const ok3 = det4zero([[0, 0], [b1, 1], [b2, 1], [a_i, 2]]);
  const cols = [0, b1, b2, a_s, a_j, a_k];
  const mn = Math.min(...cols), mx = Math.max(...cols);
  console.log('VERIFY ' + s.case + ' d1=' + ok1 + ' d2=' + ok2 + ' d3=' + ok3 + ' span=' + (mx - mn) + ' needs m>=' + (mx - mn + 1));
}
