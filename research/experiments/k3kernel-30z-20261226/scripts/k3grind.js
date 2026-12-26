#!/usr/bin/env node
// k3grind.js — universal exclusion grind for the (3,0)-split kernel of the
// K3-RED bad configs (B3/B4 with (D_x, D_y) = (3, 0), z in {-2, -4}).
//
// Reduction chain (proved separately, see K3321 write-up):
//  (1) k=3 class => circle center c = A0/3 in {1/3, 2/3}; all class x's and
//      y's are pairwise distinct (two points sharing x or y would force
//      2c in Z). No three class points have consecutive integer x's
//      (chord argument: y1^2 - y3^2 = 4(x2 - c) forces 3 | A0).
//  (2) D_x = 3 splits as (x_max - x_p) + (x_q - x_min) = 3; splits (1,2)/(2,1)
//      force consecutive x's or p = q with all-equal y => killed by (1).
//      So a bad (3,0) shape forces an x-distance-3 pair => R-gap 9 => Q3-C
//      => q0 = 3, and P(M) = 3 => M = p^2 q (p^5 and p^2 q s^2 excluded by
//      the F9 / scaling lemmas), p prime = alpha^2+beta^2, p ≡ 2 mod 3,
//      q prime = a^2+b^2, q ≡ 1 mod 3.
//  (3) The R-gap-9 pair is (z1,z2) or (z2,z3) (pair (z1,z3) impossible:
//      even = odd). For each sub-case the gap equation factors as
//      (alpha -+ beta) * (linear in a,b) = +-9, so alpha-beta in {1,3,9} or
//      alpha+beta in {3,9}.
//  (4) This script: for every (alpha,beta) in those families with p prime,
//      alpha,beta != 0 mod 3, enumerate every sign resolution (sigma_j for
//      R_j = sigma_j r_j, absolute-value resolutions for the variable
//      components), every role assignment (p-role, q-role), both gap pairs,
//      both gap signs, and z-target in {-6, -12} (i.e. z in {-2,-4});
//      solve the 2x2 linear system in (a,b) exactly and filter:
//        integrality, a > b >= 1, type conditions, r_j != 0 mod 3,
//        sigma-consistency (common A0), abs-sign consistency, q prime,
//        shape conditions (gap = top-2 x, P-a/P-b roles, v_p max, u_q min,
//        D_y = 0, and for P-b the extra bottom-pair R-gap = 9).
//      Survivors would be counterexample candidates; we expect none.
//
// Usage: node k3grind.js [BETA_MAX] [MODE]
//   MODE = grind (default): z-target in {-6,-12}
//   MODE = sanity: z-target = 3z of the 7 known (3,0) classes; verify the
//          machinery finds them with the right shape conditions.
'use strict';

function isPrime(n) {
  if (n < 2) return false;
  if (n % 2 === 0) return n === 2;
  if (n % 3 === 0) return n === 3;
  for (let i = 5; i * i <= n; i += 6) { if (n % i === 0) return false; if (n % (i + 2) === 0) return false; }
  return true;
}

// per (alpha,beta): component generators.
// Returns object with, for each pair index m in {1,2,3}:
//   Rcoef: [ca, cb] with R_m = ca*a + cb*b  (already includes sigma and abs-resolution)
//   Scoef: [da, db] with S_m = da*a + db*b
// We enumerate: sig[1..3] in {+-1}, abs1,abs3 in {+-1} (T1: S1 sign, r3 sign;
// T2: r1 sign, S3 sign).
function buildComponents(T, al, be, sig, abs1, abs3) {
  const a2b2 = al * al - be * be, tw = 2 * al * be, p = al * al + be * be;
  let R = {}, S = {};
  if (T === 1) {
    // r1 = tw*a + a2b2*b (fixed positive); S1 = abs1*((a2b2*a - tw*b))
    R[1] = [sig[1] * tw, sig[1] * a2b2];
    S[1] = [abs1 * a2b2, -abs1 * tw];
    R[2] = [sig[2] * p, 0];
    S[2] = [0, p];
    R[3] = [sig[3] * abs3 * tw, -sig[3] * abs3 * a2b2];
    S[3] = [a2b2, tw];
  } else {
    R[1] = [sig[1] * abs1 * a2b2, -sig[1] * abs1 * tw];
    S[1] = [tw, a2b2];
    R[2] = [0, sig[2] * p];
    S[2] = [p, 0];
    R[3] = [sig[3] * a2b2, sig[3] * tw];
    S[3] = [abs3 * tw, -abs3 * a2b2];
  }
  return { R, S };
}

