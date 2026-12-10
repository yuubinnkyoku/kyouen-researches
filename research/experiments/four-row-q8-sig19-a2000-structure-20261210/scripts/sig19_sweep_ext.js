// sig19_sweep.js -- full eligible-slope sweep A <= ABND for the (19,0,0,19)
// realization/exclusion question.  Node port of sig19_slope_solver.py (v2)
// with an added quadratic-solve path for steps with huge a_i (semiconvergent
// candidates solved per-value instead of per-t; mathematically equivalent).
//
// Math (see sig19_slope_solver.py header):
//   case 2 (27|A): sig19 <=> 9|L <=> Q M^2 - 81 P L'^2 = 8 solvable
//                  -> X^2 - D~ Y^2 = 8Q, X = QM, Y = L', D~ = 81PQ, Q | X
//                  Legendre (|N| = 8Q < sqrt(D~), X/Y > sqrt(D~)): convergents.
//   case 3 (9|B):  sig19 <=> 9|M <=> 81 Q M'^2 - P L^2 = 8 solvable
//                  -> X^2 - D~ Y^2 = -8P, X = PL, Y = M', D~ = 81PQ, P | X
//                  |X/Y - sqrt(D~)| < 1/Y^2: convergents or semiconvergents.
//   Values: convergent j: (-1)^(j-1) d_{j+1}; semiconv step i, t:
//           sign*(t^2 d_i - 2 t m_i - d_{i-1}), sign = (-1)^(i-2).
//   Value pattern period 2p -> scanning steps 1..2p covers all values:
//   no match => NO solution => slope can NEVER produce sig19 (all sizes).
//   Matches give genuine Pell solutions X = lambda * p_j; extra 2p-blocks
//   scanned for the divisibility pass with residue-state repetition.
'use strict';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const PHI3 = Math.sqrt(9 + 4 * Math.sqrt(5));

function slopeCase(A, B) {
  if (gcd(A, B) !== 1) return 0;
  if (!(3 * B < A)) return 0;
  if (!(B * PHI3 < A)) return 0;
  if (A % 27 === 0) return 2;
  if (B % 9 === 0) return 3;
  return 0;
}

function familyCoeffs(A, B, c) {
  const g = c === 2 ? 3 : 1;
  return [A * A - B * B, (A * A - 9 * B * B) / (g * g)];
}

function isqrt(n) { const r = Math.floor(Math.sqrt(n)); while ((r + 1) * (r + 1) <= n) r++; while (r * r > n) r--; return r; }

function localObstruction(A, B, c) {
  const [P, Q] = familyCoeffs(A, B, c);
  const c1 = c === 2 ? Q : 81 * Q;
  const c2 = c === 2 ? 81 * P : P;
  const moduli = [8, 9, 16, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 37, 41, 43, 47, 49];
  for (const mu of moduli) {
    const sq = new Uint8Array(mu);
    for (let x = 0; x < mu; x++) sq[x * x % mu] = 1;
    const c2v = new Uint8Array(mu);
    for (let y = 0; y < mu; y++) c2v[(c2 * (y * y % mu)) % mu] = 1;
    let ok = false;
    for (let x = 0; x < mu; x++) if (c2v[((c1 * (x * x % mu)) - 8) % mu]) { ok = true; break; }
    if (!ok) return mu;
  }
  return 0;
}

