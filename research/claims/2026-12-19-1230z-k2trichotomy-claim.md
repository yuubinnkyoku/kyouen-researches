# Claim (1230z, fast lane s11): k2trichotomy - universal proof of the k=2 winner trichotomy

Session: 2026-12-19 1230z fast lane (s11). This file stakes the task to avoid
duplicate work by concurrent hourly runs.

## Task

K2670 next-task (a): the k=2 winner trichotomy universal proof. The K2670
k=2 structural account (W = min(2x_2, stair), D = pair-structure value,
crossing H_0+h_2 = 2x_2 at t = 2+sqrt(5)) is grid-verified only
(C(10,5) = 252 subsets x 363 rational spots + 296 integers). Plan:

1. Full critical decomposition of the k=2 model (10 points, Tka K2649):
   sign regions of |Re z_r|, |Im z_r| in t > 1, all 252 5-subsets grouped
   into span-function classes, all pairwise winner comparisons as
   polynomial roots (K2652 walk method), Sturm-exact.
2. Prove universally over real t > 1: W(t) = min(2x_2, stair(t)) and
   D(t) = the pair-structure value (piecewise, certified breakpoints);
   classify the 12-ish structure classes by symmetry.
3. Corollary: Theorem F (k=2 failure iff t > 2+sqrt(5)) re-derived as a
   machine-checked corollary of the trichotomy (independent of the original
   proof), plus the gap region [2+sqrt(3), 2+sqrt(5)) as
   structure-tie-without-failure, now universal.
4. If time permits: K2670 next-task (b), the (T1)(T2)-prefilter census
   extension (k <= 60, t <= 500), with the soundness scope clearly labeled
   (prefilter is a candidate filter; exact WD on all candidates; full-WD
   cross-check on the published k <= 48, t <= 300 range).

## Scope / non-goals

- k9full / k10full (k10bounds next-tasks 1-2) NOT taken here; k6full
  claimed by 0810z; cc9-tangency claimed by 1500z; both in flight.
- No branch/PR; direct main, per AGENTS.md.
- verdicts not consumed; 11x11 empty board UNKNOWN unchanged.

## Status

- IN PROGRESS as of 12:33Z.

- CLOSED 2026-12-19 (1230z session): kit
  `research/experiments/k2-trichotomy-1230z-20261219/` + K2671
  (Theorem k2map, proved) + log
  `research/log/2026-12-19-k2-trichotomy-1230z.md`. Plan steps 1-3 DONE
  with a corrected statement: the K2670 W-formula turned out to be valid
  only on [1+sqrt(2), inf) (not all of t > 1) and the K2670 D-formula
  fails on (1, sqrt(3)) and (t_5, t_6); Theorem k2map is the corrected
  universal account (W: 6 pieces, D: 5 pieces, failure iff t >= 2+sqrt(5);
  Theorem F re-derived, gap region [2+sqrt(3), 2+sqrt(5)) theoremized).
  The 12-class symmetry reduction was not needed (the walk handles all
  252 subsets via 100/96 span classes). Machine-checked: 43 verified
  sub-intervals, deterministic two-run byte-identical, independent
  852-point validation 0 mismatches. Plan step 4 (census extension,
  K2670 next-task (b)) NOT done, remains open.
- ADDENDUM 2026-12-19 (1345z session): plan step 4 (K2670 next-task (b),
  census extension) DONE by the 1345z session: kit
  `research/experiments/intfail-census-k60t500-1345z-20261219/` + K2672
  (computation) + log `research/log/2026-12-19-intfail-rays-1345z.md`.
  Executed as a full exact census (no prefilter; exact WD on all 29,940
  spots): 518 failures (k=2 family 496 + sparse 22, 4 new:
  (50,16),(54,34),(57,36),(60,19)), all 518 TT winners; resonance-ray
  discovery: (11,7)-step families A=(13+11m,8+7m) (verified m=0..20,
  k up to 233) and B=(10+11m,6+7m) (m=0..11, k up to 131), plus the
  k/t~pi family (tie {k/2,k}); 44/44 out-of-range predictions verified,
  9/9 negative controls pass; exact R-label law via the sign of
  Im((t+i)^(2k-1)) (44/44), family A flips R=k-1 -> R=k right after
  (178,113) where (2k-1)/t = 355/113 (4th convergent of pi); window
  proposition W proved (tie existence in pi < 2k phi < pi + 2 phi; NOT
  failure); record correction to K2670 ("(46,29) first R < k" contradicts
  its own census: (10,2) has R = 7).

