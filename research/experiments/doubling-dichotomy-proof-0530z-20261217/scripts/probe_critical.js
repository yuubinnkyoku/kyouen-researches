#!/usr/bin/env node
// probe_critical.js — two jobs:
// (1) verify L4 (ndiagMin <= 2*ncut5-4) on ALL classes of the wide scan
//     (odd q0 3..33, odd M <= 1e6): expect zero violations.
// (2) brute-force the "critical configuration" directly over circle geometry:
//     circles through SW=(0,0) and NE=(m,m) (center on x+y=m, i.e. the
//     diagonal-corner-pair of a square bbox), any rational center a/q,
//     collecting ALL lattice points and checking whether any such circle
//     yields a class-like point set that violates L4 or realizes the
//     span-optimal square+corner-pair hard case.
'use strict';
const V = require('./verify_doubling.js');

// ---------- job 1: L4 on the wide class scan ----------
function job1() {
  let checked = 0, viol = [];
  for (let q0 = 3; q0 <= 33; q0 += 2) {
    for (let M = 5; M <= 1000000; M += 2) {
      if (M % 4 === 3) continue;
      for (const c of V.classesOf(M, q0)) {
        if (c.pts.length < 5) continue;
        checked++;
        const n5 = V.ncut5(c.pts), nd = V.ndiagMin(c.pts);
        if (nd > 2 * n5 - 4) viol.push({ q0, M, w0: c.w0, n5, nd });
      }
    }
  }
  console.log('job1: L4 checked on', checked, 'classes; violations:', viol.length);
  for (const v of viol.slice(0, 10)) console.log('VIOL', JSON.stringify(v));
  return { checked, viol: viol.length };
}

// ---------- job 2: critical-config brute force over circle geometry ----------
// circle through (0,0),(m,m), center (a/q, m - a/q), gcd(a,q)=1.
// lattice points: (qx)^2 + (qy)^2 = 2a x + 2(mq-a) y  (after scaling by q)
function circlePoints(m, a, q) {
  // solve x^2+y^2 = (2a/q) x + (2(mq-a)/q) y  =>  q(x^2+y^2) = 2a x + 2(mq-a) y
  const pts = [];
  const B = 3 * m + 2; // search window
  for (let x = -B; x <= B; x++) {
    // q y^2 - 2(mq-a) y + (q x^2 - 2a x) = 0
    const A2 = q, B2 = -2 * (m * q - a), C2 = q * x * x - 2 * a * x;
    const disc = B2 * B2 - 4 * A2 * C2;
    if (disc < 0) continue;
    const s = Math.sqrt(disc);
    if (!Number.isInteger(s)) continue;
    for (const y of [(-B2 + s) / (2 * A2), (-B2 - s) / (2 * A2)]) {
      if (Number.isInteger(y)) pts.push([x, y]);
    }
  }
  return [...new Set(pts.map(p => p[0] + ':' + p[1]))].map(k => k.split(':').map(Number)).sort((p, r) => p[0] - r[0] || p[1] - r[1]);
}

function job2() {
  let circles = 0, with5 = 0, hard = 0, l4viol = 0;
  const hardExamples = [];
  for (let m = 4; m <= 40; m += 2) { // m even (forced by parity for lattice SW,NE classes)
    for (let q = 1; q <= 60; q++) {
      for (let a = 0; a < q; a++) {
        if (gcd(a, q) !== 1) continue;
        // skip centers where the "other" diagonal also holds trivially: center=(m/2,m/2) => q<=2 cases
        const pts = circlePoints(m, a, q);
        circles++;
        if (pts.length < 5) continue;
        with5++;
        // does the point set contain (0,0) and (m,m)?
        if (!pts.some(p => p[0] === 0 && p[1] === 0) || !pts.some(p => p[0] === m && p[1] === m)) continue;
        // L4 check on this circle's lattice set (as a point cloud)
        const n5 = V.ncut5(pts), nd = V.ndiagMin(pts);
        if (nd > 2 * n5 - 4) { l4viol++; if (hardExamples.length < 10) hardExamples.push({ m, a, q, n5, nd, size: pts.length, pts }); }
        // hard case: span-optimal subset with square bbox + corner pair (0,0),(m,m)
        // span-optimal value:
        // find all 5-subsets with span n5-1 that contain (0,0),(m,m) and have square bbox
        // (cheap check: bbox of subset must be exactly [0,m]^2 => all points in [0,m]^2, x/y ranges = m)
        const inBox = pts.filter(p => p[0] >= 0 && p[0] <= m && p[1] >= 0 && p[1] <= m);
        if (inBox.length >= 5 && n5 - 1 === m) {
          // any 5 points of inBox containing (0,0),(m,m) have bbox [0,m]^2 automatically
          // (corners present). span = m = n5-1 => span-optimal => HARD CASE REALIZED
          hard++;
          if (hardExamples.length < 10) hardExamples.push({ HARD: true, m, a, q, n5, inBoxSize: inBox.length });
        }
      }
    }
  }
  console.log('job2: circles scanned:', circles, 'with>=5 pts:', with5, 'through (0,0)&(m,m): hard-case realizations:', hard, 'L4 violations:', l4viol);
  for (const h of hardExamples) console.log(h.HARD ? 'HARD ' + JSON.stringify(h) : 'L4VIOL ' + JSON.stringify({ m: h.m, a: h.a, q: h.q, n5: h.n5, nd: h.nd, size: h.size }));
}
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

job1();
job2();