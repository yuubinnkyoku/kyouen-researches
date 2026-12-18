#!/usr/bin/env node
// squarem-even-fullset verifier (fast lane, 2026-12-18 1506z)
//
// Point-set level definitions (K2572):
//   X_M = { (x,y) in Z^2 : x^2 + y^2 = M }  (full lattice circle)
//   W(X) = min over 5-subsets Q of max(range_x(Q), range_y(Q))   (min L-inf span)
//   D(X) = min over 5-subsets Q of max(range(x+y), range(x-y))  (min rotated span)
//   failure(X) :<=> W(X) = D(X)
//
// Theorem T1' under test (universal, hand proof in proof.md):
//   |X_M| >= 5 and M != 2a^2  =>  D(X_M) < 2 W(X_M).
//   Exception M = 2a^2: D(X_M) = 2 W(X_M)  <=>  failure(X_{a^2}).
// Corollary (even side, point-set level):
//   failure(X_N) with N even  <=>  N = 4a^2 and failure(X_{a^2}).
//
// Verifies on finite ranges:
//   (A1) M != 2a^2  =>  D < 2W                     for all M <= MAXM, |X_M| >= 5
//   (A2) M = 2a^2:  D = 2W <=> failure(X_{a^2}), plus T-identity values
//   (A3) W(X_{2M}) = D(X_M) and D(X_{2M}) = 2 W(X_M)   (T-algebra identities)
//   (A4) N even and failure(X_N)  =>  N = 4a^2 and failure(X_{a^2})
//   (A5) record all full-set failures (point-set level census, new data)
//   (S)  case classification of a W-achiever per M + case-3 structural checks
//   (C)  coset finite support: T'(A), T'(B) (cosets of 2m^2, m odd) never fail
//   (X1)(X2) brute-force cross checks of the window algorithm
//   (X3) K2615 witness-window criterion cross-check on failures found
//   (X4) anchors (X_25, X_50, X_100, X_5, X_10)
//
// Usage: node squarem_even_fullset.js [MAXM] [MCOSET]
// Deterministic: no timestamps in output files.

"use strict";
const fs = require("fs");
const path = require("path");

const MAXM = parseInt(process.argv[2] || "50000", 10);
const MCOSET = parseInt(process.argv[3] || "5000", 10);
const OUTDIR = path.join(__dirname, "..", "outputs");
fs.mkdirSync(OUTDIR, { recursive: true });

// ---------- basic point machinery ----------

function circlePoints(M) {
  const pts = [];
  const r = Math.floor(Math.sqrt(M));
  for (let x = -r; x <= r; x++) {
    const y2 = M - x * x;
    if (y2 < 0) continue;
    const y = Math.round(Math.sqrt(y2));
    if (y >= 0 && y * y === y2) {
      pts.push([x, y]);
      if (y !== 0) pts.push([x, -y]);
    }
  }
  return pts;
}

function rangeOf(arr) {
  let mn = Infinity, mx = -Infinity;
  for (const v of arr) { if (v < mn) mn = v; if (v > mx) mx = v; }
  return mx - mn;
}

// brute force min span over 5-subsets; returns [span, achiever(5 pts)]
function bruteSpan(pts) {
  const n = pts.length;
  if (n < 5) return null;
  let best = Infinity, bestSet = null;
  const chosen = [];
  const combo = (start) => {
    if (chosen.length === 5) {
      const xs = [], ys = [];
      for (const i of chosen) { xs.push(pts[i][0]); ys.push(pts[i][1]); }
      const sp = Math.max(rangeOf(xs), rangeOf(ys));
      if (sp < best) { best = sp; bestSet = chosen.slice(); }
      return;
    }
    for (let i = start; i < n; i++) { chosen.push(i); combo(i + 1); chosen.pop(); }
  };
  combo(0);
  return [best, bestSet.map(i => pts[i])];
}

