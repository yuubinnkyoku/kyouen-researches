# Claim (1500z, fast lane s11): cc9-tangency - exact Sturm determination of the k=9 CC tangency candidate near cot(7pi/32)

Session: 2026-12-19, fast lane s11, immediately after the k10bounds closure
(K2667, commit b23df4b3). This file stakes the task to avoid duplicate work
by concurrent hourly runs.

## Task

The k9prelim CC9 census (K2663, outputs/k9cc.json) found 48 crossings of
W = 2|H_i| and exactly ONE tangency candidate: i = 1, t ~ 1.2185
(g_rel ~ +1.14e-4, local minimum of W - 2|H_1| with the same sign on both
sides, i.e. W > 2|H_1| near-touch). K2666 noted the candidate does not
persist at k=10; the k=9 side determination was left open (next-task
list of the k10prelim and k10bounds logs). Resolve it EXACTLY:

1. bracket: the candidate sits strictly between the two adjacent i=1
   crossings t = 1.192470496... (W<2H below) and t = 1.243637385...
   (W>2H below); certify the rational sub-stretch
   [477/400, 3109/250] = [1.1925, 1.2436];
2. method: W(t) = min over W-candidates, and every candidate value is
   |X_u(t) - X_v(t)| (pair xspan) or |Y_u(t) - Y_v(t)| (window yspan) for
   point indices u != v (extreme-pair decomposition, K2663 validate).
   Therefore W(t) > 2|H_1(t)| on the bracket follows if
   (X_u - X_v)^2 - 4 H_1^2 > 0 and (Y_u - Y_v)^2 - 4 H_1^2 > 0 on the
   bracket for ALL C(38,2) = 703 pairs;
3. two-tier exact certification per pair: (tier 1) rigorous grid +
   Cauchy derivative-bound filter (exact integer arithmetic); (tier 2)
   exact Sturm root count in the bracket for the pairs that fail tier 1;
4. verdict: if all pairs pass, the tangency candidate is an exact
   NEAR-MISS (no touch, no hidden double root), and the i=1 crossing
   count 5 is exact within the bracket; if some pair has a root, isolate
   it exactly (double root = true tangency, identify its algebraic form);
5. supporting exact spot check at the float candidate t = 1.2185
   (exact integer W, D, 2|H_1|, gap).

## Scope / non-goals

- NOT claimed: certification of the 48 CC9 crossings themselves (a full
  k9 CC boundary certification is a separate task); k9full; 11x11.
- No branch/PR; direct main, per AGENTS.md.
- K number assigned at closure time after a fresh main check.

## Status

- IN PROGRESS as of the 1500z session (same session, right after the
  k10bounds closure).
