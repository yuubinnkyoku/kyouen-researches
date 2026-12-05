// catalog_universal.js — universal characterization of 8-point circles on 4 x m grids.
//
// Setup (all m at once). A circle meets a horizontal row in <= 2 points, so an
// 8-point circle on a 4-row board has exactly 2 points per row. Write the pair
// in row y as {a_y, sigma - a_y} with a_y = min, so w_y := sigma - 2 a_y > 0,
// w_y = sigma mod 2 (same parity for all y). The circle equation gives
//   (w_y/2)^2 + (y - k)^2 = R^2,  kappa := 2k = -E in Z,
// i.e. w_y^2 + (2y - kappa)^2 = rho^2 (rho^2 = w_0^2 + kappa^2 in Z) for
// y = 0,1,2,3. Eliminating rho^2: the consecutive square gaps satisfy
//   w_{y+1}^2 - w_y^2 = 4*kappa - 8y - 4   (y = 0,1,2)
// so w_y^2 + 4y^2 is LINEAR in y; equivalently the two conditions
//   (A) w_2^2 - 2 w_1^2 + w_0^2 = -8
//   (B) w_3^2 - 2 w_2^2 + w_1^2 = -8
// with all w_y > 0, same parity, and kappa = (w_1^2 - w_0^2 + 4)/4 in Z.
//
// The C_t family (rows 0,3 pair {t+1,t+2}; rows 1,2 pair {t,t+3}) is
// w = (1,3,3,1), kappa = 3, rho^2 = 10, sigma = 2t+3 (odd), a = (t+1,t,t,t+1).
// Question: is (1,3,3,1) the ONLY same-parity positive solution?
//
// This script exhaustively searches 0 <= w_y <= W_MAX (also recording any
// solutions with some w_y = 0, which would be tangent/7-point circles relevant
// to the q=7 catalog), and for each solution reports:
//   kappa, rho^2, minimal board width m (columns a_y..sigma-a_y in [0,m-1]
//   needs sigma >= max w_y, sigma = max w_y (mod 2 handled), and
//   m_min = (sigma + max w_y)/2 + 1 minimized over allowed sigma;
//   sigma can be any integer >= max w_y with sigma = w parity),
// and whether it is the C_t shape.
"use strict";

function isSquare(n) {
  if (n < 0) return -1;
  const r = Math.floor(Math.sqrt(n));
  for (const d of [r - 1, r, r + 1]) if (d >= 0 && d * d === n) return d;
  return -1;
}

function search(W_MAX) {
  const solutions = [];
  // iterate w_0, w_1 same parity (including 0 for tangent check), w_0 <= w_1 not required
  for (let w0 = 0; w0 <= W_MAX; w0++) {
    for (let w1 = w0; w1 <= W_MAX; w1++) {
      // parity: all w same parity; w0 and w1 must share it
      if ((w0 & 1) !== (w1 & 1)) continue;
      const d = w1 * w1 - w0 * w0;
      if ((d + 4) % 4 !== 0) continue;
      const kappa = (d + 4) / 4;
      // (A): w2^2 = 2 w1^2 - w0^2 - 8
      const q2 = 2 * w1 * w1 - w0 * w0 - 8;
      const w2 = isSquare(q2);
      if (w2 < 0) continue;
      if ((w2 & 1) !== (w0 & 1)) continue;
      // (B): w3^2 = 2 w2^2 - w1^2 - 8
      const q3 = 2 * w2 * w2 - w1 * w1 - 8;
      const w3 = isSquare(q3);
      if (w3 < 0) continue;
      if ((w3 & 1) !== (w0 & 1)) continue;
      const w = [w0, w1, w2, w3];
      const nonzero = w.every(v => v > 0);
      const wmax = Math.max(...w);
      // minimal sigma >= wmax with sigma = wmax parity; then columns fit m
      // m_min = ceil((sigma + wmax)/2) + 1; minimize over sigma = wmax or wmax+... 
      // (sigma larger only widens m, so sigma = wmax if parity matches, else wmax+1)
      let sigma = wmax;
      if ((sigma & 1) !== (w0 & 1)) sigma++;
      const mMin = (sigma + wmax) / 2 + 1;
      const rho2 = w0 * w0 + kappa * kappa;
      const isCT = nonzero && w0 === 1 && w1 === 3 && w2 === 3 && w3 === 1 && kappa === 3;
      solutions.push({ w, kappa, rho2, nonzero, sigmaMin: sigma, mMin, isCT });
    }
  }
  return solutions;
}

const W = parseInt(process.argv[2] || "6000", 10);
const t0 = Date.now();
const sols = search(W);
const ms = Date.now() - t0;
const nonzeroSols = sols.filter(s => s.nonzero);
const tangentSols = sols.filter(s => !s.nonzero);
const ctCount = nonzeroSols.filter(s => s.isCT).length;
const otherNonzero = nonzeroSols.filter(s => !s.isCT);
console.log("W_MAX=" + W + "  ms=" + ms);
console.log("total solutions (incl. w=0): " + sols.length);
console.log("nonzero (8-point) solutions: " + nonzeroSols.length + "  of which C_t shape: " + ctCount);
console.log("OTHER nonzero solutions: " + otherNonzero.length);
for (const s of otherNonzero.slice(0, 40)) console.log("  w=" + JSON.stringify(s.w) + " kappa=" + s.kappa + " rho2=" + s.rho2 + " mMin=" + s.mMin);
console.log("tangent (some w=0, 7-point candidates): " + tangentSols.length);
for (const s of tangentSols.slice(0, 40)) console.log("  w=" + JSON.stringify(s.w) + " kappa=" + s.kappa + " rho2=" + s.rho2 + " mMin=" + s.mMin);

// JSON output appended for publication
try {
  const out = { meta: { script: "catalog_universal.js", W_MAX: W, ms, started: new Date().toISOString() }, solutions: sols.map(s => ({ w: s.w, kappa: s.kappa, rho2: s.rho2, nonzero: s.nonzero, mMin: s.mMin, isCT: s.isCT })) };
  require("fs").writeFileSync("/home/user/q8census/output/catalog_universal.json", JSON.stringify(out, null, 1));
} catch (e) { console.log("json save skipped (W from argv rerun)"); }