// window algorithm: W(X) = min s such that some s x s axis window holds >= 5 points.
// The optimal window is x-tight or y-tight, so enumerating point pairs as the two
// tight-edge definers is exhaustive. For a pair with axis-gap s, the candidate
// window has axis-range [lo,hi] (side s); it works iff among the points whose
// axis-coord lies in [lo,hi] there are 5 whose other-coord span is <= s.
function windowSpan(pts) {
  const n = pts.length;
  if (n < 5) return null;
  let best = Infinity, bestSet = null;
  const mkOrder = (axis) =>
    pts.map((p, i) => i).sort((a, b) => pts[a][axis] - pts[b][axis] || pts[a][1 - axis] - pts[b][1 - axis]);

  const pass = (order, axis) => {
    const other = 1 - axis;
    for (let ai = 0; ai < n; ai++) {
      for (let bi = ai + 1; bi < n; bi++) {
        const lo = pts[order[ai]][axis], hi = pts[order[bi]][axis];
        const s = hi - lo;
        if (s <= 0 || s >= best) continue;
        let a = ai, b = bi;
        while (a > 0 && pts[order[a - 1]][axis] >= lo) a--;
        while (b + 1 < n && pts[order[b + 1]][axis] <= hi) b++;
        const k = b - a + 1;
        if (k < 5) continue;
        const ys = new Array(k);
        for (let i = 0; i < k; i++) ys[i] = pts[order[a + i]][other];
        ys.sort((u, v) => u - v);
        for (let i = 0; i + 4 < k; i++) {
          if (ys[i + 4] - ys[i] <= s) {
            best = s;
            const ylo = ys[i], yhi = ys[i] + s;
            bestSet = [];
            for (let j = a; j <= b && bestSet.length < 5; j++) {
              const o = pts[order[j]][other];
              if (o >= ylo && o <= yhi) bestSet.push(pts[order[j]]);
            }
            break;
          }
        }
      }
    }
  };
  pass(mkOrder(0), 0);
  pass(mkOrder(1), 1);
  return best === Infinity ? null : [best, bestSet];
}

function minSpan(pts) {
  return pts.length <= 25 ? bruteSpan(pts) : windowSpan(pts);
}

function Wof(pts) { const r = minSpan(pts); return r ? r[0] : null; }
// D(X) = W of the T'-transformed set {(x+y, x-y)}
function Dof(pts) {
  const t = pts.map(([x, y]) => [x + y, x - y]);
  const r = minSpan(t);
  return r ? r[0] : null;
}

const isSquare = (M) => { const r = Math.round(Math.sqrt(M)); return r * r === M; };
const isTwiceSquare = (M) => (M % 2 === 0) && isSquare(M / 2);

// ---------- case classification ----------

function classifyAchiever(P) {
  const xs = P.map(p => p[0]), ys = P.map(p => p[1]);
  const rx = rangeOf(xs), ry = rangeOf(ys);
  const W = Math.max(rx, ry);
  const xmax = Math.max(...xs), xmin = Math.min(...xs);
  const ymax = Math.max(...ys), ymin = Math.min(...ys);
  if (rx !== ry) return { case: "case1", W, rx, ry };
  const has = (a, b) => P.some(p => p[0] === a && p[1] === b);
  const main = has(xmax, ymax) && has(xmin, ymin);
  const anti = has(xmax, ymin) && has(xmin, ymax);
  if (main) return { case: "case3-main", W, rx, ry, xmax, xmin, ymax, ymin };
  if (anti) return { case: "case3-anti", W, rx, ry, xmax, xmin, ymax, ymin };
  return { case: "case2", W, rx, ry };
}

function ndiagOf(Q) {
  const sp = Q.map(p => p[0] + p[1]), sm = Q.map(p => p[0] - p[1]);
  return Math.max(rangeOf(sp), rangeOf(sm));
}

// ---------- main sweep ----------

const t0 = Date.now();
const report = {
  maxm: MAXM, mcoset: MCOSET,
  setsWithPoints: 0, setsGE5: 0,
  violationsA1: [], violationsA2: [], violationsA3: [], violationsA4: [], violationsA6: [],
  failures: [],
  oddNonSquareFailures: [],
  caseStats: { case1: 0, case2: 0, "case3-main": 0, "case3-anti": 0 },
  case3Instances: [],
  anchors: {},
};

