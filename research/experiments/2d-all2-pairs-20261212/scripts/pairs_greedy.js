'use strict';
// pairs_greedy.js — all-2-points-per-column constructive search on the a x b
// 2D grid (q=4 curve game). Motivation: the Lemma S pair-sum budget
// Sum C(k_x,2) <= 2b-3 is spent most efficiently by 2-point columns (0.5 sums
// per point), leaving T = 2a paper-admissible for the a x a diagonal — well
// above the ~1.5a greedy witnesses. Obstacles not captured by pair sums:
// 1+1+1+1 and 2+1+1 circles/lines. This script hunts constructive all-2
// witnesses with random-restart first-fit.
//
// REIMPLEMENTATION NOTE (2026-12-12 09:5xZ): the original pairs_greedy.js was
// lost in an execution-environment reset at 09:50Z after its a=7..28 results
// were published in the session log (k(a) table). This is a faithful
// reimplementation of the described method (random-restart first-fit, exact
// incremental line/circle accounting, deterministic LCG). The original LCG
// ordering is not bit-recoverable, so re-run k(a) may differ from the
// published first-run values; both are constructive lower bounds and the
// better one is authoritative. Calibration: addOK2 is cross-validated
// against the ablib triple predicate (both predicates) on random
// configurations before use (validate mode).
//
// Exactness: candidate acceptance uses an EXACT incremental check addOK2:
//   e is addable to W iff no forbidden quad {e,p,q,r}, p,q,r in W.
//   - collinear: 3 W-points on a common line through e (count per canonical
//     direction; >=3 => reject).
//   - concyclic: circle through e and 2 W-points; a circle through e holding
//     k W-points is hit by C(k,2) pairs, so k>=3 <=> pair-count >= 3.
//   Canonical circle key uses the FIXED two-fraction form (center reduced by
//   gcd(|ccx|,|ccy|,dd), r^2 = rr/dd^2 reduced by gcd(rr,dd^2)) — the
//   concentric-merge bug fixed in the 0720z session must not recur here.
//
// Modes:
//   node pairs_greedy.js validate <trials>     — cross-validate addOK2 vs ablib
//   node pairs_greedy.js run <a> <b> <restarts> <out.json>
// Witness is fully re-verified: ablib both predicates C(n,4) full scan +
// independent hash verifier (fixed canonicalization) + pair-sum distinctness.
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function gcd(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; }

// exact incremental add-check via line/circle accounting. W = array of [x,y].
function addOK2(W, ex, ey) {
  const n = W.length;
  // line accounting: canonical direction from e
  const lineCnt = new Map();
  for (let i = 0; i < n; i++) {
    let dx = W[i][0] - ex, dy = W[i][1] - ey;
    const g = gcd(dx, dy) || 1;
    dx /= g; dy /= g;
    if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
    const key = dx + ',' + dy;
    const c = (lineCnt.get(key) || 0) + 1;
    if (c >= 3) return false;
    lineCnt.set(key, c);
  }
  // circle accounting: circle through e and 2 W-points, canonical two-fraction key
  const circCnt = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    // circumcenter of (e, W[i], W[j]) as fractions with denominator dd
    const x2 = W[i][0], y2 = W[i][1], x3 = W[j][0], y3 = W[j][1];
    const s1 = ex * ex + ey * ey, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
    const A = 2 * (x2 - ex), B = 2 * (y2 - ey), C = s2 - s1;
    const E = 2 * (x3 - ex), F = 2 * (y3 - ey), G = s3 - s1;
    const dd = A * F - E * B;
    if (dd === 0) continue; // collinear triple — handled by line accounting
    const nx = C * F - G * B, ny = A * G - E * C;
    // radius^2 = ((ex*dd - nx)^2 + (ey*dd - ny)^2) / dd^2
    const rx = ex * dd - nx, ry = ey * dd - ny;
    const rr = rx * rx + ry * ry, dq = dd * dd;
    // canonical: center fraction gcd(|nx|,|ny|,|dd|), radius fraction gcd(rr,dd^2)
    let g1 = gcd(gcd(nx, ny), dd) || 1;
    let cnx = nx / g1, cny = ny / g1, cdd = dd / g1;
    if (cdd < 0) { cnx = -cnx; cny = -cny; cdd = -cdd; }
    const g2 = gcd(rr, dq) || 1;
    const key = cnx + ',' + cny + ',' + cdd + ',' + (rr / g2) + ',' + (dq / g2);
    const c = (circCnt.get(key) || 0) + 1;
    if (c >= 3) return false; // >=3 pairs on one circle through e => 3 W-points on it => 4 concyclic
    circCnt.set(key, c);
  }
  return true;
}

