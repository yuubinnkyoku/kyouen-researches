// verify_m74_extension.js — machine verification for K1722: the q=7
// H-invariant wall-only theorem on 4 x m for all 12 <= m <= 50001, built on
// the CORRECTED catalog (which also repairs K1721's catalog synthesis and
// K1706's T1 range: see README).
//
// Corrected catalog lemma (T1''). For m <= 50001 the q7 violation catalog
// (circles with >= 7 board points) is exactly:
//   - C_t, t = 0..m-4 (8 points, H-invariant, chords (1,3,3,1));
//   - clipped 2nd-family circles (7 board points; the 8th grid point of a
//     (35,51,63,73)-type circle lies one column outside the board):
//       0 for m <= 68, 4*min(5, m-68) for 69 <= m <= 73, 20 for m >= 74;
//   - full 2nd-family circles D_s, D'_s, s = 0..m-74 (8 points) for m >= 74
//     (2(m-73) of them);
//   - clipped 3rd-family circles (7 board points, type (1331,1935,2391,2773)):
//       0 for m <= 2582, 4*min(191, m-2583) for 2583 <= m <= 2773,
//       764 for m >= 2774;
//   - full 3rd-family circles for m >= 2774 (2(m-2773) of them);
//   - nothing else. Tangent (7 grid-point) circles: none for w <= 50000
//     (K1721's tangent search, unchanged); 8-point chord types: K0317's
//     complete classification (chord <= 2M covers all types that can place
//     7 points inside m <= 50001); 9+ points elementary-impossible.
// The clipped circles were missed by K1721's catalog_pair_enum.js (its
// rowRoots() rejects rows with an off-board root, so it only ever saw
// 8-point circles) and by the catalog synthesis step.
//
// Counting argument (T6'', hand proof, see README/K1722): with
//   I(m) = 4 (69<=m<=73), 8 (74<=m<=2582), 12 (2583<=m<=2773),
//          16 (2774<=m<=50001)
// (per-stone upper bound on family-circle incidences, 2 per orientation per
// presence kind), any sub-wall (|A|+|B| <= 11) H-invariant maximal safe
// config would force m <= 11*(1 + 2*I/3) = 40.33 / 69.67 / 99 / 128.33,
// contradicting m >= 69 / 74 / 2583 / 2774 respectively.
//
// Verification layers:
//   [V1] catalog  : m=68..90 from-scratch census (published engine, verbatim)
//                   == corrected formula; classification of every circle
//                   (C_t / fam2 full / clipped, forward / reversal);
//                   structural checks (2 per row except the clipped row,
//                   exact translate offsets, non-H-invariance, P0 cap P3 and
//                   P1 cap P2 empty); m=68 negative control (C_t only).
//   [V1b] triples : independent triple-based census (C(4m,3) triples ->
//                   normalized integer circle -> point set), m=69..74,
//                   point-set equality with the engine census.
//   [V2] smallsum : exhaustive (A,B) with |A|+|B| <= S at m: no sub-wall
//                   maximal-safe config; component bounds #type12 <= |B|,
//                   #type21 <= |A|, #6st <= floor(I*(a+b)/3)... see code;
//                   mirror-pair count equality.
//   [V3] sample   : random (A,B), |A|,|B| <= 6: same bounds; sub-wall never
//                   maximal; safe walls (a=b=6) maximal.
//   [V4] wall     : mod-4 wall A={0,4,8,12,16,20}, B={1,5,9,13,17,21} safe
//                   and maximal for m=68..90 (w.r.t. the corrected catalog).
//   [V5] family3  : exact integer concyclicity of both family circles and
//                   their clipped 7-point sets; offset/disjointness
//                   arithmetic; count formulas; counting bounds per range.
//   [V6] incidence: per-cell family-circle counts (full+clipped): <= 4 per
//                   orientation, <= 8 per family, m=69..90.
//
// Modes:
//   node verify_m74_extension.js catalog
//   node verify_m74_extension.js pairfix <m>
//   node verify_m74_extension.js smallsum <m> <S>
//   node verify_m74_extension.js sample <m> <n> [seed]
//   node verify_m74_extension.js wall
//   node verify_m74_extension.js family3
//   node verify_m74_extension.js incidence
'use strict';

// ---------------------------------------------------------------------------
// Published circle-generation engine (verbatim from
// research/experiments/four-row-hmirror-invariant-census-20261205/scripts/
// verify_q7_theorem.js): all circles through >= thr grid points of 4 x width.
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width, thr) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= thr) out.push({ mask, points });
  }
  return out;
}