const cache = new Map();
function getX(M) {
  let v = cache.get(M);
  if (!v) { v = circlePoints(M); cache.set(M, v); }
  return v;
}
const WD = new Map();
function computeWD(M) {
  let v = WD.get(M);
  if (v) return v;
  const pts = getX(M);
  if (pts.length < 5) { v = [pts.length, null, null, false]; WD.set(M, v); return v; }
  const r = minSpan(pts);
  const w = r[0], d = Dof(pts);
  v = [pts.length, w, d, w === d];
  WD.set(M, v);
  return v;
}

for (let M = 1; M <= MAXM; M++) {
  const pts = getX(M);
  if (pts.length === 0) continue;
  report.setsWithPoints++;
  if (pts.length < 5) continue;
  report.setsGE5++;
  const [n, W, D, fail] = computeWD(M);

  // (A1) main theorem
  if (!isTwiceSquare(M)) {
    if (!(D < 2 * W)) report.violationsA1.push([M, n, W, D]);
  } else {
    // (A2) exception family
    const a = Math.round(Math.sqrt(M / 2));
    const [na, Wa, Da, faila] = computeWD(a * a);
    const eqHold = (D === 2 * W);
    if (eqHold !== faila) report.violationsA2.push(["equiv", M, a, W, D, Wa, Da, faila]);
    if (W !== Da || D !== 2 * Wa) report.violationsA2.push(["Tid", M, W, D, Wa, Da]);
  }

  // (A3) T-identities: X_{2M} = T'(X_M) as sets
  {
    const [n2, W2, D2] = computeWD(2 * M);
    if (W2 !== D || D2 !== 2 * W) report.violationsA3.push([M, n, W, D, W2, D2]);
  }

  // (A4) even failure characterization
  if (fail && M % 2 === 0) {
    if (!(M % 4 === 0 && isSquare(M / 4))) {
      report.violationsA4.push(["not-4a2", M, W, D]);
    } else {
      const a = Math.round(Math.sqrt(M / 4));
      const [, , , faila] = computeWD(a * a);
      if (!faila) report.violationsA4.push(["a2-not-failing", M, a]);
    }
  }

  // (A5) record failures
  if (fail) {
    report.failures.push([M, n, W, D, isSquare(M), M % 2 === 0]);
    if (!isSquare(M)) report.oddNonSquareFailures.push([M, n, W, D]);
  }

  // (A6) 4^k orbit structure: every failure = 4^k * odd failing base (K2616 r-alternation + corollary 1)
  {
    const failSet = new Set(report.failures.map(f => f[0]));
    for (const f of report.failures) {
      let M = f[0];
      while (M % 4 === 0) M /= 4;
      if (!(isSquare(M) && M % 2 === 1 && failSet.has(M))) report.violationsA6.push([f[0], M]);
    }
  }

  // (S) case classification + case-3 structural checks
  {
    const r = minSpan(pts);
    const P = r[1];
    const cls = classifyAchiever(P);
    report.caseStats[cls.case]++;
    if (cls.case === "case3-main" || cls.case === "case3-anti") {
      const main = cls.case === "case3-main";
      const rec = { M, n, W: cls.W, case: cls.case, xmin: cls.xmin, xmax: cls.xmax, ymin: cls.ymin, ymax: cls.ymax };
      if (main) {
        rec.derivedOk = (cls.ymax === -cls.xmin) && (cls.ymin === -cls.xmax);
      } else {
        rec.derivedOk = (cls.xmax === cls.ymax) && (cls.xmin === cls.ymin);
      }
      rec.pythagorean = cls.xmax * cls.xmax + cls.xmin * cls.xmin === M;
      const boxPts = pts.filter(p => p[0] >= cls.xmin && p[0] <= cls.xmax && p[1] >= cls.ymin && p[1] <= cls.ymax);
      rec.boxCount = boxPts.length;
      rec.boxCountEven = boxPts.length % 2 === 0;
      if (!isTwiceSquare(M) && boxPts.length % 2 !== 0) report.violationsA1.push(["parity", M, boxPts.length]);
      if (!rec.derivedOk) report.violationsA1.push(["derived", M, cls.case]);
      if (!rec.pythagorean) report.violationsA1.push(["pythag", M, cls.case, cls.xmax, cls.xmin]);
      const exclude = main ? [cls.xmin, cls.ymin] : [cls.xmin, cls.ymax];
      const qpts = boxPts.filter(p => !(p[0] === exclude[0] && p[1] === exclude[1]));
      if (qpts.length >= 5) {
        const Q = qpts.slice(0, 5);
        rec.qNdiag = ndiagOf(Q);
        rec.qBoundOk = rec.qNdiag <= 2 * cls.W - 2;
        if (!rec.qBoundOk) report.violationsA1.push(["Q-bound", M, rec.qNdiag, 2 * cls.W - 2]);
      } else {
        rec.qShort = qpts.length;
        if (!isTwiceSquare(M)) report.violationsA1.push(["Q-short", M, qpts.length]);
      }
      report.case3Instances.push(rec);
    }
  }
}

