'use strict';
// S0 channel scan: the adjacent-single S0 threat structure (universal reduction).
// S0 threat (shallow box-inside single, delta = 0, span_rot = 2H) with the single
// on the rung ADJACENT to the container forces:
//   c = (3H-13)/2, b = H-6, s_x = c+4, H = 2u+3, u = (H-3)/2,
//   m^2 = c^2 + H^2 = 13(u^2+1)  =>  13 | m, m = 13n, u^2 - 13 n^2 = -1.
// So the adjacent-S0 candidate classes are exactly m = 13n with (u,n) solving the
// negative Pell equation u^2 - 13n^2 = -1 (u = 2 mod 4 automatic: u^2 = 13n^2-1,
// n odd => u^2 = 4 mod 8). Threat additionally requires 2H = W+4 (class minimum).
// This scan enumerates the Pell family and checks W/D per class.
const { pointsOf, rungsOf, WDfast } = require('./core.js');

// solutions of u^2 - 13 n^2 = -1: (18+5*sqrt(13)) * (649+180*sqrt(13))^k, k even... 
// fundamental solution of the negative Pell: (18, 5); unit of x^2-13y^2=1: (649, 180).
function pellNeg13(count) {
  const out = [];
  let u = 18n, n = 5n; // (u + n*sqrt(13))
  const A = 649n, B = 180n; // fundamental unit
  for (let i = 0; i < count; i++) {
    out.push([u, n]);
    const nu = u * A + 13n * n * B;
    const nn = u * B + n * A;
    u = nu; n = nn;
  }
  return out;
}

const sols = pellNeg13(8);
for (const [u, n] of sols) {
  const m = Number(13n * n);
  const H = Number(2n * u + 3n);
  const c = (3 * H - 13) / 2;
  if (m > 2e12) { console.log(JSON.stringify({ u: Number(u), n: Number(n), m, skipped: 'too large' })); continue; }
  const rungs = rungsOf(m);
  const pts = pointsOf(m);
  const [W, D] = WDfast(pts);
  // S0 structure check
  const cN = Number(c), b = H - 6, sx = cN + 4;
  const hasContainer = rungs.get(cN) === H;
  const hasSingle = rungs.get(sx) === b;
  const diamond = 4 + b <= H;
  const s0_threat = hasContainer && hasSingle && diamond && 2 * H === W + 4;
  console.log(JSON.stringify({
    u: Number(u), n: Number(n), m, H, c: cN,
    nrungs: rungs.size, W, D, gap: D - W, Wmod4: ((W % 4) + 4) % 4,
    hasContainer, hasSingle, diamond, twoH: 2 * H, Wp4: W + 4,
    s0_structure: hasContainer && hasSingle && diamond,
    s0_threat, w2: ((W % 4) + 4) % 4 === 2,
    COUNTEREXAMPLE: s0_threat && ((W % 4) + 4) % 4 === 2
  }));
}
