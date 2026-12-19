# Claim (1515z, fast lane s11): intfail - integer failure scheduling across the k-ladder

Session: 2026-12-19 1515z fast lane (s11). This file stakes the task to avoid
duplicate work by concurrent hourly runs.

## Task

k10bounds log next-task 5: the theoretical side of the FIRST integer failures
in the ladder (k=10, t in {2,3,6}, K2666). Plan:

1. Exact census of integer-t failure points (k, t) over the k-ladder
   (k = 1..K_MAX, t = 2..T_MAX, exact integer arithmetic on the Tka model
   z_j = (t-i)^(2k-j)(t+i)^j, extreme-pair W/D evaluation, no floats).
2. Identify the scheduling pattern (which k does an integer t first fail at,
   monotonicity in k, role of the factorization of t^2+1).
3. Conjecture the general rule; connect to Theorem CG (K2664), the TIE
   trigonometry (K2656) and the cot lemma where possible; prove what closes,
   and clearly label the rest (conjecture / finite support).

## Scope / non-goals

- k10full / k9full (next-tasks 1-2) NOT taken here; cc9-tangency (task 4) is
  claimed by 1500z; pq-switch-tip claimed by 1045z.
- No branch/PR; direct main, per AGENTS.md.
- verdicts not consumed; 11x11 empty board UNKNOWN unchanged.

## Status

- IN PROGRESS as of 11:15Z.

- CLOSED 2026-12-19 (1515z session): kit `research/experiments/intfail-1515z-20261219/`
  + K2669 (Theorem TT: same-side pair-structure tie biconditional, proved) +
  K2670 (census k<=48 t<=300 + k=2 structural account + K2666 record
  correction, computed) + log `research/log/2026-12-19-intfail-1515z.md` +
  K2666 correction relation. Census extended with 4 new sparse failures
  ((43,27),(44,3),(44,14),(46,29)); Theorem TT proved (8,832-case machine
  check, 0 mismatch); k=2 threshold 2+sqrt(5) re-derived exactly from
  structure theory (staircase vs pair crossing H0+h2 = 2x2).
