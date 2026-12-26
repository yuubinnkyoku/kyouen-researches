#!/usr/bin/env node
// p56gap16.js - machine verification for K3405 P56-16-DEATH + DX4-IMPOSSIBLE + KERNEL-Q4-D6
// (no p^5 / p^6 class at q0 = 4 carries a gap-16 A-pair, any k; hence with
//  K3398 + K3402, D_x = 4 never occurs for k = 3 at q0 = 4, and the q0 = 4
//  kernel side has D >= 6)
//
// Modes:
//   eq56 : verify the 12 gap-16 pair equations of p^5 / p^6
//          (reps w0 = pi_bar^5, w1 = p*pi_bar^3, w2 = p^2*pi_bar resp.
//           w0 = pi_bar^6, w1 = p*pi_bar^4, w2 = p^2*pi_bar^2; class points
//           at q0 = 4 have A = +-Re only, since S = |Re| is odd and fails
//           the S = 0 mod 4 filter; same-pair gap-16 needs |2Re| = 16,
//          dead on odd Re), each |e| = 16 solved exhaustively over
//          m odd, n even in the box. Expected: the ONLY solutions are
//          p5 pair (0,2) diff at (m,n) in {(+-1, +-2)} (p = 5); everything
//          else empty. Also verify the claimed factorizations on a grid.
//   cls56: class-level brute check: p prime 1 mod 4, p <= PMAX, M = p^5 and
//          p^6, q0 = 4, both w0x: count gap-16 A-pairs among class points
//          (any k). Expected: 0. Also tally Dx = 4 among k = 3 classes
//          (DX4-IMPOSSIBLE direct check on p^5/p^6). Expected: 0.
//   dx4q4: DX4-IMPOSSIBLE direct check over all three all-split M types:
//          M = p^5, p^6 (p <= PMAX) and M = p*q^2 (p, q prime 1 mod 4,
//          |m|,|n|,|r|,|s| <= B): tally Dx = 4 among k = 3 classes at
//          q0 = 4. Expected: 0 everywhere (family already 0 by K3398).
//
// Deterministic: pure integer arithmetic, fixed iteration order.

const mode = process.argv[2] || "eq56";
const ARG1 = parseInt(process.argv[3] || "33", 10);
const ARG2 = parseInt(process.argv[4] || "24", 10);

function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function gconj(z) { return [z[0], -z[1]]; }
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }

function formReps(kind, m, n) {
  const pib = [m, -n];
  const p = m * m + n * n;
  if (kind === "p5") {
    const b2 = gmul(pib, pib), b3 = gmul(b2, pib), b5 = gmul(b3, b2);
    return [b5, gmul([p, 0], b3), gmul([p * p, 0], pib)];
  }
  const b2 = gmul(pib, pib), b4 = gmul(b2, b2), b6 = gmul(b4, b2);
  return [b6, gmul([p, 0], b4), gmul([p * p, 0], b2)];
}

// claimed factorizations of the 6 pair equations per kind (Re-combos)
function equations(kind) {
  const A4 = (m, n) => m ** 4 - 6 * m * m * n * n + n ** 4;
  const A5 = (m, n) => m ** 5 - 10 * m ** 3 * n * n + 5 * m * n ** 4;
  if (kind === "p5") return {
    "01-": (m, n) => -8 * m * n * n * (m * m - n * n),
    "01+": (m, n) => 2 * m * A4(m, n),
    "02-": (m, n) => -4 * m * n * n * (3 * m * m - n * n),
    "02+": (m, n) => 2 * m * (m * m - n * n) * (m * m - 3 * n * n),
    "12-": (m, n) => -4 * (m * m + n * n) * m * n * n,
    "12+": (m, n) => 2 * (m * m + n * n) * m * (m * m - n * n),
  };
  return {
    "01-": (m, n) => -2 * n * n * (5 * m ** 4 - 10 * m * m * n * n + n ** 4),
    "01+": (m, n) => 2 * m * A5(m, n),
    "02-": (m, n) => -16 * m * m * n * n * (m * m - n * n),
    "02+": (m, n) => 2 * (m * m - n * n) * A4(m, n),
    "12-": (m, n) => 2 * (m * m + n * n) * n * n * (n * n - 3 * m * m),
    "12+": (m, n) => 2 * m * m * (m * m + n * n) * (m * m - 3 * n * n),
  };
}

