#!/usr/bin/env node
// dscale.js - machine verification of D-SCALING (q0 = 4):
//   M = c^2 * M' with c odd (inert square part). Every rep of M is c times a rep
//   of M'. Class correspondence: M-class at w0x  <->  M'-class at w0x', where
//   kx' = cinv * kx (mod 4), cinv = c^{-1} mod 4; points map as
//   (x, y) = (c*x' + delta, c*y') with delta = (w0x - c*w0x')/4 (integer).
//   Consequences checked: k preserved; X, T scale by c; D = c * D'.
// Deterministic: pure integer arithmetic, fixed iteration order.
const cases = [];
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }
function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }

// rep structures (same as K3395 kit k3gap8.js / d6sharp.js)
function repsOf(type, p, q, m, n, r, s) {
  const pib = [m, -n], rhob = [r, -s], rho = [r, s];
  if (type === "pq2") return [gmul(pib, gmul(rhob, rhob)), [q * m, -q * n], gmul(pib, gmul(rho, rho))];
  if (type === "p2q") { const pi2 = gmul(pib, pib); return [gmul(pi2, rhob), [p * r, -p * s], gmul(pi2, rho)]; }
  if (type === "p5") { const b2 = gmul(pib, pib), b3 = gmul(b2, pib), b4 = gmul(b2, b2), b5 = gmul(b4, pib); return [b5, [p * b3[0], p * b3[1]], [p * p * m, -p * p * n]]; }
  if (type === "p6") { const b2 = gmul(pib, pib), b4 = gmul(b2, b2), b6 = gmul(b4, b2); return [b6, [p * b4[0], p * b4[1]], [p * p * b2[0], p * p * b2[1]]]; }
  throw new Error("type");
}
const testM = [
  { type: "pq2", p: 41, q: 13, m: 5, n: 4, r: 3, s: 2 },   // kernel D=11 witness (K3407)
  { type: "pq2", p: 17, q: 5, m: 4, n: 1, r: 2, s: 1 },    // endpoint D=4 (M=425)
  { type: "p2q", p: 5, q: 17, m: 2, n: 1, r: 4, s: 1 },    // endpoint D=4 mirror structure
  { type: "pq2", p: 97, q: 5, m: 9, n: 4, r: 2, s: 1 },    // endpoint D=11 (M=2425)
  { type: "pq2", p: 73, q: 5, m: 8, n: 3, r: 2, s: 1 },    // endpoint D=10 (M=1825)
  { type: "pq2", p: 257, q: 5, m: 16, n: 1, r: 2, s: 1 },  // endpoint D=10 (M=6425)
  { type: "p5", p: 5, q: 0, m: 1, n: 2, r: 0, s: 0 },       // k=0 edge (M=3125)
  { type: "p6", p: 5, q: 0, m: 1, n: 2, r: 0, s: 0 },       // k=3 (M=15625)
];
const cs = [3, 5, 7, 9, 11, 13, 15, 21, 25];

function classPointsFromReps(reps, q0, w0x) {
  const kx = ((q0 - w0x) % q0 + q0) % q0;
  const seen = new Set(), pts = [];
  for (let f = 0; f < reps.length; f++) for (const base of [reps[f], [reps[f][0], -reps[f][1]]]) {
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
  pts.sort((a, b) => a.x - b.x || a.y - b.y);
  return pts;
}
function analyze(pts) {
  if (pts.length !== 3) return null;
  const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const bb = pts.map(p => p.x + p.y), aa = pts.map(p => p.x - p.y);
  const D = 2 * Math.max(X, T) - (Math.max(...bb) - Math.min(...aa));
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  return { X, T, D, Dx: X - (xs[pi] - xs[qi]), Dy: T - (ys[pi] + ys[qi]), z: aa[pi] - bb[qi] };
}

const res = { checks: 0, fails: [], k3: 0, examples: [] };
for (const t of testM) {
  const repsP = repsOf(t.type, t.p, t.q, t.m, t.n, t.r, t.s);
  const MP = t.type === "pq2" ? t.p * t.q * t.q : t.type === "p2q" ? t.p * t.p * t.q : t.type === "p5" ? Math.pow(t.p, 5) : Math.pow(t.p, 6);
  for (const c of cs) {
    const M = c * c * MP;
    const repsC = repsP.map(z => [c * z[0], c * z[1]]);
    const cinv = (c % 4 === 1) ? 1 : 3;
    for (const w0x of [1, 3]) {
      const kx = (4 - w0x) % 4;
      const kx2 = (cinv * kx) % 4;
      const w0x2 = (4 - kx2) % 4;
      const ptsM = classPointsFromReps(repsC, 4, w0x);   // class of M
      const ptsP = classPointsFromReps(repsP, 4, w0x2);  // class of M'
      res.checks++;
      // norm check on M points
      for (const pt of ptsM) if (pt.A * pt.A + pt.S * pt.S !== M) res.fails.push("NORM " + t.type + " c=" + c + " w0x=" + w0x);
      // k preserved
      if (ptsM.length !== ptsP.length) res.fails.push("K " + t.type + " p=" + t.p + " c=" + c + " w0x=" + w0x + " kM=" + ptsM.length + " kP=" + ptsP.length);
      // point map (x,y) = (c*x' + delta, c*y')
      const delta = (w0x - c * w0x2) / 4;
      if (!Number.isInteger(delta)) res.fails.push("DELTA " + t.type + " c=" + c + " w0x=" + w0x);
      for (let i = 0; i < Math.min(ptsM.length, ptsP.length); i++) {
        if (ptsM[i].x !== c * ptsP[i].x + delta || ptsM[i].y !== c * ptsP[i].y) {
          res.fails.push("MAP " + t.type + " c=" + c + " w0x=" + w0x + " i=" + i);
        }
      }
      // D scaling (k=3 only)
      if (ptsM.length === 3 && ptsP.length === 3) {
        res.k3++;
        const aM = analyze(ptsM), aP = analyze(ptsP);
        if (aM.D !== c * aP.D) res.fails.push("D " + t.type + " p=" + t.p + " c=" + c + " w0x=" + w0x + " D=" + aM.D + " cD'=" + c * aP.D);
        if (aM.X !== c * aP.X || aM.T !== c * aP.T) res.fails.push("XT " + t.type + " c=" + c + " w0x=" + w0x);
        // record one example per (t, c=3)
        if (c === 3 && w0x === 1) res.examples.push({ type: t.type, p: t.p, q: t.q, MP, M, D: aM.D, DP: aP.D, pts: ptsM.map(p => [p.x, p.y]) });
      }
    }
  }
}
res.verdict = res.fails.length === 0 ? "ALL PASS: " + res.checks + " class-pair checks (" + res.k3 + " k=3 D-scaling checks), D = c*D' confirmed" : "FAIL: " + res.fails.length;
console.log(JSON.stringify(res, null, 1));
