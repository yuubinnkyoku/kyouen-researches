#!/usr/bin/env node
// pq2gap16.js - machine verification for K3402 PQ2-16-DEATH
// (no k=3 class of M = p*q^2 in the m-odd frame carries a gap-16 A-pair)
//
// Modes:
//   eq16  : algebraic scan of the 6 gap-16 pair equations
//           e1 = Re(w_A) - Re(w_B) = -2s(ms+nr)
//           e2 = Re(w_A) + Re(w_B) =  2r(mr-ns)
//           e3 = Re(w_B) - Re(w_C) =  2s(ms-nr)
//           e4 = Re(w_B) + Re(w_C) =  2r(mr+ns)
//           e5 = Re(w_A) - Re(w_C) = -4rsn
//           e6 = Re(w_A) + Re(w_C) =  2m(r^2-s^2)
//           over m odd, n even, r,s of opposite parity (the m-odd frame of
//           PQ2-FORM). Assertion: EVERY solution of |e_i| = 16 has
//           n = 2 (mod 4). Since FAM-PARITY (K3395) gives k = 3 => 4 | n,
//           no k=3 class carries a gap-16 pair between different reps.
//           Same-rep pairs need |2 Re(w_f)| = 16, dead since Re(w_f) is odd.
//   cls16 : class-level brute check: scan M = p*q^2 classes (p, q prime
//           1 mod 4, q != p, |m|,|n|,|r|,|s| <= B, both w0x), count gap-16
//           A-pairs (|A_i - A_j| = 16 between class points of the class).
//           Assertion: 0 gap-16 pairs among k=3 classes; every gap-16 pair
//           among k<=2 classes has n = 2 (mod 4) in its (m,n) frame
//           (after m-odd normalization).
//
// Deterministic: pure integer arithmetic, fixed iteration order.

const mode = process.argv[2] || "eq16";
const B = parseInt(process.argv[3] || "64", 10);

function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function gconj(z) { return [z[0], -z[1]]; }
function isPrime(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }

// reps of the pq2 m-odd frame (same as k3gap8.js formReps('pq2'))
function formReps(m, n, r, s) {
  const pib = [m, -n], rhob = [r, -s], rho = [r, s];
  const q = r * r + s * s;
  return [gmul(pib, gmul(rhob, rhob)), gmul([q, 0], pib), gmul(pib, gmul(rho, rho))];
}

function eq16Scan() {
  let solutions = 0, badNMod4 = 0, sameRepCheck = 0;
  const byEq = {}, nMod4 = {};
  for (let m = -B; m <= B; m++) {
    if (m % 2 === 0) continue;
    for (let n = -B; n <= B; n++) {
      if (n % 2 !== 0) continue;
      for (let r = -B; r <= B; r++) for (let s = -B; s <= B; s++) {
        if (((r % 2) + 2) % 2 === ((s % 2) + 2) % 2) continue; // opposite parity
        const q = r * r + s * s;
        if (q < 2) continue;
        const reps = formReps(m, n, r, s);
        const Re = reps.map((w) => w[0]);
        // all Re odd in the m-odd frame (same-rep gap-16 death)
        for (let f = 0; f < 3; f++) if (Re[f] % 2 === 0) sameRepCheck++;
        const eqs = {
          e1: Re[0] - Re[1], e2: Re[0] + Re[1],
          e3: Re[1] - Re[2], e4: Re[1] + Re[2],
          e5: Re[0] - Re[2], e6: Re[0] + Re[2],
        };
        for (const [name, v] of Object.entries(eqs)) {
          if (Math.abs(v) === 16) {
            solutions++;
            byEq[name] = (byEq[name] || 0) + 1;
            const nm = ((n % 4) + 4) % 4;
            nMod4[nm] = (nMod4[nm] || 0) + 1;
            if (nm === 0) badNMod4++;
          }
        }
      }
    }
  }
  return { mode: "eq16", B, solutions, byEq, nMod4Tally: nMod4,
    solutionsWithN0Mod4: badNMod4, nonOddReCount: sameRepCheck,
    verdict: badNMod4 === 0 && sameRepCheck === 0
      ? "PASS: every |e_i|=16 solution has n = 2 mod 4; all Re odd"
      : "FAIL" };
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
        if (!seen.has(key)) { seen.add(key); pts.push({ A, S, src: [f] }); }
        else { const ex = pts.find((p) => p.A === A && p.S === S); if (ex && !ex.src.includes(f)) ex.src.push(f); }
      }
      z = [-z[1], z[0]];
    }
  }
  return pts;
}

function cls16Scan() {
  const res = { mode: "cls16", B, classes: 0, k3total: 0, k3: 0, k3gap16: 0, kLe2gap16: 0,
    k3violations: [], kLe2nMod4: {}, kLe2n0mod4: 0 };
  for (let m = -B; m <= B; m++) for (let n = -B; n <= B; n++) {
    const p = m * m + n * n;
    if (p < 5 || !isPrime(p) || p % 4 !== 1) continue;
    for (let r = -B; r <= B; r++) for (let s = -B; s <= B; s++) {
      const q = r * r + s * s;
      if (q < 5 || !isPrime(q) || q % 4 !== 1 || q === p) continue;
      const reps = formReps(m, n, r, s);
      for (const w0x of [1, 3]) {
        const pts = classPointsFromReps(reps, 4, w0x);
        if (pts.length === 0) continue;
        res.classes++;
        if (pts.length === 3) res.k3total++;
        let g16 = 0;
        for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++)
          if (Math.abs(pts[i].A - pts[j].A) === 16) g16++;
        if (g16 === 0) continue;
        if (pts.length === 3) {
          res.k3++; res.k3gap16++;
          if (res.k3violations.length < 20) res.k3violations.push({ m, n, r, s, w0x, g16 });
        } else {
          res.kLe2gap16++;
          // m-odd normalization of the frame (class symmetry (m,n)->(n,m))
          const mm = (m % 2 === 0) ? n : m, nn = (m % 2 === 0) ? m : n;
          const nm = ((nn % 4) + 4) % 4;
          res.kLe2nMod4[nm] = (res.kLe2nMod4[nm] || 0) + 1;
          if (nm === 0) res.kLe2n0mod4++;
        }
      }
    }
  }
  res.verdict = res.k3gap16 === 0
    ? "PASS: 0 gap-16 pairs among k=3 classes (|m|,|n|,|r|,|s| <= " + B + ")"
    : "FAIL";
  return res;
}

let out;
if (mode === "eq16") out = eq16Scan();
else if (mode === "cls16") out = cls16Scan();
else { console.error("unknown mode"); process.exit(1); }
console.log(JSON.stringify(out, null, 1));