// solve [g_a g_b; z_a z_b] [a;b] = [g_rhs, z_rhs]; returns [a,b] or null
function solve2(ga, gb, za, zb, grhs, zrhs) {
  const det = ga * zb - gb * za;
  if (det === 0) return null;
  const na = grhs * zb - gb * zrhs;
  const nb = ga * zrhs - grhs * za;
  if (na % det !== 0 || nb % det !== 0) return null;
  return [na / det, nb / det];
}

function grind(BMAX, mode) {
  const stats = { abTested: 0, abPrime: 0, solves: 0, integrality: 0, domain: 0, type: 0, rmod3: 0, sigmaCons: 0, absCons: 0, qprime: 0, shape: 0, survivors: [] };
  const ztargets = mode === 'sanity' ? [-150, -210, -174, -210, -414, -594, -828] : [-6, -12];
  // sanity: known classes (M,p,q,z): 45373: (4,1),(11,6) z=-50 => 3z=-150
  //   61393: (5,2),(8,3) z=-70 => -210 ; 80053: (4,1),(14,9) z=-58 => -174
  //   97393: (4,1),(16,9) z=-70 => -210 ; 461533: (4,1),(34,21) z=-138 => -414
  //   953989: (4,1),(49,30) z=-198 => -594 ; 1161421: (5,2),(34,15) z=-276 => -828
  const sanitySet = mode === 'sanity' ? [[4, 1, 11, 6], [5, 2, 8, 3], [4, 1, 14, 9], [4, 1, 16, 9], [4, 1, 34, 21], [4, 1, 49, 30], [5, 2, 34, 15]] : null;

  const abIter = [];
  const BELO = process.argv[5] ? parseInt(process.argv[5], 10) : 1;
for (const d of (DFILT ? [DFILT] : [1, 3, 9])) for (let be = BELO; be <= BMAX; be++) abIter.push([be + d, be]);
if (!DFILT) abIter.push([8, 1], [7, 2], [5, 4]);
  abIter.push([8, 1], [7, 2], [5, 4]);

  for (const [al, be] of abIter) {
    stats.abTested++;
    if (al % 3 === 0 || be % 3 === 0) continue;
    const p = al * al + be * be;
    if (!isPrime(p)) continue;
    if (p % 3 !== 2) continue; // mixed type requires squared prime ≡ 2 mod 3
    stats.abPrime++;
    const a2b2 = al * al - be * be, tw = 2 * al * be;

    for (const T of [1, 2]) {
      for (const gapPair of [[1, 2], [2, 3]]) {
        const [gi, gj] = gapPair;
        const gk = [1, 2, 3].find(m => m !== gi && m !== gj); // third index
        for (const s1 of [1, -1]) for (const s2 of [1, -1]) for (const s3 of [1, -1]) {
          const sig = { 1: s1, 2: s2, 3: s3 };
          for (const abs1 of [1, -1]) for (const abs3 of [1, -1]) {
            const { R, S } = buildComponents(T, al, be, sig, abs1, abs3);
            // gap equation: R[gi] - R[gj] = ±9
            for (const grhs of [9, -9]) {
              const gca = R[gi][0] - R[gj][0], gcb = R[gi][1] - R[gj][1];
              for (const pp of [1, 2, 3]) for (const qq of [1, 2, 3]) {
                if (pp === qq) continue;
                const zca = R[pp][0] - S[pp][0] - R[qq][0] - S[qq][0];
                const zcb = R[pp][1] - S[pp][1] - R[qq][1] - S[qq][1];
                for (const zt of ztargets) {
                  stats.solves++;
                  const sol = solve2(gca, gcb, zca, zcb, grhs, zt);
                  if (!sol) continue;
                  stats.integrality++;
                  const [a, b] = sol;
                  if (!(a > b && b >= 1)) continue;
                  stats.domain++;
                  if (T === 1) { if (!(b % 3 === 0 && a % 3 !== 0)) continue; }
                  else { if (!(a % 3 === 0 && b % 3 !== 0)) continue; }
                  stats.type++;
                  // r_j values and mod-3 / sigma-consistency
                  const rv = {
                    1: T === 1 ? tw * a + a2b2 * b : Math.abs(a2b2 * a - tw * b),
                    2: T === 1 ? p * a : p * b,
                    3: T === 1 ? Math.abs(tw * a - a2b2 * b) : a2b2 * a + tw * b,
                  };
                  if (rv[1] % 3 === 0 || rv[2] % 3 === 0 || rv[3] % 3 === 0) continue;
                  stats.rmod3++;
                  // sigma consistency: exists A0 in {1,2} with sig[j]=+1 iff r_j ≡ -A0 (mod 3)
                  let ok = false;
                  for (const A0 of [1, 2]) {
                    let good = true;
                    for (const m of [1, 2, 3]) {
                      const want = (rv[m] % 3 === (3 - A0) % 3) ? 1 : -1;
                      if (sig[m] !== want) { good = false; break; }
                    }
                    if (good) { ok = true; break; }
                  }
                  if (!ok) continue;
                  stats.sigmaCons++;
                  // abs-sign consistency
                  if (T === 1) {
                    if ((a2b2 * a - tw * b) * abs1 <= 0) continue;
                    if ((tw * a - a2b2 * b) * abs3 <= 0) continue;
                  } else {
                    if ((a2b2 * a - tw * b) * abs1 <= 0) continue;
                    if ((tw * a - a2b2 * b) * abs3 <= 0) continue;
                  }
                  stats.absCons++;
                  const q = a * a + b * b;
                  if (!isPrime(q)) continue;
                  stats.qprime++;
                  if (mode === 'sanity') {
                    if (!sanitySet.some(([x, y, u, v]) => x === al && y === be && u === a && v === b)) continue;
                  }
                  // shape conditions: class points
                  const Rv = {}, Sv = {};
                  for (const m of [1, 2, 3]) { Rv[m] = R[m][0] * a + R[m][1] * b; Sv[m] = S[m][0] * a + S[m][1] * b; }
                  // gap = top-2 x: R[gi], R[gj] > R[gk]
                  if (!(Rv[gi] > Rv[gk] && Rv[gj] > Rv[gk])) continue;
                  // pattern P-a: p = lower(gap), q = third ; P-b: p = upper(gap), q = lower(gap)
                  const lower = Rv[gi] < Rv[gj] ? gi : gj, upper = Rv[gi] < Rv[gj] ? gj : gi;
                  const patA = (pp === lower && qq === gk), patB = (pp === upper && qq === lower);
                  if (!patA && !patB) continue;
                  // v_p = argmax: R_p + S_p >= others
                  let vmax = true;
                  for (const m of [1, 2, 3]) if (m !== pp && Rv[pp] + Sv[pp] < Rv[m] + Sv[m]) { vmax = false; break; }
                  if (!vmax) continue;
                  // u_q = argmin: R_q - S_q <= others
                  let umin = true;
                  for (const m of [1, 2, 3]) if (m !== qq && Rv[qq] - Sv[qq] > Rv[m] - Sv[m]) { umin = false; break; }
                  if (!umin) continue;
                  // D_y = 0: third-of-roles y is the min
                  const tr = [1, 2, 3].find(m => m !== pp && m !== qq);
                  if (!(Sv[tr] <= Sv[pp] && Sv[tr] <= Sv[qq])) continue;
                  // P-b extra: bottom pair (two lowest R) also at R-gap 9
                  if (patB) {
                    const order = [1, 2, 3].sort((x, y) => Rv[x] - Rv[y]);
                    if (Math.abs(Rv[order[0]] - Rv[order[1]]) !== 9) continue;
                  }
                  stats.shape++;
                  const rec = { T, al, be, a, b, p, q, M: p * p * q, pp, qq, gi, gj, sig: [s1, s2, s3], abs: [abs1, abs3], grhs, zt, pat: patA ? 'P-a' : 'P-b', Rv, Sv };
                  stats.survivors.push(rec);
                }
              }
            }
          }
        }
      }
    }
  }
  return stats;
}

