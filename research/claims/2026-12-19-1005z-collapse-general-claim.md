# Claim (1005z, fast lane s11): collapse-general - universal classification of k-ladder collapse points (W=D=0)

Session: 2026-12-19 1005z fast lane (s11). This file stakes the task to avoid
duplicate work by concurrent hourly runs.

## Task

Derive and machine-verify the closed-form classification of the collapse set
{t > 1 : W(t) = D(t) = 0} for the k-ladder model (Corollary Tka, K2649:
z_rung_r = (t-i)^(k+r)(t+i)^(k-r), r = 0..k, 4k+2 points), generalizing the
published per-k theorems COLLAPSE6 (K2655/K2657), COLLAPSE7 (K2658),
COLLAPSE8 (K2660) into one universal theorem over ALL k:

1. Theorem CG (hand proof + exact machine census): W(t) = D(t) = 0 iff
   t = cot(pi*a/b) with gcd(a,b) = 1, 1 <= a < b/4, and 2*(b/gcd(b,2)) <= k
   (i.e. b even and b <= k, or b odd and b <= k/2).
2. Corollaries: monotonicity of the collapse set in k; first appearance
   k*(b) = b (b even) / 2b (b odd) via the class {0, D, 2D} with multiplicity
   exactly 5; rational t never collapses (all 4k+2 points distinct for every
   integer class, via Olmsted's theorem); t=1 boundary multiplicity formula;
   winner-size-q generalization remark.
3. Machine verification: exact exponent-multiset census mod 4b (independent
   path, integer arithmetic only), closed-form classification, exhaustive
   crosscheck census == formula for k = 1..30 over the complete candidate
   space b <= 4k (both directions), published crosscheck k=6/7/8
   (sqrt3 / sqrt3 / {sqrt3, 1+sqrt2}) + K2658 t=1 note, exact radical
   identification of the anchor values, numeric third path, determinism.
4. Prediction for the in-flight k9prelim (1130z claim): k=9 collapse set =
   {sqrt3, 1+sqrt2} (2 points, same t values as k=8). k=10 adds
   cot(pi/10) = sqrt(5+2sqrt5) and cot(pi/5) = sqrt(25+10sqrt5)/5.

## Scope / non-goals

- NOT taken: k7full / k8full (universal C7/C8 machine proofs, heavy),
  k9prelim (claimed 1130z), k6full (claimed 0810z), PQ family (claimed
  0930z, closed 1000z as K2662), 11x11.
- No branch/PR; direct main, per AGENTS.md.
- verdicts not consumed; 11x11 empty board UNKNOWN unchanged.

## Status

- IN PROGRESS as of ~10:05Z. HEAD at claim time: 1dce20b9.
- K number: K2663 (K2662 taken by pq-param closure 95bae44f; re-verify at
  push time).