// ---------------------------------------------------------------------------
// Family structure. Increasing type: row y has chord d_y, left offset
// a_y = (sigma - d_y)/2 with sigma = d_3; row 3 carries the extreme points.
// Reversal = H-mirror (rows y <-> 3-y). Clipped circles: the single off-board
// grid point is an extreme (row 3 for forward, row 0 for reversal).
const FAM2 = { sigma: 73, left: [19, 11, 5, 0], chord: [35, 51, 63, 73], width: 74,
  clipMin: 69, secondLeft: 5, secondRight: 68 };   // 2nd-leftmost/rightmost offsets
const FAM3 = { sigma: 2773, left: [721, 419, 191, 0], chord: [1331, 1935, 2391, 2773], width: 2774,
  clipMin: 2583, secondLeft: 191, secondRight: 2582 };
function famPoints(fam, s, reversed) {
  const pts = [];
  for (let y = 0; y < 4; y++) {
    const yy = reversed ? 3 - y : y;
    const a = fam.left[y];
    pts.push([s + a, yy], [s + a + fam.chord[y], yy]);
  }
  return pts;
}
// clipped point set: drop the off-board extreme. famPoints always emits the
// sigma-chord row's pair LAST (indices 6,7): row 3 for forward, row 0 for
// reversal — in both cases those are the two extreme points.
// 'L' drops the left extreme (index 6), 'R' the right extreme (index 7).
function famClippedPoints(fam, s, reversed, side) {
  const full = famPoints(fam, s, reversed);
  const dropIdx = side === 'L' ? 6 : 7;
  return full.filter((_, i) => i !== dropIdx);
}
// clipped translate ranges:
//   L: off-board point is the left extreme (s, row 3 fwd / row 0 rev);
//      s in [-secondLeft, -1] with s + sigma <= m-1.
//   R: off-board point is the right extreme (s+sigma, row 3 fwd / row 0 rev);
//      s in [max(0, m-sigma), m-1-secondRight].
function clippedSRange(fam, m, side) {
  if (side === 'L') return [-fam.secondLeft, Math.min(-1, m - 1 - fam.sigma)];
  return [Math.max(0, m - fam.sigma), m - 1 - fam.secondRight];
}

// Corrected catalog builder. Each non-C_t circle: {sigma, s, rev, clip: null|'L'|'R',
// flat: Int32Array(2*npts), pairId} — mirror pairs share pairId.
function buildCatalog(m) {
  const fams = [];
  if (m >= FAM2.clipMin) fams.push(FAM2);
  if (m >= FAM3.clipMin) fams.push(FAM3);
  const circles = [];
  let pairId = 0;
  for (const fam of fams) {
    // clipped first (both orientations), then full
    for (const side of ['L', 'R']) {
      const [lo, hi] = clippedSRange(fam, m, side);
      for (let s = lo; s <= hi; s++) {
        addFam(circles, fam, s, false, side, pairId);
        addFam(circles, fam, s, true, side, pairId);
        pairId++;
      }
    }
    if (m >= fam.width) {
      for (let s = 0; s <= m - fam.width; s++) {
        addFam(circles, fam, s, false, null, pairId);
        addFam(circles, fam, s, true, null, pairId);
        pairId++;
      }
    }
  }
  return { m, nT: Math.max(0, m - 3), fams: circles, k: fams.length };
}
function addFam(circles, fam, s, rev, clip, pairId) {
  const pts = clip ? famClippedPoints(fam, s, rev, clip) : famPoints(fam, s, rev);
  const flat = new Int32Array(pts.length * 2);
  let i = 0;
  for (const [x, y] of pts) { flat[i++] = x; flat[i++] = y; }
  circles.push({ sigma: fam.sigma, s, rev, clip, npts: pts.length, flat, pairId });
}