// ---------- anchors (X4) ----------

{
  const A = (name, M, expW, expD) => {
    const pts = getX(M);
    const w = Wof(pts), d = Dof(pts);
    const ok = (expW === null || w === expW) && (expD === null || d === expD);
    report.anchors[name] = { M, n: pts.length, W: w, D: d, expectedW: expW, expectedD: expD, ok };
  };
  A("X25-fails", 25, 8, 8);
  A("X50-exception", 50, 8, 16);   // M = 2*25: D = 2W exactly (X_25 fails)
  A("X100-fails", 100, 16, 16);   // 4*25 = 2*X_25: fails iff X_25 fails
  A("X5", 5, 4, 6);               // hand-recomputed anchor (D = 6 < 2W = 8)
  A("X10-fullset", 10, 6, 8);     // W(X_10) = D(X_5) = 6, D(X_10) = 2W(X_5) = 8
}

// ---------- (X3) K2615 witness-window criterion on failures ----------

function witnessCheck(M) {
  const pts = getX(M);
  const [n, W, D, fail] = computeWD(M);
  if (!fail) return { M, fail, witness: null };
  for (let i = 0; i < pts.length; i++) {
    for (let j = i + 1; j < pts.length; j++) {
      const p = pts[i], q = pts[j];
      let orient = null;
      if (p[1] === q[1] && Math.abs(p[0] - q[0]) === W) orient = "h";
      else if (p[0] === q[0] && Math.abs(p[1] - q[1]) === W) orient = "v";
      if (!orient) continue;
      const mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2;
      let c = 0;
      for (const r of pts) if (Math.abs(r[0] - mx) + Math.abs(r[1] - my) <= W / 2 + 1e-9) c++;
      if (c >= 5) return { M, fail, witness: { orient, count: c } };
    }
  }
  return { M, fail, witness: null };
}
report.witnessChecks = report.failures.slice(0, 300).map(f => witnessCheck(f[0]));
report.witnessAllOk = report.witnessChecks.every(w => w.fail === false || (w.witness && w.witness.count >= 5));

// ---------- (C) coset finite support: T'(A), T'(B) of 2m^2, m odd ----------
// Also records gap = D - W per coset (K2623 gap>=8 program, type-a side).
// Gap duality identity (universal, trivial from T'^2 = 2*id):
//   gap(T'(Y)) = D(T'(Y)) - W(T'(Y)) = 2W(Y) - D(Y) = W(Y) - gap(Y).
//   failure(T'(Y)) <=> D(Y) = 2W(Y)  (the point-set T1' analogue at coset level).

