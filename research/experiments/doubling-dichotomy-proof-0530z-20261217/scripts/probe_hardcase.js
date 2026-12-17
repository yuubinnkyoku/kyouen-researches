#!/usr/bin/env node
// probe_hardcase.js — search for the L4 "critical configuration":
//   |C| = 5, square bbox (span x = span y = n-1), and a diagonal corner pair
//   (SW,NE or NW,SE) in C. Such a class would have ndiagMin = 2n-2 > 2n-4,
//   falsifying L4. Also: how often does the "hard case" (some span-optimal
//   5-subset has square bbox + corner-pair saturation) occur at all?
'use strict';
const V = require('./verify_doubling.js');

function allSubsets(pts) {
  const out = [];
  const n = pts.length;
  function rec(s, ch) {
    if (ch.length === 5) { out.push(ch.slice()); return; }
    if (n - s < 5 - ch.length) return;
    for (let i = s; i < n; i++) { ch.push(pts[i]); rec(i + 1, ch); ch.pop(); }
  }
  rec(0, []);
  return out;
}
function spanWH(Q) {
  let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity;
  for (const p of Q) { if (p[0] < a) a = p[0]; if (p[0] > b) b = p[0]; if (p[1] < c) c = p[1]; if (p[1] > d) d = p[1]; }
  return [b - a, d - c];
}
function diag(Q) {
  let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity;
  for (const p of Q) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < a) a = u; if (u > b) b = u; if (v < c) c = v; if (v > d) d = v; }
  return Math.max(b - a, d - c);
}
function cornersIn(Q, W, H) {
  // needs bbox; recompute
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (const p of Q) { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
  const has = (x, y) => Q.some(p => p[0] === x && p[1] === y);
  return { SW: has(x0, y0), NE: has(x1, y1), NW: has(x0, y1), SE: has(x1, y0) };
}

let critical = [], hardCase = 0, hardExamples = [], classesChecked = 0, squareOpt = 0;
function scan(M, q0, pts) {
  if (pts.length < 5) return;
  classesChecked++;
  const n5 = V.ncut5(pts);
  // all span-optimal subsets
  const subs = allSubsets(pts).filter(Q => Math.max(...spanWH(Q)) === n5 - 1);
  for (const Q of subs) {
    const [W, H] = spanWH(Q);
    if (W === H) {
      squareOpt++;
      const co = cornersIn(Q);
      if ((co.SW && co.NE) || (co.NW && co.SE)) {
        hardCase++;
        if (hardExamples.length < 10) hardExamples.push({ q0, M, size: pts.length, n5, W, co, ndiagQ: diag(Q), ndiagMin: V.ndiagMin(pts) });
      }
    }
  }
  // critical config: |C|=5, square bbox, corner pair in C
  if (pts.length === 5) {
    const [W, H] = spanWH(pts);
    if (W === H) {
      const co = cornersIn(pts);
      if ((co.SW && co.NE) || (co.NW && co.SE)) critical.push({ q0, M, W, n5, ndiag: diag(pts), co });
    }
  }
}

function main() {
  for (let q0 = 3; q0 <= 33; q0 += 2) {
    for (let M = 5; M <= 1000000; M += 2) {
      if (M % 4 === 3) continue;
      for (const c of V.classesOf(M, q0)) scan(M, q0, c.pts);
    }
  }
  console.log('classes checked:', classesChecked);
  console.log('square-bbox span-optimal subsets:', squareOpt);
  console.log('hard cases (square + corner-pair saturation):', hardCase);
  for (const h of hardExamples) console.log('HARD', JSON.stringify(h));
  console.log('CRITICAL configs (|C|=5, square, corner pair):', critical.length);
  for (const c of critical) console.log('CRIT', JSON.stringify(c));
}
main();