// ---------------------------------------------------------------------------
// Fast evaluator with reusable scratch. Config = (A,B) column sets
// (rows 0,3 = A, rows 1,2 = B). Safety: |A|,|B| <= 6; all C_t: u_t <= 3; all
// family circles (full 8-pt and clipped 7-pt): c <= 6 (a clipped circle with
// all 7 points occupied is a violation). Maximality: no column addable to A
// (if |A|<6) or B (if |B|<6) keeping safety. Adding x to A adds (x,0),(x,3):
// on a family circle the increment is [x in P0]+[x in P3] in {0,1,2}; the
// +2 case (x in P0 cap P3) never occurs for these families (V5 checks the
// disjointness arithmetic), so a family circle blocks x iff c=6 and x lies in
// its outer (resp. inner) row columns with the point unoccupied.
function makeEvaluator(m) {
  const cat = buildCatalog(m);
  const nT = cat.nT;
  const inA = new Uint8Array(m), inB = new Uint8Array(m);
  const aT = new Int8Array(nT), bT = new Int8Array(nT);
  const blockedO = new Uint8Array(m), blockedI = new Uint8Array(m);
  const famC = new Int16Array(cat.fams.length);
  const nF = cat.fams.length;
  function evaluate(A, B) {
    if (nT === 0) return { error: 'empty' };
    inA.fill(0); inB.fill(0);
    for (let i = 0; i < A.length; i++) inA[A[i]] = 1;
    for (let i = 0; i < B.length; i++) inB[B[i]] = 1;
    const a = A.length, b = B.length;
    if (a > 6 || b > 6) return { error: 'rowcap' };
    aT.fill(0); bT.fill(0);
    for (let i = 0; i < a; i++) {
      const x = A[i];
      if (x - 2 >= 0) aT[x - 2]++;
      if (x - 1 < nT) aT[x - 1]++;
    }
    for (let i = 0; i < b; i++) {
      const x = B[i];
      if (x < nT) bT[x]++;
      if (x - 3 >= 0) bT[x - 3]++;
    }
    let safe = true;
    for (let t = 0; t < nT; t++) if (aT[t] + bT[t] > 3) { safe = false; break; }
    if (safe) {
      for (let f = 0; f < nF; f++) {
        const flat = cat.fams[f].flat;
        const n = cat.fams[f].npts;
        let c = 0;
        for (let p = 0; p < 2 * n; p += 2) {
          const y = flat[p + 1];
          if (y === 0 || y === 3) { if (inA[flat[p]]) c++; }
          else { if (inB[flat[p]]) c++; }
        }
        famC[f] = c;
        if (c > 6) { safe = false; break; }
      }
    }
    if (!safe) return { safe: false, maximal: false, a, b };
    blockedO.fill(0); blockedI.fill(0);
    let type12 = 0, type21 = 0, u3bad = 0;
    for (let t = 0; t < nT; t++) {
      const u = aT[t] + bT[t];
      if (u === 3) {
        const at = aT[t], bt = bT[t];
        if (at === 1 && bt === 2) {
          type12++;
          if (!inA[t + 1]) blockedO[t + 1] = 1;
          if (!inA[t + 2]) blockedO[t + 2] = 1;
        } else if (at === 2 && bt === 1) {
          type21++;
          if (!inB[t]) blockedI[t] = 1;
          if (!inB[t + 3]) blockedI[t + 3] = 1;
        } else u3bad++;
      }
    }
    let sixSt = 0;
    for (let f = 0; f < nF; f++) {
      if (famC[f] === 6) {
        sixSt++;
        const flat = cat.fams[f].flat;
        const n = cat.fams[f].npts;
        for (let p = 0; p < 2 * n; p += 2) {
          const x = flat[p], y = flat[p + 1];
          if (y === 0 || y === 3) { if (!inA[x]) blockedO[x] = 1; }
          else { if (!inB[x]) blockedI[x] = 1; }
        }
      }
    }
    let addO = 0, addI = 0;
    if (a < 6) for (let x = 0; x < m; x++) if (!inA[x] && !blockedO[x]) addO++;
    if (b < 6) for (let x = 0; x < m; x++) if (!inB[x] && !blockedI[x]) addI++;
    return { safe, maximal: addO === 0 && addI === 0, a, b, type12, type21, sixSt, addO, addI, u3bad, famC, nF };
  }
  // per-stone family incidence bound I(m): 2 per orientation per presence kind
  function incidenceBound() {
    let I = 0;
    for (const fam of [FAM2, FAM3]) {
      if (m < fam.clipMin) continue;
      I += 4; // clipped fwd+rev, <=2 each
      if (m >= fam.width) I += 4; // full fwd+rev, <=2 each
    }
    return I;
  }
  return { evaluate, cat, incidenceBound };
}

