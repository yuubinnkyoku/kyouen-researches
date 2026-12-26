#!/usr/bin/env node
// dx4hist.js - machine verification for K3398 DX4-NOGAP2
// (q0=4, k=3, D_x=4  =>  min x-gap = 4, i.e. no gap-2 x-pair / no gap-8 A-pair)
//
// Modes:
//   hist : family scan (K3395 FAM-KILL closed forms, t odd <= TMAX, |n| <= NMAX,
//          n = 0 mod 4, k = 3): tally the D_x histogram; expect dx4 = 0.
//   gaps : exhaustive check of the D_x = 4 gap-case analysis over even gap pairs
//          (a <= b, both even, 2 <= a <= b <= GMAX) and the 7 EQ-CONF candidate
//          differences x_p - x_q in {X, a, b, 0, -a, -b, -X}: collect every
//          (a, b) with a solution; expect exactly min-gap in {2,4} with
//          gap-2 cases only (a,4)|(2,2) and gap-4 cases (4,b).
//   famdx4 : same family scan restricted to asserting dx4 == 0 (exit 1 on hit).
//
// Deterministic: pure integer arithmetic, fixed iteration order, no randomness.

const mode = process.argv[2] || "hist";
const TMAX = parseInt(process.argv[3] || "301", 10);
const NMAX = parseInt(process.argv[4] || "6000", 10);
const GMAX = parseInt(process.argv[5] || "60", 10);

// K3395 FAM-KILL closed-form class points (normalized frame 2m - tn = 2,
// rho = t + 2i, eps = +1; eps = -1 is the x-mirror with identical shape stats).
function closedPoints(t, n) {
  const q = t * t + 4;
  const A_A = (t * n * (t * t - 12) + 2 * (t * t - 4)) / 2;
  const A_B = (t * t * t * n + 2 * t * t + 4 * t * n + 8) / 2;
  const A_C = (t * n * (t * t + 4) + 2 * (t * t - 4)) / 2;
  const S_A = Math.abs(n * (4 - 3 * t * t) - 4 * t);
  const S_B = q * Math.abs(n);
  const S_C = Math.abs(q * n + 4 * t);
  return { A: [A_A, S_A], B: [A_B, S_B], C: [A_C, S_C] };
}

function analyzePts(pts) {
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const bb = pts.map((p) => p.x + p.y), aa = pts.map((p) => p.x - p.y);
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]) };
}

function familyScan() {
  let k3 = 0, dx4 = 0;
  const hist = {};
  for (let t = 1; t <= TMAX; t += 2) {
    for (let n = -NMAX; n <= NMAX; n += 4) {
      if (n === 0) continue;
      const P = closedPoints(t, n);
      const k = (P.A[1] > 0 ? 1 : 0) + 1 + (P.C[1] > 0 ? 1 : 0);
      if (k !== 3) continue;
      k3++;
      const pts = [P.A, P.B, P.C].map(([A, S]) => ({ x: (A + 1) / 4, y: S / 4 }));
      const sh = analyzePts(pts);
      const key = sh.Dx <= 10 ? String(sh.Dx) : ">10";
      hist[key] = (hist[key] || 0) + 1;
      if (sh.Dx === 4) dx4++;
    }
  }
  return { mode: "hist", tmax: TMAX, nmax: NMAX, k3Classes: k3, dx4Count: dx4, dxHistogram: hist };
}

function gapCaseScan() {
  const solutions = [];
  for (let a = 2; a <= GMAX; a += 2) {
    for (let b = a; b <= GMAX; b += 2) {
      const X = a + b;
      for (const d of [X, a, b, 0, -a, -b, -X]) {
        if (X - d === 4) { solutions.push({ a, b, diff: d }); break; }
      }
    }
  }
  // classify: gap-2-pair cases (a = 2) must be exactly (2,4) and (2,2);
  // all other solutions must have min gap = 4 (a = 4).
  const gap2 = solutions.filter((s) => s.a === 2);
  const gap4 = solutions.filter((s) => s.a !== 2);
  const gap2ok = gap2.length === 2 && gap2.every((s) => (s.a === 2 && s.b === 4) || (s.a === 2 && s.b === 2));
  const gap4ok = gap4.length > 0 && gap4.every((s) => s.a === 4);
  return {
    mode: "gaps", gmax: GMAX, solutionCount: solutions.length,
    gap2PairCases: gap2, gap4CasesBvalues: gap4.map((s) => s.b),
    allSolutionsHaveMinGap2or4: solutions.every((s) => s.a === 2 || s.a === 4),
    gap2CasesExactly24and22: gap2ok, gap4CasesAllAeq4: gap4ok,
  };
}

let out;
if (mode === "hist" || mode === "famdx4") {
  out = familyScan();
  if (mode === "famdx4" && out.dx4Count !== 0) { console.error("FAIL: dx4 > 0"); process.exit(1); }
} else if (mode === "gaps") {
  out = gapCaseScan();
} else { console.error("unknown mode"); process.exit(1); }
console.log(JSON.stringify(out, null, 1));