function scanSlope(A, B, c, maxSteps, blockCap) {
  maxSteps = maxSteps || 8000000;
  blockCap = blockCap || 40;
  const [P, Q] = familyCoeffs(A, B, c);
  const N = c === 2 ? 8 * Q : -8 * P;
  const K = c === 2 ? Q : P;
  const Dt = 81 * P * Q;
  const a0 = isqrt(Dt);
  if (a0 * a0 === Dt) return { verdict: 'square-discriminant', A, B, case: c };
  // candidate value set: v = N/lambda^2, lambda^2 | N
  const VSET = new Map(); // v -> lambda
  const aN = Math.abs(N);
  const lamMax = isqrt(aN);
  for (let lam = 1; lam <= lamMax; lam++) {
    if (N % (lam * lam) === 0) VSET.set(N / (lam * lam), lam);
  }
  const m1 = a0, d1 = Dt - a0 * a0;
  const a1 = Math.floor((a0 + m1) / d1);
  let m = m1, d = d1, a = a1, dprev = d1;
  let p_im2 = 1 % K, p_im1 = a0 % K;
  let sign = -1;
  let i = 1, steps = 0, period = 0;
  const matches = [];
  let found = null;

  function tryCandidate(v, pc) {
    const lam = VSET.get(v);
    if (lam === undefined) return false;
    if ((lam * pc) % K === 0) { found = [v, lam, i, pc]; return true; }
    matches.push([v, lam, i, pc]);
    return false;
  }

  function doStep() {
    // convergent at position i-1
    if (tryCandidate(sign * d, p_im1)) return true;
    // semiconvergents
    if (a > 1) {
      if (i === 1) {
        // value(t) = 1 + 2 a0 t - d1 t^2 ; solve per candidate value
        for (const [v, lam] of VSET) {
          // d1 t^2 - 2 a0 t + (v - 1) = 0
          const disc = a0 * a0 - d1 * (v - 1);
          if (disc < 0) continue;
          const s = isqrt(disc);
          if (s * s !== disc) continue;
          for (const sgn of [1, -1]) {
            const num = a0 + sgn * s;
            if (num % d1 !== 0) continue;
            const t = num / d1;
            if (t >= 1 && t <= a - 1) {
              if ((lam * ((1 + t * a0) % K)) % K === 0) { found = [v, lam, i, (1 + t * a0) % K]; return true; }
              matches.push([v, lam, i, (1 + t * a0) % K]);
            }
          }
        }
      } else {
        const tLoopMax = Math.min(a - 1, 4096);
        if (a - 1 <= 4096) {
          const base = -dprev, dd = d, mm = m;
          for (let t = 1; t <= tLoopMax; t++) {
            if (tryCandidate(sign * (t * t * dd - 2 * t * mm + base), (p_im2 + t * p_im1) % K)) return true;
          }
        } else {
          // quadratic solve per candidate: t^2 d - 2 m t - (dprev + v*sign) = 0
          for (const [v, lam] of VSET) {
            const rhs = dprev + v * sign;
            const disc = m * m + d * rhs;
            if (disc < 0) continue;
            const s = isqrt(disc);
            if (s * s !== disc) continue;
            for (const sgn of [1, -1]) {
              const num = m + sgn * s;
              if (num % d !== 0) continue;
              const t = num / d;
              if (t >= 1 && t <= a - 1) {
                if ((lam * ((p_im2 + t * p_im1) % K)) % K === 0) { found = [v, lam, i, (p_im2 + t * p_im1) % K]; return true; }
                matches.push([v, lam, i, (p_im2 + t * p_im1) % K]);
              }
            }
          }
        }
      }
    }
    return false;
  }

  function advance() {
    const ai = a;
    const m_n = d * a - m;
    const d_n = (Dt - m_n * m_n) / d;
    const a_n = Math.floor((a0 + m_n) / d_n);
    dprev = d; m = m_n; d = d_n; a = a_n;
    const p_i = (ai * p_im1 + p_im2) % K;
    p_im2 = p_im1; p_im1 = p_i;
    sign = -sign; i++; steps++;
  }

  // phase A: first period
  while (true) {
    if (steps > maxSteps) return { verdict: 'unresolved-period', A, B, case: c, steps, P, Q, Dt };
    if (doStep()) break;
    advance();
    if (i > 2 && m === m1 && d === d1 && a === a1) { period = i - 1; break; }
  }
  if (found) return { verdict: 'found', A, B, case: c, found, period, steps, P, Q, Dt };
  // phase B: second period
  for (let s = 0; s < period; s++) {
    if (steps > maxSteps) return { verdict: 'unresolved-period', A, B, case: c, steps, P, Q, Dt };
    if (doStep()) break;
    advance();
  }
  if (found) return { verdict: 'found', A, B, case: c, found, period, steps, P, Q, Dt };
  if (matches.length === 0) return { verdict: 'excluded', A, B, case: c, period, steps, P, Q, Dt };
  // phase 2: extra 2p-blocks
  const seen = new Map();
  for (let blk = 1; blk <= blockCap; blk++) {
    const st = p_im2 * 4294967296 + p_im1;
    if (seen.has(st)) return { verdict: 'excluded-div', A, B, case: c, period, steps, nmatch: matches.length, blocks: blk, P, Q, Dt };
    seen.set(st, blk);
    let hit = false;
    for (let s = 0; s < 2 * period; s++) {
      if (steps > maxSteps) break;
      if (doStep()) { hit = true; break; }
      advance();
    }
    if (found) return { verdict: 'found', A, B, case: c, found, period, steps, blocks: blk, P, Q, Dt };
    if (steps > maxSteps) return { verdict: 'unresolved-period', A, B, case: c, steps, nmatch: matches.length, P, Q, Dt };
  }
  return { verdict: 'unresolved-div', A, B, case: c, period, steps, nmatch: matches.length, blocks: blockCap, P, Q, Dt };
}

// ---- main ----
const ABND = parseInt(process.env.ABND || '1000', 10);
const AMIN = parseInt(process.env.AMIN || '2', 10);
const OUT = process.env.OUT || '';
const fs = require('fs');
let fd = null;
if (OUT) fd = fs.openSync(OUT, 'w');
const tally = {};
const t0 = Date.now();
let nElig = 0, nLocal = 0;
for (let A = AMIN; A <= ABND; A++) {
  for (let B = 1; B < A; B++) {
    const c = slopeCase(A, B);
    if (!c) continue;
    nElig++;
    const mu = localObstruction(A, B, c);
    if (mu) { nLocal++; continue; }
    const r = scanSlope(A, B, c);
    tally[r.verdict] = (tally[r.verdict] || 0) + 1;
    const line = JSON.stringify(r);
    if (r.verdict !== 'excluded') console.log('NOTICE ' + line);
    if (fd) fs.writeSync(fd, line + '\n');
  }
  if (A % 100 === 0) console.error(`progress A=${A} elapsed=${((Date.now()-t0)/1000).toFixed(1)}s elig=${nElig} local=${nLocal}`);
}
if (fd) fs.closeSync(fd);
console.log('ABND', ABND, 'eligible', nElig, 'localKilled', nLocal, 'tally', JSON.stringify(tally), 'elapsed_ms', Date.now() - t0);