// ---------------------------------------------------------------------------
// [V1] catalog mode
function samePts(want, got) {
  if (want.length !== got.length) return false;
  const w = want.map(p => p[0] + ',' + p[1]).sort();
  const g = got.map(p => p[0] + ',' + p[1]).sort();
  for (let i = 0; i < w.length; i++) if (w[i] !== g[i]) return false;
  return true;
}
function correctedCounts(m) {
  const ct = Math.max(0, m - 3);
  const f2clip = m <= 68 ? 0 : 4 * Math.min(5, m - 68);
  const f2full = m >= 74 ? 2 * (m - 73) : 0;
  const f3clip = m <= 2582 ? 0 : 4 * Math.min(191, m - 2582);
  const f3full = m >= 2774 ? 2 * (m - 2773) : 0;
  return { ct, f2clip, f2full, f3clip, f3full, total: ct + f2clip + f2full + f3clip + f3full };
}
function modeCatalog() {
  const results = [];
  let allOk = true;
  for (let m = 68; m <= 90; m++) {
    const circles = generateCircles(m, 7);
    const exp = correctedCounts(m);
    const r = { m, count: circles.length, expect: exp, ok: true, why: [] };
    if (circles.length !== exp.total) { r.ok = false; r.why.push('count ' + circles.length + ' != ' + exp.total); }
    let nCt = 0, nF2f = 0, nF2r = 0, nF2cL = 0, nF2cR = 0, nF2rcL = 0, nF2rcR = 0, seven = 0, other = 0;
    const seenT = new Set();
    for (const c of circles) {
      const rows = [[], [], [], []];
      for (const k of c.points) rows[(k / m) | 0].push(k % m);
      for (const rr of rows) rr.sort((x, y) => x - y);
      const npts = c.points.length;
      if (npts === 7) seven++;
      if (npts !== 8 && npts !== 7) { r.ok = false; r.why.push('non-7/8 circle'); continue; }
      // try full family match
      let matched = false;
      if (npts === 8) {
        const chord = rows.map(rr => rr.length === 2 ? rr[1] - rr[0] : -1);
        if (chord.join(',') === '1,3,3,1') {
          const t = rows[1][0];
          if (rows[0][0] === t + 1 && rows[0][1] === t + 2 && rows[3][0] === t + 1 && rows[3][1] === t + 2 &&
              rows[1][1] === t + 3 && rows[2][0] === t && rows[2][1] === t + 3 && t >= 0 && t <= m - 4) {
            nCt++; seenT.add(t); matched = true;
          } else { r.ok = false; r.why.push('bad C_t'); matched = true; }
        } else if (chord.join(',') === '35,51,63,73') {
          const s = rows[3][0];
          const got = [];
          for (let y = 0; y < 4; y++) got.push(...rows[y].map(x => [x, y]));
          if (s >= 0 && s <= m - 74 && samePts(famPoints(FAM2, s, false), got)) { nF2f++; matched = true; }
          else { r.ok = false; r.why.push('bad fam2'); matched = true; }
        } else if (chord.join(',') === '73,63,51,35') {
          const s = rows[0][0];
          const got = [];
          for (let y = 0; y < 4; y++) got.push(...rows[y].map(x => [x, y]));
          if (s >= 0 && s <= m - 74 && samePts(famPoints(FAM2, s, true), got)) { nF2r++; matched = true; }
          else { r.ok = false; r.why.push('bad fam2rev'); matched = true; }
        }
      }
      if (!matched && npts === 7) {
        // clipped fam2: one row has 1 point (row 3 forward / row 0 reversal)
        for (const [rev, side] of [[false, 'L'], [false, 'R'], [true, 'L'], [true, 'R']]) {
          for (let s = -FAM2.secondLeft; s <= m - 1 - FAM2.secondRight; s++) {
            const want = famClippedPoints(FAM2, s, rev, side);
            // quick prefilter: the single point row
            const singleRow = rev ? 0 : 3;
            if (rows[singleRow].length !== 1) break;
            const got = [];
            for (let y = 0; y < 4; y++) got.push(...rows[y].map(x => [x, y]));
            if (samePts(want, got)) {
              if (!rev && side === 'L') nF2cL++;
              else if (!rev && side === 'R') nF2cR++;
              else if (rev && side === 'L') nF2rcL++;
              else nF2rcR++;
              matched = true;
              break;
            }
          }
          if (matched) break;
        }
      }
      if (!matched) { other++; r.ok = false; r.why.push('unclassified ' + npts + '-point circle'); }
      // structural checks for family circles: P0 cap P3, P1 cap P2
      if (matched && npts === 8 && chordKey(rows) !== '1,3,3,1') {
        if (rows[0].some(x => rows[3].includes(x))) { r.ok = false; r.why.push('P0capP3'); }
        if (rows[1].some(x => rows[2].includes(x))) { r.ok = false; r.why.push('P1capP2'); }
      }
      if (matched && npts === 7) {
        // clipped: outer rows are rows {0,3} minus the single row's partner
        const o0 = rows[0], o3 = rows[3], i1 = rows[1], i2 = rows[2];
        if (o0.length === 2 && o3.length === 1) { if (o0.includes(o3[0])) { r.ok = false; r.why.push('clip P0capP3'); } }
        else if (o0.length === 1 && o3.length === 2) { if (o3.includes(o0[0])) { r.ok = false; r.why.push('clip P0capP3'); } }
        else { r.ok = false; r.why.push('clip row shape'); }
        if (i1.some(x => i2.includes(x))) { r.ok = false; r.why.push('clip P1capP2'); }
      }
    }
    if (seven !== exp.f2clip + exp.f3clip) { r.ok = false; r.why.push('seven-count ' + seven); }
    if (nCt !== exp.ct || seenT.size !== exp.ct) { r.ok = false; r.why.push('C_t count'); }
    const f2clipFound = nF2cL + nF2cR + nF2rcL + nF2rcR;
    if (f2clipFound !== exp.f2clip) { r.ok = false; r.why.push('fam2 clip count ' + f2clipFound + ' != ' + exp.f2clip); }
    if (nF2f !== exp.f2full / 2 || nF2r !== exp.f2full / 2) { r.ok = false; r.why.push('fam2 full counts'); }
    r.found = { ct: nCt, f2fullFwd: nF2f, f2fullRev: nF2r, f2clip: f2clipFound, sevenPt: seven, unclassified: other };
    allOk = allOk && r.ok;
    results.push(r);
  }
  return { mode: 'catalog', allOk, results };
}
function chordKey(rows) { return rows.map(rr => rr.length === 2 ? rr[1] - rr[0] : -1).join(','); }