// RNG: deterministic LCG
function mkRng(seed) {
  let s = (seed * 2654435761) >>> 0;
  return () => { s = (1103515245 * s + 12345) >>> 0; return s; };
}
function shuffle(arr, rng) {
  for (let i = arr.length - 1; i > 0; i--) { const j = rng() % (i + 1); const t = arr[i]; arr[i] = arr[j]; arr[j] = t; }
  return arr;
}

function run(a, b, restarts, seed, pairMode) {
  const rng = mkRng(seed || 12345);
  // candidate pairs per column
  const cand = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let y1 = 0; y1 < b; y1++) for (let y2 = y1 + 1; y2 < b; y2++) t.push([y1, y2]);
    cand.push(t);
  }
  let best = null, bestK = -1;
  for (let r = 0; r < restarts; r++) {
    const colOrder = shuffle(Array.from({ length: a }, (_, i) => i), rng);
    const W = [];
    const usedSums = new Set();
    const profile = new Array(a).fill(0);
    const pairSums = [];
    for (const x of colOrder) {
      // memoized addability for column x against current W
      const addable = new Map();
      const isAdd = (y) => { let v = addable.get(y); if (v === undefined) { v = addOK2(W, x, y); addable.set(y, v); } return v; };
      const pairs = pairMode === 'asc' ? cand[x] : shuffle(cand[x].slice(), rng);
      for (const [y1, y2] of pairs) {
        const s = y1 + y2;
        if (usedSums.has(s)) continue;
        if (!isAdd(y1)) continue;
        // exact check of y2 against W + (x,y1): line O(n), circles through (x,y1) O(n)
        if (!addOK2(W.concat([[x, y1]]), x, y2)) continue;
        W.push([x, y1]); W.push([x, y2]);
        usedSums.add(s);
        profile[x] = 2;
        pairSums.push(s);
        break;
      }
    }
    const k = profile.filter(v => v === 2).length;
    if (k > bestK) { bestK = k; best = { W: W.map(p => p.slice()), profile: profile.slice(), pairSums: pairSums.slice() }; }
    if (k === a) break; // full all-2 (would refute the UNSAT table)
  }
  return { best, bestK };
}

// full verification: ablib both predicates C(n,4) + independent hash census + pair sums
function verifyFull(a, b, W) {
  const P = W.map(p => [p[0], p[1], 0]);
  const n = P.length;
  let bad = 0, quads = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    quads++;
    if (forbidden4(P[i], P[j], P[k], P[l]) || forbidden4_rat(P[i], P[j], P[k], P[l])) bad++;
  }
  // independent hash census: lines via pair direction keys, circles via triple keys
  const linePairs = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    let dx = P[j][0] - P[i][0], dy = P[j][1] - P[i][1];
    const g = gcd(dx, dy) || 1; dx /= g; dy /= g;
    if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
    const key = 'L' + dx + ',' + dy + ',' + (P[i][1] * dx - P[i][0] * dy); // line through (x0,y0) with dir (dx,dy): dy*x - dx*y = const
    linePairs.set(key, (linePairs.get(key) || 0) + 1);
  }
  let badLines = 0;
  for (const c of linePairs.values()) { const k = Math.round((1 + Math.sqrt(1 + 8 * c)) / 2); if (k >= 4) badLines++; }
  const circTriples = new Map();
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
    const [ex, ey] = [P[i][0], P[i][1]], [x2, y2] = [P[j][0], P[j][1]], [x3, y3] = [P[k][0], P[k][1]];
    const s1 = ex * ex + ey * ey, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
    const A = 2 * (x2 - ex), B = 2 * (y2 - ey), C = s2 - s1, E = 2 * (x3 - ex), F = 2 * (y3 - ey), G = s3 - s1;
    const dd = A * F - E * B;
    if (dd === 0) continue;
    const nx = C * F - G * B, ny = A * G - E * C;
    const rx = ex * dd - nx, ry = ey * dd - ny;
    const rr = rx * rx + ry * ry, dq = dd * dd;
    let g1 = gcd(gcd(nx, ny), dd) || 1;
    let cnx = nx / g1, cny = ny / g1, cdd = dd / g1;
    if (cdd < 0) { cnx = -cnx; cny = -cny; cdd = -cdd; }
    const g2 = gcd(rr, dq) || 1;
    const key = cnx + ',' + cny + ',' + cdd + ',' + (rr / g2) + ',' + (dq / g2);
    circTriples.set(key, (circTriples.get(key) || 0) + 1);
  }
  let badCircles = 0;
  for (const c of circTriples.values()) { if (c >= 4) badCircles++; } // C(k,3)>=4 <=> k>=4
  return { bad, quads, badLines, badCircles };
}