const BMAX = parseInt(process.argv[2] || '100000', 10);
const DFILT = process.argv[4] ? parseInt(process.argv[4], 10) : null;
const mode = process.argv[3] || 'grind';
const t0 = Date.now();
const stats = grind(BMAX, mode);
console.log(`mode=${mode} BMAX=${BMAX} elapsed=${((Date.now() - t0) / 1000).toFixed(1)}s`);
console.log('abTested:', stats.abTested, 'abPrime:', stats.abPrime);
console.log('solves:', stats.solves, 'integrality:', stats.integrality, 'domain:', stats.domain, 'type:', stats.type);
console.log('rmod3:', stats.rmod3, 'sigmaCons:', stats.sigmaCons, 'absCons:', stats.absCons, 'qprime:', stats.qprime, 'shape:', stats.shape);
console.log('SURVIVORS:', stats.survivors.length);
for (const s of stats.survivors.slice(0, 40)) {
  console.log(JSON.stringify({ M: s.M, p: s.p, q: s.q, ab: [s.al, s.be], abq: [s.a, s.b], T: s.T, gap: [s.gi, s.gj], roles: [s.pp, s.qq], pat: s.pat, sig: s.sig, abs: s.abs, grhs: s.grhs, '3z': s.zt, z: s.zt / 3, R: [s.Rv[1], s.Rv[2], s.Rv[3]], S: [s.Sv[1], s.Sv[2], s.Sv[3]] }));
}