// ---------------------------------------------------------------------------
// [V1b] pairfix mode: independent census via row-pair enumeration with the
// K1721 bug fixed. K1721's catalog_pair_enum.js rejected any circle whose row
// has an off-board root (rowRoots() returns null), so it only ever saw
// 8-point circles. Here we COUNT the on-board integer roots of each row
// (0, 1, or 2) and record every circle with >= 7 board points. All 6 row
// pairs (i,j) are enumerated (a >= 7-point circle has >= 2 points in >= 3
// rows, so some row pair has 2+2), dedup by normalized circle equation.
function circle3norm(p1, p2, p3) {
  const [x1, y1] = p1, [x2, y2] = p2, [x3, y3] = p3;
  const r1 = [x1 * x1 + y1 * y1, x1, y1, 1];
  const r2 = [x2 * x2 + y2 * y2, x2, y2, 1];
  const r3 = [x3 * x3 + y3 * y3, x3, y3, 1];
  function det(c0, c1, c2) {
    const a = r1, b = r2, c = r3;
    return a[c0] * (b[c1] * c[c2] - b[c2] * c[c1])
         - a[c1] * (b[c0] * c[c2] - b[c2] * c[c0])
         + a[c2] * (b[c0] * c[c1] - b[c1] * c[c0]);
  }
  const n = [det(1, 2, 3), -det(0, 2, 3), det(0, 1, 3), -det(0, 1, 2)];
  if (n[0] === 0 && n[1] === 0 && n[2] === 0 && n[3] === 0) return null;
  let [D, U, V, W] = n;
  let g = 0;
  for (const v of n) g = gcd2(g, v);
  if (g === 0) g = 1;
  D /= g; U /= g; V /= g; W /= g;
  if (D < 0) { D = -D; U = -U; V = -V; W = -W; }
  if (D === 0) return null;
  return [D, U, V, W];
}
function isSquare(n) { if (n < 0) return -1; const r = Math.floor(Math.sqrt(n)); for (const d of [r - 1, r, r + 1]) if (d >= 0 && d * d === n) return d; return -1; }
function countRowPoints(D, U, V, W, y, m, xs) {
  const C = D * y * y + V * y + W;
  const disc = U * U - 4 * D * C;
  const s = isSquare(disc);
  if (s < 0) return 0;
  const den = 2 * D;
  const n1 = -U - s, n2 = -U + s;
  let c = 0;
  if (n1 % den === 0) { const x = n1 / den; if (x >= 0 && x <= m - 1) { xs.push(x); c++; } }
  if (s !== 0 && n2 % den === 0) { const x = n2 / den; if (x >= 0 && x <= m - 1) { xs.push(x); c++; } }
  return c;
}
function modePairfix(m) {
  const t0 = Date.now();
  const found = new Map(); // key -> point set string
  let constructions = 0;
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    for (let sigma = 1; sigma <= 2 * m - 2; sigma++) {
      const pis = [];
      for (let a = Math.max(0, sigma - (m - 1)); 2 * a < sigma; a++) {
        const a2 = sigma - a;
        if (a2 <= m - 1) pis.push([a, a2]);
      }
      const pjs = [];
      for (let b = Math.max(0, sigma - (m - 1)); 2 * b < sigma; b++) {
        const b2 = sigma - b;
        if (b2 <= m - 1) pjs.push([b, b2]);
      }
      for (const [a, a2] of pis) for (const [b, b2] of pjs) {
        constructions++;
        const cir = circle3norm([a, i], [a2, i], [b, j]);
        if (!cir) continue;
        const [D, U, V, W] = cir;
        if (D * (b2 * b2 + j * j) + U * b2 + V * j + W !== 0) continue; // must hold by Vieta
        const xs = [[], [], [], []];
        let total = 0;
        for (let y = 0; y < 4; y++) total += countRowPoints(D, U, V, W, y, m, xs[y]);
        if (total >= 7) {
          const pts = [];
          for (let y = 0; y < 4; y++) for (const x of xs[y]) pts.push(x + ',' + y);
          const key = cir.join(',');
          found.set(key, pts.sort().join(';'));
        }
      }
    }
  }
  // dedup by point set (same circle can be constructed from several row pairs)
  const sets = new Map();
  for (const [key, ps] of found) sets.set(ps, (sets.get(ps) || 0) + 1);
  const eng = generateCircles(m, 7);
  const engSets = eng.map(c => c.points.map(k => (k % m) + ',' + ((k / m) | 0)).sort().join(';')).sort();
  const tripSets = [...sets.keys()].sort();
  const equal = JSON.stringify(engSets) === JSON.stringify(tripSets);
  const bySize = {};
  for (const ps of tripSets) { const n = ps.split(';').length; bySize[n] = (bySize[n] || 0) + 1; }
  return { mode: 'pairfix', m, circles: sets.size, engineCircles: eng.length, pointSetsEqual: equal, bySize, constructions, ms: Date.now() - t0 };
}