function eq56Scan() {
  const B = ARG1;
  const out = { mode: "eq56", B: B, cfMismatch: 0, solutions: {} };
  for (const kind of ["p5", "p6"]) {
    const eqs = equations(kind);
    out.solutions[kind] = {};
    for (const name of Object.keys(eqs)) {
      out.solutions[kind][name] = [];
    }
    for (let m = -B; m <= B; m++) {
      if (m % 2 === 0) continue;
      for (let n = -B; n <= B; n++) {
        if (n % 2 !== 0) continue;
        const reps = formReps(kind, m, n);
        const Re = reps.map((w) => w[0]);
        // cf identity check (direct vs claimed factorization)
        const pairs = [[0, 1], [0, 2], [1, 2]];
        for (let pi = 0; pi < 3; pi++) {
          const [i, j] = pairs[pi];
          const directM = Re[i] - Re[j], directP = Re[i] + Re[j];
          const nm = `${i}${j}`;
          const cfM = eqs[`${nm}-`](m, n), cfP = eqs[`${nm}+`](m, n);
          if (directM !== cfM || directP !== cfP) out.cfMismatch++;
        }
        // solve |e| = 16
        for (const [name, f] of Object.entries(eqs)) {
          if (Math.abs(f(m, n)) === 16) out.solutions[kind][name].push([m, n]);
        }
        // all-Re-odd check (same-pair death)
        for (const r of Re) if (r % 2 === 0) out.cfMismatch++;
      }
    }
  }
  // expected: only p5 "02-" with (m,n) in {(+-1, +-2)}
  const expect = [["p5", "02-", [[1, 2], [1, -2], [-1, 2], [-1, -2]]]];
  let ok = true;
  const sortSols = (arr) => arr.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (const [kind, name, sols] of expect) {
    if (JSON.stringify(sortSols(out.solutions[kind][name])) !== JSON.stringify(sortSols(sols))) ok = false;
  }
  for (const kind of ["p5", "p6"]) for (const name of Object.keys(out.solutions[kind])) {
    const isExpected = expect.some(([k, nm]) => k === kind && nm === name);
    if (!isExpected && out.solutions[kind][name].length > 0) ok = false;
  }
  out.verdict = ok && out.cfMismatch === 0
    ? "PASS: cf identities exact; only p5 02- has solutions (m,n) = (+-1,+-2) (p=5); all Re odd"
    : "FAIL";
  return out;
}

function classPointsFromReps(reps, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (let f = 0; f < reps.length; f++) for (const base of [reps[f], gconj(reps[f])]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % q0 === 0 && ((A % q0) + q0) % q0 === kx) {
        const key = A + "," + S;
        if (!seen.has(key)) { seen.add(key); pts.push({ x: (A + w0x) / q0, y: S / q0, A, S }); }
      }
      z = [-z[1], z[0]];
    }
  }
  pts.sort((a, b) => a.x - b.x);
  return pts;
}
function analyze(pts) {
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  const X = Math.max(...xs) - Math.min(...xs);
  const bb = pts.map((p) => p.x + p.y), aa = pts.map((p) => p.x - p.y);
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { Dx: X - (xs[pi] - xs[qi]) };
}
function gap16Count(pts) {
  let g = 0;
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++)
    if (Math.abs(pts[i].A - pts[j].A) === 16) g++;
  return g;
}

