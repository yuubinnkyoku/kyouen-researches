'use strict';
// witabove.js — WITNESS-ABOVE: every rung-witness value 2*M_r = 2*N^k(|cos 2rθ|+|sin 2rθ|)
// (r = 1..k) is strictly ABOVE box_q0 in both K2685 windows, for all k >= 3.
//   ep-: θ ∈ (π/(4k−3), π/(4k−4)),  box_q0 = N^k[(cos 2θ + sin 2θ) + (cos 2kθ + sin 2kθ)] = g2 + g_{2k}
//   ep+: θ ∈ (π/(4k−4), π/(4k−5)),  box_q0 = N^k[(sin 2kθ − cos 2kθ) + (cos 2kθ + sin 2kθ)] = 2 N^k sin 2kθ
// Modes (all run by default):
//   sweep      — exact BigInt atom comparison over reduced rational spots B<=20 in both windows, k=3..25
//   grid       — float check of the real-number claim on dense open-interval theta grids, k=3..60
//   proofcheck — numeric confirmation of each hand-proof step (I1..I4, G-concavity, psi monotonicity)
// Output: outputs/witabove-results.json (deterministic: no timestamps).
const fs = require('fs');

function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const m = new Map();
  for (let r = 1; r <= K; r++) {
    let x = 1n, y = 0n;
    const za = BigInt(A), zb = BigInt(B);
    for (let i = 0; i < 2 * r; i++) { const nx = x * za - y * zb, ny = x * zb + y * za; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    m.set('f' + (2 * r), np * (y - x));
    m.set('g' + (2 * r), np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  m.set('1', nk);
  return m;
}
// witness values in exact BigInt, with window sign pattern (K2736 Cor.1) — but the check itself
// uses the ABS form 2*(|cos|+|sin|) semantics via the achieved single-atom form per rung:
// ep-: r<=k-1 -> +2g_{2r}, r=k -> +2f_{2k}; ep+: r<=k-2 -> +2g_{2r}, r=k-1,k -> +2f_{2r}.
function witnessValues(K, at, win) {
  const out = [];
  for (let r = 1; r <= K; r++) {
    let v, nm;
    if (win === 'epm') {
      if (r <= K - 1) { v = 2n * at.get('g' + (2 * r)); nm = '+2g' + (2 * r); }
      else { v = 2n * at.get('f' + (2 * K)); nm = '+2f' + (2 * K); }
    } else {
      if (r <= K - 2) { v = 2n * at.get('g' + (2 * r)); nm = '+2g' + (2 * r); }
      else { v = 2n * at.get('f' + (2 * r)); nm = '+2f' + (2 * r); }
    }
    out.push({ r, nm, v });
  }
  return out;
}
function boxq0(K, at, win) {
  return win === 'epm'
    ? at.get('g2') + at.get('g' + (2 * K))
    : at.get('f' + (2 * K)) + at.get('g' + (2 * K));
}
function windowBounds(k) {
  return {
    epm: [Math.PI / (4 * k - 3), Math.PI / (4 * k - 4)],
    epp: [Math.PI / (4 * k - 4), Math.PI / (4 * k - 5)],
  };
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function sweep(KMIN, KMAX, BMAX) {
  const perK = [];
  let allOK = true, totalSpots = 0, totalWitnessChecks = 0;
  for (let k = KMIN; k <= KMAX; k++) {
    const wb = windowBounds(k);
    for (const win of ['epm', 'epp']) {
      const [lo, hi] = wb[win];
      const tlo = 1 / Math.tan(hi), thi = 1 / Math.tan(lo); // t = cot θ decreasing
      const spots = [];
      const margin = 1e-9 * (thi - tlo);
      for (let B = 1; B <= BMAX; B++) {
        let Alo = Math.ceil(B * (tlo + margin)), Ahi = Math.floor(B * (thi - margin));
        for (let A = Alo; A <= Ahi; A++) {
          if (gcd(A, B) !== 1) continue;
          spots.push([A, B]);
        }
      }
      let bad = 0, minMarginRatio = Infinity, worstSpot = null;
      for (const [A, B] of spots) {
        const at = atoms(k, A, B);
        const q0 = boxq0(k, at, win);
        for (const w of witnessValues(k, at, win)) {
          totalWitnessChecks++;
          if (!(w.v > q0)) { bad++; allOK = false; }
          // exact margin as float (relative): (w.v - q0)/q0 via Number on scaled values
          const rel = Number(w.v - q0) / Number(q0);
          if (rel < minMarginRatio) { minMarginRatio = rel; worstSpot = { A, B, r: w.r, nm: w.nm }; }
        }
        totalSpots++;
      }
      perK.push({ k, win, spots: spots.length, violations: bad, minRelMargin: spots.length ? minMarginRatio : null, worstSpot });
    }
  }
  return { allOK, totalSpots, totalWitnessChecks, perK };
}

function gridCheck(KMIN, KMAX, NPTS) {
  const perK = [];
  let allOK = true;
  for (let k = KMIN; k <= KMAX; k++) {
    const wb = windowBounds(k);
    for (const win of ['epm', 'epp']) {
      const [lo, hi] = wb[win];
      let minMargin = Infinity, argmin = null;
      for (let i = 1; i <= NPTS; i++) {
        const th = lo + (hi - lo) * i / (NPTS + 1);
        // box_q0 / N^k (dimensionless)
        const c2 = Math.cos(2 * th), s2 = Math.sin(2 * th);
        const ck = Math.cos(2 * k * th), sk = Math.sin(2 * k * th);
        const q0 = win === 'epm' ? (c2 + s2) + (ck + sk) : 2 * sk;
        // min witness over r: 2*(|cos 2rθ|+|sin 2rθ|)
        let mw = Infinity, mr = 0;
        for (let r = 1; r <= k; r++) {
          const c = Math.cos(2 * r * th), s = Math.sin(2 * r * th);
          const w = 2 * (Math.abs(c) + Math.abs(s));
          if (w < mw) { mw = w; mr = r; }
        }
        const marg = mw - q0;
        if (marg < minMargin) { minMargin = marg; argmin = { theta: th, r: mr }; }
        if (!(marg > 0)) allOK = false;
      }
      perK.push({ k, win, minMargin, argmin });
    }
  }
  return { allOK, perK };
}

// Numeric confirmation of the hand-proof steps (ep- side; see PROOF.md).
// w := 2θ ∈ (2π/(4k−3), π/(2(k−1))).  g(x) := cos x + sin x, f(x) := sin x − cos x.
// I1: g(w) > g(kw).            I3: 2g((k−1)w) > g(w)+g(kw)  [via concavity of G in u]
// I2: g((k−2)w) > g((k−1)w).   I4: sin(kw) − 3cos(kw) > cos w + sin w.
// interior: g(rw) >= min(g(w), g((k−2)w)) for 1<=r<=k−2 (convexity of |rw−π/4|).
function proofCheck(KMIN, KMAX, NPTS) {
  const g = x => Math.cos(x) + Math.sin(x);
  const steps = { I1: true, I2: true, I3: true, I4: true, interior: true, Gconcave: true, psiIncreasing: true };
  let worst = { I1: Infinity, I2: Infinity, I3: Infinity, I4: Infinity, interior: Infinity, Gconcave: Infinity, psiIncreasing: Infinity };
  for (let k = Math.max(KMIN, 3); k <= KMAX; k++) {
    const wlo = 2 * Math.PI / (4 * k - 3), whi = Math.PI / (2 * (k - 1));
    for (let i = 1; i <= NPTS; i++) {
      const w = wlo + (whi - wlo) * i / (NPTS + 1);
      const m1 = g(w) - g(k * w); if (!(m1 > 0)) steps.I1 = false;
      if (k >= 4) { const m2 = g((k - 2) * w) - g((k - 1) * w); if (!(m2 > 0)) steps.I2 = false; worst.I2 = Math.min(worst.I2, m2); }
      const m3 = 2 * g((k - 1) * w) - g(w) - g(k * w); if (!(m3 > 0)) steps.I3 = false;
      worst.I3 = Math.min(worst.I3, m3);
      const m4 = (Math.sin(k * w) - 3 * Math.cos(k * w)) - (Math.cos(w) + Math.sin(w)); if (!(m4 > 0)) steps.I4 = false;
      worst.I4 = Math.min(worst.I4, m4);
      worst.I1 = Math.min(worst.I1, m1);
      for (let r = 2; r <= k - 3; r++) {
        const mi = g(r * w) - Math.min(g(w), g((k - 2) * w)); if (!(mi >= 0)) steps.interior = false;
        worst.interior = Math.min(worst.interior, mi);
      }
      // G concavity in u for fixed w: G''(u) < 0 on u ∈ (0, w) — sample.
      const u = w / 2;
      const Gpp = -2 * Math.sin(u) - 2 * Math.cos(u) - Math.cos(w - u) - Math.sin(w - u);
      if (!(Gpp < 0)) steps.Gconcave = false;
      worst.Gconcave = Math.min(worst.Gconcave, -Gpp);
      // psi(x) = cos(3x/2)+3sin(3x/2)−cos2x−sin2x increasing on (0, π/9] (I4 endpoint).
      // checked via psi' > 0 sample.
      const x = (Math.PI / 9) * i / (NPTS + 1);
      const psip = -1.5 * Math.sin(1.5 * x) + 4.5 * Math.cos(1.5 * x) + 2 * Math.sin(2 * x) - 2 * Math.cos(2 * x);
      if (!(psip > 0)) steps.psiIncreasing = false;
      worst.psiIncreasing = Math.min(worst.psiIncreasing, psip);
    }
  }
  return { steps, worst };
}

function main() {
  const results = {};
  results.sweep = sweep(3, 25, 20);
  results.grid = gridCheck(3, 60, 4001);
  results.proofcheck = proofCheck(3, 60, 2000);
  results.allOK = results.sweep.allOK && results.grid.allOK &&
    Object.values(results.proofcheck.steps).every(Boolean);
  const out = JSON.stringify(results, null, 1);
  fs.mkdirSync('outputs', { recursive: true });
  fs.writeFileSync('outputs/witabove-results.json', out);
  console.log(out.slice(0, 400));
  console.log('...');
  console.log('allOK=' + results.allOK +
    ' sweepSpots=' + results.sweep.totalSpots +
    ' witnessChecks=' + results.sweep.totalWitnessChecks);
}
main();