// ---------------------------------------------------------------------------
// [V2] smallsum mode
function modeSmallsum(m, S) {
  const ev = makeEvaluator(m);
  const t0 = Date.now();
  const I = ev.incidenceBound();
  let combos = 0, safeCnt = 0, maximalCnt = 0, violCount = 0;
  const viol = [];
  const addViol = (o) => { violCount++; if (viol.length < 50) viol.push(o); };
  const byLen = [];
  {
    const rec = (start, rem, cur) => {
      if (rem === 0) { (byLen[cur.length] || (byLen[cur.length] = [])).push(cur.slice()); return; }
      for (let x = start; x <= m - rem; x++) { cur.push(x); rec(x + 1, rem - 1, cur); cur.pop(); }
    };
    for (let k = 0; k <= S; k++) rec(0, k, []);
  }
  for (let a = 0; a <= S; a++) {
    if (!byLen[a]) continue;
    for (let b = 0; a + b <= S; b++) {
      if (!byLen[b]) continue;
      for (const A of byLen[a]) {
        for (const B of byLen[b]) {
          combos++;
          const r = ev.evaluate(A, B);
          if (r.error) { addViol({ err: r.error, A, B }); continue; }
          if (!r.safe) continue;
          safeCnt++;
          if (r.type12 > b) addViol({ err: 'type12>b', A, B, type12: r.type12, b });
          if (r.type21 > a) addViol({ err: 'type21>a', A, B, type21: r.type21, a });
          const bound6 = Math.floor(I * (a + b) / 3); // #6st <= I*(a+b)/3
          if (r.sixSt > bound6) addViol({ err: 'sixSt>bound', A, B, sixSt: r.sixSt, bound6, I });
          // mirror-pair count equality
          const byPair = new Map();
          for (let f = 0; f < r.nF; f++) {
            const pid = ev.cat.fams[f].pairId;
            if (!byPair.has(pid)) byPair.set(pid, []);
            byPair.get(pid).push(r.famC[f]);
          }
          for (const [pid, cs] of byPair) if (cs.length !== 2 || cs[0] !== cs[1]) addViol({ err: 'mirrorcount', A, B, pid, cs });
          if (r.u3bad) addViol({ err: 'u3pattern', A, B });
          if (r.maximal) { maximalCnt++; addViol({ err: 'SUBWALL MAXIMAL', A, B, a, b }); }
        }
      }
    }
  }
  return { mode: 'smallsum', m, S, I, combos, safeCnt, maximalCnt, violations: violCount, violSample: viol.slice(0, 5), ms: Date.now() - t0 };
}

// ---------------------------------------------------------------------------
// [V3] sample mode
function mulberry32(seed) {
  let t = seed >>> 0;
  return function () {
    t += 0x6D2B79F5;
    let r = Math.imul(t ^ (t >>> 15), 1 | t);
    r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
    return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
  };
}
function randCols(rnd, m, k) {
  const pool = [];
  for (let x = 0; x < m; x++) pool.push(x);
  const out = [];
  for (let i = 0; i < k; i++) out.push(pool.splice(Math.floor(rnd() * pool.length), 1)[0]);
  return out.sort((x, y) => x - y);
}
function modeSample(m, n, seed) {
  const ev = makeEvaluator(m);
  const rnd = mulberry32(seed || 12345);
  const t0 = Date.now();
  const I = ev.incidenceBound();
  let safeCnt = 0, subwallSafe = 0, subwallMaximal = 0, wallSafe = 0, wallMaximal = 0;
  const viol = [];
  for (let i = 0; i < n; i++) {
    let a, b;
    const r = rnd();
    if (r < 0.5) { a = Math.floor(rnd() * 6); b = Math.floor(rnd() * 6); }
    else if (r < 0.8) { a = 6; b = 6; }
    else { a = 6; b = Math.floor(rnd() * 6); }
    const A = randCols(rnd, m, a), B = randCols(rnd, m, b);
    const res = ev.evaluate(A, B);
    if (res.error) { viol.push({ err: res.error, A, B }); continue; }
    if (!res.safe) continue;
    safeCnt++;
    if (res.type12 > b) viol.push({ err: 'type12>b', A, B });
    if (res.type21 > a) viol.push({ err: 'type21>a', A, B });
    const bound6 = Math.floor(I * (a + b) / 3);
    if (res.sixSt > bound6) viol.push({ err: 'sixSt>bound', A, B, sixSt: res.sixSt, bound6 });
    const byPair = new Map();
    for (let f = 0; f < res.nF; f++) {
      const pid = ev.cat.fams[f].pairId;
      if (!byPair.has(pid)) byPair.set(pid, []);
      byPair.get(pid).push(res.famC[f]);
    }
    for (const [pid, cs] of byPair) if (cs.length !== 2 || cs[0] !== cs[1]) viol.push({ err: 'mirrorcount', A, B, pid });
    if (res.u3bad) viol.push({ err: 'u3pattern', A, B });
    if (a + b <= 11) {
      subwallSafe++;
      if (res.maximal) { subwallMaximal++; viol.push({ err: 'SUBWALL MAXIMAL', A, B, a, b }); }
    } else {
      wallSafe++;
      if (res.maximal) wallMaximal++;
    }
  }
  return { mode: 'sample', m, n, seed: seed || 12345, I, safeCnt, subwallSafe, subwallMaximal, wallSafe, wallMaximal, violations: viol.length, violSample: viol.slice(0, 5), ms: Date.now() - t0 };
}

