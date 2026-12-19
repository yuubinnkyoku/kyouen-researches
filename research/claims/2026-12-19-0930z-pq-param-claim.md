# Claim (0930z, fast lane s11): PQ family 2-variable parameterization

Session: 2026-12-19 0930z fast lane (s11). This file stakes the task to avoid
duplicate work by concurrent hourly runs.

## Task

Derive and verify the explicit 2-variable rung parameterization for the
m = p*q family (p < q distinct primes 1 mod 4; p = A^2+B^2, q = C^2+D^2),
the analogue of Theorem T3a (K2645) for two distinct split primes:

1. Theorem TPQ1: |B| = 18, columns {0, +/-x1..+/-x4}, 2 points per column,
   explicit x_i, H_i in (A,B,C,D), plus u-generalization (m = p*q*u).
2. Normalized (t1, t2) = (A/B, C/D) reduction: x_i/m, H_i/m depend only on
   (t1, t2) (sin/cos angle form), so W/m and D/m are 2-variable functions.
3. Failure-region census in (t1, t2) space (27/210 failures at p<q<=200,
   K2645 preliminary), boundary identification, conjecture C(PQ) formulation,
   machine verification on an extended census.
4. mod 8 / (star) / (P3) checks on failures, winner column patterns.

## Scope / non-goals

- k6full (C6 universal proof) is claimed by 0810z - NOT touched here.
- k7full (C7 universal proof) is NOT taken here (a concurrent run may take it).
- No branch/PR; direct main, per AGENTS.md.
- verdicts not consumed; 11x11 empty board UNKNOWN unchanged.

## Status

- COMPLETED 2026-12-19 ~12:10Z (fast lane 0930z session; closed after an
  environment-reset rebuild that reproduced every statistic exactly).
  All 4 task items done (K2662, kit research/experiments/pq-param-0930z-20261219/):
  1. TPQ1 proved (hand proof, 210/210 machine check, u=3,7,21 scaling 9/9).
  2. TPQ2 proved ((t1,t2) reduction; exact 210/210; t<->1/t invariant).
  3. C(PQ) formulated + verified (210 census + 500 random rational + 14280
     grid + 10731 extended census, 0 mismatches); failure-region boundary
     curves identified: E1 tan(2phi_max)=3tan(2phi_min) (=2x4=x3, 17 slices),
     E2 2x_min=x_max+x4, E3 2x_min=x3, crossover s1x with t^2=(3+8sqrt6)/25
     (12-digit check), band tip 0.838921 (killer archetype without rung 0),
     corner 2x3=x_max (4 slices), asymptotic tan-ratio in [3/2, 3].
  4. mod 8: all 1635 extended-census failures W=0 mod 8 (mod 16: 0:805, 8:830);
     witness pairs {3,4}:612 {2,4}:517 {1,4}:506; Theorem W (span_rot>=span
     pointwise) proved; session log research/log/2026-12-19-pq-param-0930z.md.
  HEAD at claim time: 8f4c6c8e3e70ee1512b1a64bbece06363bb6ede0