const cosetReport = {
  mcoset: MCOSET, cosetsChecked: 0, cosetFailures: [], case3Coset: [],
  boxCountHistogram: {}, gapConfigs: [], cosetGaps: [],
  gapStats: { count: 0, minGap: null, negGap: 0, zeroGap: 0, posGap: 0, histMod8: {} },
};
for (let m = 1; m <= MCOSET; m += 2) {
  const pts = getX(m * m);
  if (pts.length < 10) continue;
  const B = pts.filter(p => p[0] % 2 === 0 && p[1] % 2 !== 0);
  const A = pts.filter(p => p[0] % 2 !== 0 && p[1] % 2 === 0);
  for (const [name, C] of [["B", B], ["A", A]]) {
    if (C.length < 5) continue;
    const T = C.map(([x, y]) => [x + y, x - y]);
    const r = minSpan(T);
    const w = r[0], d = Dof(T);
    cosetReport.cosetsChecked++;
    const gap = d - w;
    cosetReport.cosetGaps.push([m, name, C.length, w, d, gap]);
    cosetReport.gapStats.count++;
    if (cosetReport.gapStats.minGap === null || gap < cosetReport.gapStats.minGap) cosetReport.gapStats.minGap = gap;
    if (gap < 0) cosetReport.gapStats.negGap++;
    else if (gap === 0) cosetReport.gapStats.zeroGap++;
    else cosetReport.gapStats.posGap++;
    const mk = String(((gap % 8) + 8) % 8);
    cosetReport.gapStats.histMod8[mk] = (cosetReport.gapStats.histMod8[mk] || 0) + 1;
    if (w === d) cosetReport.cosetFailures.push([m, name, C.length, w, d]);
    const cls = classifyAchiever(r[1]);
    if (cls.case === "case3-main" || cls.case === "case3-anti") {
      const boxPts = T.filter(p => p[0] >= cls.xmin && p[0] <= cls.xmax && p[1] >= cls.ymin && p[1] <= cls.ymax);
      const key = String(boxPts.length);
      cosetReport.boxCountHistogram[key] = (cosetReport.boxCountHistogram[key] || 0) + 1;
      cosetReport.case3Coset.push({ m, coset: name, W: cls.W, case: cls.case, boxCount: boxPts.length, gap });
      if (boxPts.length === 5) cosetReport.gapConfigs.push({ m, coset: name, W: cls.W, case: cls.case, gap });
    }
  }
}
// compact per-coset gap CSV (LF)
{
  let csv = "m,coset,size,W,D,gap\n";
  for (const [m, name, sz, w, d, gap] of cosetReport.cosetGaps) csv += `${m},${name},${sz},${w},${d},${gap}\n`;
  fs.writeFileSync(path.join(OUTDIR, "coset-gaps.csv"), csv);
}

// ---------- (X1)(X2) brute/window cross checks ----------

const xcheck = { bruteVsWindowCircles: 0, bruteVsWindowRandom: 0, mismatches: [] };
for (let M = 1; M <= 2000; M++) {
  const pts = getX(M);
  if (pts.length < 5 || pts.length > 30) continue;
  const b = bruteSpan(pts), w = windowSpan(pts);
  if (!b || !w) { xcheck.mismatches.push(["null", M]); continue; }
  if (b[0] !== w[0]) xcheck.mismatches.push([M, b[0], w[0]]);
  xcheck.bruteVsWindowCircles++;
}
let seed = 123456789;
const rnd = () => { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed; };
for (let t = 0; t < 300; t++) {
  const k = 6 + (rnd() % 9);
  const set = new Set();
  while (set.size < k) set.add(((rnd() % 61) - 30) + "," + ((rnd() % 61) - 30));
  const pts = [...set].map(s => s.split(",").map(Number));
  const b = bruteSpan(pts), w = windowSpan(pts);
  if (!b || !w || b[0] !== w[0]) { xcheck.mismatches.push(["rand", t, b && b[0], w && w[0]]); continue; }
  xcheck.bruteVsWindowRandom++;
}

// ---------- outputs ----------

const ok =
  report.violationsA1.length === 0 &&
  report.violationsA2.length === 0 &&
  report.violationsA3.length === 0 &&
  report.violationsA4.length === 0 &&
  report.violationsA6.length === 0 &&
  xcheck.mismatches.length === 0 &&
  cosetReport.cosetFailures.length === 0 &&
  report.witnessAllOk &&
  Object.values(report.anchors).every(a => a.ok);