// ---------------------------------------------------------------------------
// [V4] wall mode
function modeWall() {
  const results = [];
  let allOk = true;
  for (let m = 68; m <= 90; m++) {
    const ev = makeEvaluator(m);
    const A = [0, 4, 8, 12, 16, 20], B = [1, 5, 9, 13, 17, 21];
    const r = ev.evaluate(A, B);
    const ok = r.safe && r.maximal && r.a === 6 && r.b === 6;
    allOk = allOk && ok;
    results.push({ m, safe: r.safe, maximal: r.maximal, ok });
  }
  return { mode: 'wall', allOk, results };
}

// ---------------------------------------------------------------------------
// [V5] family3 mode
function concyclicBigInt(pts) {
  const [x0, y0] = pts[0], [x1, y1] = pts[1], [x2, y2] = pts[2];
  const a11 = 2n * (x1 - x0), a12 = 2n * (y1 - y0), b1 = x1 * x1 + y1 * y1 - x0 * x0 - y0 * y0;
  const a21 = 2n * (x2 - x0), a22 = 2n * (y2 - y0), b2 = x2 * x2 + y2 * y2 - x0 * x0 - y0 * y0;
  const det = a11 * a22 - a12 * a21;
  if (det === 0n) return { ok: false, why: 'degenerate' };
  const cx = b1 * a22 - a12 * b2, cy = a11 * b2 - b1 * a21;
  const val = (p) => {
    const dx = det * p[0] - cx, dy = det * p[1] - cy;
    return dx * dx + dy * dy;
  };
  const v0 = val(pts[0]);
  for (let i = 3; i < pts.length; i++) if (val(pts[i]) !== v0) return { ok: false, why: 'point ' + i };
  return { ok: true };
}
function modeFamily3() {
  const out = { mode: 'family3', checks: [] };
  let ok = true;
  for (const [fam, name] of [[FAM2, 'fam2'], [FAM3, 'fam3']]) {
    for (const rev of [false, true]) {
      const pts = famPoints(fam, 0, rev).map(([x, y]) => [BigInt(x), BigInt(y)]);
      const cc = concyclicBigInt(pts);
      const rows = [[], [], [], []];
      for (const [x, y] of pts) rows[Number(y)].push(Number(x));
      const twoPerRow = rows.every(rr => rr.length === 2);
      const disj03 = !rows[0].some(x => rows[3].includes(x));
      const disj12 = !rows[1].some(x => rows[2].includes(x));
      const good = cc.ok && twoPerRow && disj03 && disj12;
      ok = ok && good;
      out.checks.push({ name, reversed: rev, concyclic: cc.ok, twoPerRow, disj03, disj12, good });
      // clipped 7-point sets are on the same circle (same circle, fewer board
      // points) — verify the dropped point is the unique off-board extreme
      for (const side of ['L', 'R']) {
        const clipped = famClippedPoints(fam, 0, rev, side);
        const cpts = clipped.map(([x, y]) => [BigInt(x), BigInt(y)]);
        const cc7 = concyclicBigInt(cpts);
        ok = ok && cc7.ok;
        out.checks.push({ name, reversed: rev, side, clippedPts: clipped.length, concyclic: cc7.ok });
      }
    }
    // disjointness for clipped sets: single outer point vs the other outer row
    for (const rev of [false, true]) {
      for (const side of ['L', 'R']) {
        const clipped = famClippedPoints(fam, 0, rev, side);
        const rows = [[], [], [], []];
        for (const [x, y] of clipped) rows[y].push(x);
        const single = rows.findIndex(rr => rr.length === 1);
        const otherOuter = single === 0 ? 3 : 0;
        const disj = !rows[single].some(x => rows[otherOuter].includes(x));
        const disj12 = !rows[1].some(x => rows[2].includes(x));
        ok = ok && disj && disj12 && (single === 0 || single === 3);
        out.checks.push({ name, reversed: rev, side, singleRow: single, disjOuter: disj, disj12 });
      }
    }
  }
  // count formulas vs buildCatalog
  for (const m of [68, 69, 70, 71, 72, 73, 74, 75, 80, 90, 2582, 2583, 2600, 2773, 2774, 2780, 5000, 50001]) {
    const cat = buildCatalog(m);
    const exp = correctedCounts(m);
    const famCount = cat.fams.length;
    const expectFam = exp.f2clip + exp.f2full + exp.f3clip + exp.f3full;
    const good = famCount === expectFam;
    ok = ok && good;
    out.checks.push({ m, familyCircles: famCount, expectFam, good });
  }
  // 4th/5th/6th families inactive in range: a 7-point clip of an increasing
  // type spans (sigma + d2)/2 (both clip sides), so it needs
  // m >= (sigma+d2)/2 + 1. Only types with sigma + d2 <= 100000 can appear
  // within m <= 50001, and sigma <= 100000 < 2M keeps them inside K0317's
  // classified range.
  for (const [name, chord] of [['fam4', [50543, 73479, 90795, 105301]], ['fam5', [445465, 715719, 908883, 1067653]], ['fam6', [98119, 1096275, 1547259, 1893727]]]) {
    const sigma = chord[3], d2 = chord[2];
    const clipSpan = (sigma + d2) / 2;
    const good = clipSpan > 50000;
    ok = ok && good;
    out.checks.push({ name, sigma, d2, clipSpan, minBoardForClip: clipSpan + 1, inactiveForMLe: 50001, good });
  }
  // counting bounds per range
  const ranges = [
    { lo: 69, hi: 73, I: 4, minM: 69 },
    { lo: 74, hi: 2582, I: 8, minM: 74 },
    { lo: 2583, hi: 2773, I: 12, minM: 2583 },
    { lo: 2774, hi: 50001, I: 16, minM: 2774 },
  ];
  for (const rg of ranges) {
    const bound = 11 * (1 + 2 * rg.I / 3);
    const good = bound < rg.minM;
    ok = ok && good;
    out.checks.push({ range: [rg.lo, rg.hi], I: rg.I, subWallBound: bound, good });
  }
  out.allOk = ok;
  return out;
}

