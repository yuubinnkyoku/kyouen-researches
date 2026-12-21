'use strict';
// Independent verification of the two NEW family B pure realizations
// (addendum-7): m = 638084225 (k=1687959, w=189) and m = 753166265
// (k=1911491, w=197). Pure = W = 8k exactly, D = 8k+4 exactly, gap = 4,
// W = 0 mod 4 (out of w2 scope — no refutation, but a case D channel
// realization at the theoretical minimum span).
//
// Three checks, independent of WDfast's sliding-window implementation:
//  (1) case D config exists: rung(c) = H, rung(c-4) = b, and a nested pair
//      rung p with |p-c| + h_p <= H; the 5-point config
//      {(c,±H), (p,±h_p), (c-4, -b)} has span = 8k, span_rot = 8k+4,
//      all 5 points on the circle (direct BigInt check).
//  (2) pruned exhaustive 5-subset enumeration (x-spread pruning, nested
//      loops — different algorithm from WDfast): NO 5-subset with
//      span < 8k, and none with span_rot < 8k+4. Together with (1):
//      W = 8k and D = 8k+4 exactly.
//  (3) WDfast cross-reference (same values expected).
// Deterministic; no randomness, no clock. Node >= 22.
const path = require('path');
const { pointsOf, rungsOf, WDfast } = require(path.join(__dirname, 'core.js'));

const CASES = [
  [638084225, 1687959, 189],
  [753166265, 1911491, 197],
];

function exists5spreadBelow(ptsA, ptsB, T0) {
  const n = ptsA.length;
  const idx = Array.from({ length: n }, (_, i) => i).sort((a, b) => ptsA[a] - ptsA[b]);
  const A = idx.map(i => ptsA[i]), B = idx.map(i => ptsB[i]);
  let count = 0;
  for (let i = 0; i < n - 4; i++) {
    for (let j = i + 1; j < n - 3; j++) {
      if (A[j] - A[i] >= T0) break;
      for (let k = j + 1; k < n - 2; k++) {
        if (A[k] - A[i] >= T0) break;
        for (let l = k + 1; l < n - 1; l++) {
          if (A[l] - A[i] >= T0) break;
          for (let q = l + 1; q < n; q++) {
            if (A[q] - A[i] >= T0) break;
            count++;
            let lo = B[i], hi = B[i];
            if (B[j] < lo) lo = B[j]; if (B[j] > hi) hi = B[j];
            if (B[k] < lo) lo = B[k]; if (B[k] > hi) hi = B[k];
            if (B[l] < lo) lo = B[l]; if (B[l] > hi) hi = B[l];
            if (B[q] < lo) lo = B[q]; if (B[q] > hi) hi = B[q];
            if (hi - lo < T0) return { found: true, count };
          }
        }
      }
    }
  }
  return { found: false, count };
}

const results = [];
for (const [m, k, w] of CASES) {
  const c = 2 * k * w + 2, H = 4 * k - w, b = 4 * k + w, sx = c - 4;
  const rungs = rungsOf(m);
  // (1) config existence + on-circle (BigInt exact)
  const nested = [...rungs.entries()].filter(([x, h]) => x !== c && Math.abs(x - c) + h <= H);
  let cfgOK = false, span = null, srot = null;
  if (rungs.get(c) === H && rungs.get(sx) === b && nested.length > 0) {
    const p = nested[0][0], hp = nested[0][1];
    const cfg = [[c, H], [c, -H], [p, hp], [p, -hp], [sx, -b]];
    const M = BigInt(m), M2 = M * M;
    const onCircle = cfg.every(([x, y]) => BigInt(x) * BigInt(x) + BigInt(y) * BigInt(y) === M2);
    const xs = cfg.map(q => q[0]), ys = cfg.map(q => q[1]);
    span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
    const us = cfg.map(q => q[0] - q[1]), vs = cfg.map(q => q[0] + q[1]);
    srot = Math.max(Math.max(...us) - Math.min(...us), Math.max(...vs) - Math.min(...vs));
    cfgOK = onCircle && span === 8 * k && srot === 8 * k + 4;
  }
  // (2) pruned exhaustive
  const pts = pointsOf(m);
  const xs2 = pts.map(p => p[0]), ys2 = pts.map(p => p[1]);
  const us2 = pts.map(p => p[0] - p[1]), vs2 = pts.map(p => p[0] + p[1]);
  const rW = exists5spreadBelow(xs2, ys2, 8 * k);
  const rD = exists5spreadBelow(us2, vs2, 8 * k + 4);
  // (3) WDfast cross-reference
  const [Wf, Df] = WDfast(pts);
  const rec = {
    m, k, w, n: pts.length,
    configExists: cfgOK, nestedP: nested.length ? nested[0][0] : null,
    configSpan: span, configSpanRot: srot,
    noSpanBelow_8k: !rW.found, subsetsScannedW: rW.count,
    noSrotBelow_8kp4: !rD.found, subsetsScannedD: rD.count,
    WDfast_W: Wf, WDfast_D: Df,
    CONFIRMED_PURE: cfgOK && !rW.found && !rD.found && Wf === 8 * k && Df === 8 * k + 4,
  };
  results.push(rec);
  console.log(JSON.stringify(rec));
}
const fs = require('fs');
fs.writeFileSync(path.join(__dirname, '..', 'outputs', 'pure-verify-famB.json'),
  JSON.stringify(results, null, 1) + '\n');
console.log('saved outputs/pure-verify-famB.json');