const final = {
  ok,
  maxm: MAXM, mcoset: MCOSET,
  setsWithPoints: report.setsWithPoints, setsGE5: report.setsGE5,
  counts: {
    violationsA1: report.violationsA1.length,
    violationsA2: report.violationsA2.length,
    violationsA3: report.violationsA3.length,
    violationsA4: report.violationsA4.length,
    violationsA6: report.violationsA6.length,
    failures: report.failures.length,
    oddNonSquareFailures: report.oddNonSquareFailures.length,
  },
  caseStats: report.caseStats,
  case3InstanceCount: report.case3Instances.length,
  // Non-exception instances (M != 2a^2): full structural check (parity, Q-bound).
  case3NonExceptionCount: report.case3Instances.filter(r => !isTwiceSquare(r.M)).length,
  case3StructureAllOk: report.case3Instances.filter(r => !isTwiceSquare(r.M)).every(r =>
    r.derivedOk && r.pythagorean && r.boxCountEven !== false && r.qBoundOk !== false && !r.qShort),
  // Exception-family instances (M = 2a^2): parity is expected to break (swap fixed point),
  // so only the algebraic structure is checked; D = 2W iff X_{a^2} fails is verified by (A2).
  case3ExceptionCount: report.case3Instances.filter(r => isTwiceSquare(r.M)).length,
  case3ExceptionStructureAllOk: report.case3Instances.filter(r => isTwiceSquare(r.M)).every(r =>
    r.derivedOk && r.pythagorean),
  coset: {
    checked: cosetReport.cosetsChecked,
    failures: cosetReport.cosetFailures.length,
    case3CosetCount: cosetReport.case3Coset.length,
    boxCountHistogram: cosetReport.boxCountHistogram,
    gapConfigs: cosetReport.gapConfigs,
    gapStats: cosetReport.gapStats,
  },
  xcheck: { bruteVsWindowCircles: xcheck.bruteVsWindowCircles, bruteVsWindowRandom: xcheck.bruteVsWindowRandom, mismatches: xcheck.mismatches.length },
  anchors: report.anchors,
  witnessAllOk: report.witnessAllOk,
};

fs.writeFileSync(path.join(OUTDIR, "main-report.json"), JSON.stringify(final, null, 1) + "\n");
fs.writeFileSync(path.join(OUTDIR, "failures-fullset.json"), JSON.stringify(report.failures) + "\n");
fs.writeFileSync(path.join(OUTDIR, "odd-nonsquare-failures.json"), JSON.stringify(report.oddNonSquareFailures) + "\n");
fs.writeFileSync(path.join(OUTDIR, "case3-instances.json"), JSON.stringify(report.case3Instances, null, 1) + "\n");
fs.writeFileSync(path.join(OUTDIR, "coset-typea-report.json"), JSON.stringify(cosetReport, null, 1) + "\n");
fs.writeFileSync(path.join(OUTDIR, "witness-checks.json"), JSON.stringify(report.witnessChecks, null, 1) + "\n");

// exception family CSV (LF)
{
  let csv = "a,M,n,W,D,D_minus_2W,a2_fails,consistent\n";
  for (let a = 1; a * a * 2 <= MAXM; a++) {
    const M = 2 * a * a;
    const [n, W, D] = computeWD(M);
    if (n < 5) continue;
    const [, Wa, Da, faila] = computeWD(a * a);
    const eq = D === 2 * W;
    csv += `${a},${M},${n},${W},${D},${D - 2 * W},${faila ? 1 : 0},${eq === faila ? 1 : 0}\n`;
  }
  fs.writeFileSync(path.join(OUTDIR, "exception-family.csv"), csv);
}
// failures CSV (LF)
{
  let csv = "M,n,W,D,is_square,is_even\n";
  for (const f of report.failures) csv += `${f[0]},${f[1]},${f[2]},${f[3]},${f[4] ? 1 : 0},${f[5] ? 1 : 0}\n`;
  fs.writeFileSync(path.join(OUTDIR, "failures-fullset.csv"), csv);
}

console.log(JSON.stringify(final, null, 1));
console.log("elapsedMs:", Date.now() - t0);