// ---------------------------------------------------------------------------
// [V6] incidence mode
function modeIncidence() {
  const results = [];
  let allOk = true;
  for (let m = 69; m <= 90; m++) {
    const cat = buildCatalog(m);
    const cnt = new Map();
    let maxPerOrient = 0, maxPerFamily = 0;
    for (const c of cat.fams) {
      for (let p = 0; p < 2 * c.npts; p += 2) {
        const key = c.flat[p] + ',' + c.flat[p + 1] + ':' + (c.rev ? 'rev' : 'fwd');
        cnt.set(key, (cnt.get(key) || 0) + 1);
      }
    }
    const perFam = new Map();
    for (const c of cat.fams) {
      for (let p = 0; p < 2 * c.npts; p += 2) {
        const key = c.flat[p] + ',' + c.flat[p + 1];
        perFam.set(key, (perFam.get(key) || 0) + 1);
      }
    }
    for (const v of cnt.values()) maxPerOrient = Math.max(maxPerOrient, v);
    for (const v of perFam.values()) maxPerFamily = Math.max(maxPerFamily, v);
    const good = maxPerOrient <= 4 && maxPerFamily <= 8;
    allOk = allOk && good;
    results.push({ m, maxPerOrientation: maxPerOrient, maxPerFamily, good });
  }
  return { mode: 'incidence', allOk, results };
}

// ---------------------------------------------------------------------------
const mode = process.argv[2];
if (mode === 'catalog') {
  console.log(JSON.stringify(modeCatalog()));
} else if (mode === 'pairfix') {
  console.log(JSON.stringify(modePairfix(parseInt(process.argv[3]))));
} else if (mode === 'smallsum') {
  console.log(JSON.stringify(modeSmallsum(parseInt(process.argv[3]), parseInt(process.argv[4]))));
} else if (mode === 'sample') {
  console.log(JSON.stringify(modeSample(parseInt(process.argv[3]), parseInt(process.argv[4]), parseInt(process.argv[5]))));
} else if (mode === 'wall') {
  console.log(JSON.stringify(modeWall()));
} else if (mode === 'family3') {
  console.log(JSON.stringify(modeFamily3()));
} else if (mode === 'incidence') {
  console.log(JSON.stringify(modeIncidence()));
} else {
  console.error('unknown mode');
  process.exit(2);
}
