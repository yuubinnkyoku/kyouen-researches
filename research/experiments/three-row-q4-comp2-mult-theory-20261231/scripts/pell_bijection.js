// V1 + V4 engine: column enumeration of canonical solutions (K8267 parameterization)
// vs Pell-window scan (X^2 - 2W^2 = s^2 + 8), bijection check, mu*rho trend.
//
// Canonical equation: a2*(s-a2) = 2*a1*(s-a1) + 2, 0 <= a1, a2 < s/2, s >= 3.
// K8267 parameterization: u = a2 - 2*a1 (1 <= u <= a2, u = a2 mod 2),
//   v = (a2^2+4)/u, v = u mod 2, v > 2*a2+u, s = a2 + (v-u)/2.
// Pell normal form (this work): X = 2u+s, W = a2+u even,
//   X^2 - 2W^2 = s^2 + 8, s < X < 2s, X-s <= W < X/2, X = s mod 2.

'use strict';

// ---- column enumeration -------------------------------------------------
// odd columns: u odd, u | a2^2+4, a2 odd in root classes of x^2 = -4 mod u
// even columns: a2 = 2k, d | k^2+1 (u = 2d), k in root classes of x^2 = -1 mod d
// To stay independent of root computation we enumerate divisors of a2^2+4
// directly (matches the 0035z lane's mult_distribution.js approach for the
// census side, but here with the Pell cross-check attached).

function solutionsByA2(a2max, Smax) {
  // returns array of {s, a1, a2, u}
  const out = [];
  for (let a2 = 1; a2 <= a2max; a2++) {
    const n = a2 * a2 + 4;
    const odd = (a2 & 1) === 1;
    if (odd) {
      // u odd, u | n, u <= a2
      for (let u = 1; u <= a2; u += 2) {
        if (n % u !== 0) continue;
        const v = n / u;
        if (v <= 2 * a2 + u) continue; // need v > 2a2+u  (a2 < s/2)
        const s = a2 + (v - u) / 2;
        const a1 = (a2 - u) / 2;
        if (s > Smax) continue;
        out.push({ s, a1, a2, u });
      }
    } else {
      // a2 = 2k; u = 2d even, d | k^2+1, d <= k; v = 2e, e = (k^2+1)/d
      const k = a2 / 2, m = k * k + 1;
      for (let d = 1; d <= k; d++) {
        if (m % d !== 0) continue;
        const e = m / d;
        if (e <= 2 * k + d) continue; // e > 2k+d  (a2 < s/2)
        const s = 2 * k + e - d;
        const a1 = k - d;
        if (s > Smax) continue;
        out.push({ s, a1, a2, u: 2 * d });
      }
    }
  }
  return out;
}

// ---- Pell window scan (fully independent) --------------------------------
function pellWindowScan(Smax) {
  // X^2 - 2W^2 = s^2 + 8 with s < X < 2s, s^2 = X^2 - 2W^2 - 8 a perfect square
  // X < 2s <= 2Smax; W < X/2; W >= X - s >= X - X/2... bounds: iterate X up to
  // 2*Smax, W in [1, X/2).  s^2 = X^2 - 2W^2 - 8 >= 1.
  const out = [];
  for (let X = 3; X < 2 * Smax + 2; X++) {
    // s^2 = X^2 - 2W^2 - 8, s < X, s > X/2 (from X < 2s)
    // W even, W >= X - s, W < X/2
    for (let W = 2; W < X / 2; W += 2) {
      const t = X * X - 2 * W * W - 8;
      if (t < 1) continue;
      const s = Math.sqrt(t);
      if (s !== Math.floor(s)) continue;
      if (s > Smax) continue;
      if (s >= X || 2 * s <= X) continue; // s < X < 2s
      if (W < X - s) continue;            // a1 >= 0
      out.push({ s, X, W });
    }
  }
  return out;
}

function keyOf(s, a1, a2) { return s + ":" + a1 + ":" + a2; }

// ---- V1: bijection check -------------------------------------------------
function v1(Smax) {
  const t0 = Date.now();
  const cols = solutionsByA2(Math.ceil(Smax / 2) + 2, Smax);
  const colSet = new Map(); // key -> {s,a1,a2,u,X,W}
  let pellFormFail = 0, windowFail = 0;
  for (const r of cols) {
    const X = 2 * r.u + r.s, W = r.a2 + r.u;
    if (X * X - 2 * W * W !== r.s * r.s + 8) pellFormFail++;
    if (!(r.s < X && X < 2 * r.s && W >= X - r.s && W < X / 2 && W % 2 === 0 && X % 2 === r.s % 2)) windowFail++;
    colSet.set(keyOf(r.s, r.a1, r.a2), { ...r, X, W });
  }
  const pell = pellWindowScan(Smax);
  let pellFail = 0, matched = 0, extra = 0;
  for (const p of pell) {
    const u = (p.X - p.s) / 2, a2 = p.W - u, a1 = (p.W - p.X + p.s) / 2;
    // verify canonical equation directly
    if (a2 * (p.s - a2) !== 2 * a1 * (p.s - a1) + 2) pellFail++;
    const k = keyOf(p.s, a1, a2);
    if (colSet.has(k)) matched++; else extra++;
  }
  const missing = colSet.size - matched;
  return {
    S: Smax, columnSolutions: cols.length, distinctCanonical: colSet.size,
    pellSolutions: pell.length, matched, extraFromPell: extra, missing,
    pellFormFail, windowFail, pellFail, ms: Date.now() - t0,
    pass: pellFormFail === 0 && windowFail === 0 && pellFail === 0 &&
           extra === 0 && missing === 0
  };
}

// ---- V2/V4: census + mu*rho trend -----------------------------------------
function census(Smax) {
  const sols = solutionsByA2(Math.ceil(Smax / 2) + 2, Smax);
  const mult = new Map();
  for (const r of sols) mult.set(r.s, (mult.get(r.s) || 0) + 1);
  return { sols, mult };
}

module.exports = { solutionsByA2, pellWindowScan, v1, census, keyOf };

if (require.main === module) {
  const lines = [];
  for (const S of [2000, 10000]) {
    const r = v1(S);
    lines.push("V1 S=" + S + " " + JSON.stringify(r));
  }
  // trend
  for (const S of [50000, 100000, 300000, 1000000]) {
    const t0 = Date.now();
    const { mult } = census(S);
    let T = 0; for (const v of mult.values()) T += v;
    lines.push("TREND S=" + S + " spans=" + mult.size + " solutions=" + T +
      " mu*rho=" + (T / S).toFixed(5) + " ms=" + (Date.now() - t0));
  }
  console.log(lines.join("\n"));
}