if (require.main === module) {
  const mode = process.argv[2];
  if (mode === 'validate') {
    const trials = +(process.argv[3] || 3000);
    const rng = mkRng(999);
    let mismatches = 0;
    for (let t = 0; t < trials; t++) {
      const a = 3 + rng() % 8, b = 3 + rng() % 8;
      const n = 2 + rng() % 8;
      const W = [];
      const seen = new Set();
      while (W.length < n) {
        const x = rng() % a, y = rng() % b;
        if (seen.has(x + ',' + y)) continue;
        seen.add(x + ',' + y); W.push([x, y]);
      }
      let ex, ey; do { ex = rng() % a; ey = rng() % b; } while (seen.has(ex + ',' + ey));
      // reference: ablib on W+e
      const P = W.map(p => [p[0], p[1], 0]); P.push([ex, ey, 0]);
      let ref = true;
      const m = P.length;
      for (let i = 0; i < m && ref; i++) for (let j = i + 1; j < m && ref; j++) for (let k = j + 1; k < m && ref; k++) for (let l = k + 1; l < m && ref; l++)
        if (forbidden4(P[i], P[j], P[k], P[l]) || forbidden4_rat(P[i], P[j], P[k], P[l])) ref = false;
      const mine = addOK2(W, ex, ey);
      if (ref !== mine) { mismatches++; if (mismatches < 5) console.error('MISMATCH', { a, b, W, ex, ey, ref, mine }); }
    }
    console.log(JSON.stringify({ trials, mismatches }));
    process.exit(mismatches ? 1 : 0);
  }
  const a = +process.argv[3], b = +process.argv[4];
  const restarts = +(process.argv[5] || 300);
  const out = process.argv[6] || null;
  const seed = +(process.argv[7] || 12345);
  const pairMode = process.argv[8] || null;
  const run2 = (a2, b2, r2, s2) => run(a2, b2, r2, s2, pairMode);
  const t0 = Date.now();
  const { best, bestK } = run2(a, b, restarts, seed);
  const vf = verifyFull(a, b, best.W);
  const sums = [];
  for (let x = 0; x < a; x++) if (best.profile[x] === 2) { const pts = best.W.filter(p => p[0] === x).map(p => p[1]).sort((u, v) => u - v); sums.push(pts[0] + pts[1]); }
  const sumsDistinct = new Set(sums).size === sums.length;
  const ok = vf.bad === 0 && vf.badLines === 0 && vf.badCircles === 0 && sumsDistinct;
  const res = {
    a, b, T: 2 * bestK, filledColumns: bestK, targetT: 2 * a, status: bestK === a ? 'FULL' : 'PARTIAL',
    method: 'all-2-profile random-restart first-fit (' + restarts + ' restarts, exact line/circle incremental check, asc pair-scan, seed ' + seed + (pairMode === 'asc' ? '' : ' NOTE: shuffle pair-scan mode'),
    witnessXY: best.W, profile: best.profile, pairSums: sums, pairSumsDistinct: sumsDistinct,
    ablibFullScan: { bad: vf.bad, quads: vf.quads }, hashVerify: { badLines: vf.badLines, badCircles: vf.badCircles },
    verified: ok, ms: Date.now() - t0,
  };
  console.log(`(${a},${a}) all-2: filled=${bestK}/${a} T=${res.T} ablibBad=${vf.bad} hashBad=${vf.badLines + vf.badCircles} sumsDistinct=${sumsDistinct} -> ${ok ? 'VALID' : 'INVALID'} (${res.ms}ms)`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { addOK2, run, verifyFull };