function cls56Scan() {
  const PMAX = ARG1;
  const res = { mode: "cls56", PMAX, classes: 0, k3: 0, gap16: 0, dx4k3: 0, m3125pts: null, violations: [] };
  for (let a = 1; a * a <= PMAX; a++) {
    for (let b = 1; a * a + b * b <= PMAX; b++) {
      const p = a * a + b * b;
      if (!isPrime(p) || p % 4 !== 1) continue;
      // normalize m odd, n even
      const m = (a % 2 === 1) ? a : b, n = (a % 2 === 1) ? b : a;
      if (m % 2 !== 1 || n % 2 !== 0) continue;
      for (const kind of ["p5", "p6"]) {
        const reps = formReps(kind, m, n);
        for (const w0x of [1, 3]) {
          const pts = classPointsFromReps(reps, 4, w0x);
          if (pts.length === 0) continue;
          res.classes++;
          if (p === 5) { res.m3125pts = res.m3125pts || {}; res.m3125pts[kind + "-" + w0x] = pts.length; }
          const g = gap16Count(pts);
          if (g > 0) { res.gap16 += g; if (res.violations.length < 10) res.violations.push({ kind, p, m, n, w0x, g }); }
          if (pts.length === 3) { res.k3++; if (analyze(pts).Dx === 4) res.dx4k3++; }
        }
      }
    }
  }
  res.verdict = res.gap16 === 0 && res.dx4k3 === 0
    ? "PASS: 0 gap-16 pairs and 0 Dx=4 (k=3) over p^5/p^6 classes, p <= " + PMAX
    : "FAIL";
  return res;
}

function dx4q4Scan() {
  const PMAX = ARG1, B = ARG2;
  const res = { mode: "dx4q4", PMAX, B, p56classes: 0, pq2classes: 0, k3: 0, dx4: 0, violations: [] };
  const tally = (pts) => {
    if (pts.length === 0) return null;
    if (pts.length === 3) { res.k3++; const dx = analyze(pts).Dx; if (dx === 4) { res.dx4++; return true; } }
    return false;
  };
  // p^5 / p^6
  for (let a = 1; a * a <= PMAX; a++) for (let b = 1; a * a + b * b <= PMAX; b++) {
    const p = a * a + b * b;
    if (!isPrime(p) || p % 4 !== 1) continue;
    const m = (a % 2 === 1) ? a : b, n = (a % 2 === 1) ? b : a;
    if (m % 2 !== 1) continue;
    for (const kind of ["p5", "p6"]) {
      const reps = formReps(kind, m, n);
      for (const w0x of [1, 3]) {
        const pts = classPointsFromReps(reps, 4, w0x);
        if (pts.length === 0) continue;
        res.p56classes++;
        if (tally(pts) && res.violations.length < 10) res.violations.push({ kind, p, m, n, w0x });
      }
    }
  }
  // p*q^2
  for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
    const p = m * m + n * n;
    if (p < 5 || !isPrime(p) || p % 4 !== 1) continue;
    for (let r = -B; r <= B; r++) for (let s = -B; s <= B; s++) {
      const q = r * r + s * s;
      if (q < 5 || !isPrime(q) || q % 4 !== 1 || q === p) continue;
      const reps = [gmul([m, -n], gmul([r, -s], [r, -s])), gmul([q, 0], [m, -n]), gmul([m, -n], gmul([r, s], [r, s]))];
      for (const w0x of [1, 3]) {
        const pts = classPointsFromReps(reps, 4, w0x);
        if (pts.length === 0) continue;
        res.pq2classes++;
        if (tally(pts) && res.violations.length < 10) res.violations.push({ type: "pq2", m, n, r, s, w0x });
      }
    }
  }
  res.verdict = res.dx4 === 0
    ? "PASS: 0 Dx=4 among k=3 classes over p^5 (p<=" + PMAX + "), p^6, and p*q^2 (B=" + B + ")"
    : "FAIL";
  return res;
}

let out;
if (mode === "eq56") out = eq56Scan();
else if (mode === "cls56") out = cls56Scan();
else if (mode === "dx4q4") out = dx4q4Scan();
else { console.error("unknown mode"); process.exit(1); }
console.log(JSON.stringify(out, null, 1));
