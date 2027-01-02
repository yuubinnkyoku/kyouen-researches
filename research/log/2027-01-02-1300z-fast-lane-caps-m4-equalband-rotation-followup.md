# 2027-01-02 1300z fast lane: equal-band run structure follow-up (carrier rotation law)

Follow-up analysis on top of the published equal-band census
(K8541, commit 778b58e9). All equal/run data is the published
EXACT data; the analysis layer below is float-based and is
labelled heuristic where it is not a check. No new scan was run.

## The carrier rotation law (heuristic mechanism, checked against
## all published runs)

Define the local advance of the carrier fractional part
{A_{j-1}(k)}:

  alpha_j(k) := A_{j-1}(k+1) - A_{j-1}(k),
  eps_j(k) := alpha_j(k) - round(alpha_j(k)).

Since delta_j(k) = A_{j-1} - A_j varies on the O(beta/k) scale,
{A_{j-1}} advances per unit k by eps_j(k) (mod 1), and the equal
condition is {A_{j-1}(k)} > delta_j(k), i.e. membership in a
window of width 1 - delta_j = 1/N_j - beta_j/k + O(k^-2)
(K8540 Corollary C).

**L1 (crossing law, computed).** alpha_j(k) crosses each integer m
at k = 404/405 (m=6), 1097/1098 (m=7), 2981/2982 (m=8) — the
SAME pair of k for j = 3, 7, and 11 (spot-checked; alpha is
j-independent up to O(beta/k^2) because A_{j-1} - A_j = delta_j is
nearly constant in k), and the crossings sit at e^m (403.4,
1096.6, 2981.0). The carrier advance is alpha(k) ~ ln k: the
equal-band structure is a rotation with slowly increasing angle,
crossing integer advances at k ~ e^m.

**L2 (no-run law, computed on exact data).** No consecutive-equal
pair in the whole published census has |eps| >= 1 - delta_j
(0 violations; closest approach 0.0886 vs the window 0.0992 at
j=3, k=3257). Mechanism: a run of consecutive equals requires the
advance to be slower than the window width.

**L3 (run-length law, computed on exact data).** For every one of
the 41 published consecutive-equal runs, the length is predicted
by (1 - delta_j)/|eps_j(k_start)| with max error 0.9 (e.g. the
two length-6 runs of j=3: predicted 5.8 and 6.3; the length-4 runs
of j=4: 4.3 and 4.6; the length-3 runs of j=7: 2.2 and 2.3).

**L4 (sweep periodicity, heuristic).** On each side of a crossing
k ~ e^m, runs recur every ~1/|eps| steps ({A} sweeps through the
window once per wrap): observed for j=3 on the + side of e^8
(runs at 3028, 3072, 3101, 3125, 3162, 3221, 3257 with eps growing
0.0157 -> 0.0886, spacing growing 44 -> 36) and on the - side
(2724, 2760, 2803, 2820, 2840, 2862, 2889, 2930 with eps shrinking
0.0901 -> 0.0172, spacing growing 36 -> 41). Runs stop when
|eps| exceeds the window width 1 - delta_j (last j=3 run at
eps = 0.0886 < 0.0992; none after).

**L5 (why the ln-window count prediction errs, heuristic).** Near
a crossing, eps ~ 0: {A} stalls for ~sqrt(2 e^m (1 - delta_j))
steps (j=3 at e^8: ~24 steps). Whether the stall lands inside the
equal window is an O(1) phase accident per crossing. Every scanned
window [201, 4000] contains exactly two crossings (e^7, e^8), so
the first-order count prediction carries an O(10-point)
uncontrollable deviation per crossing — matching the published
+-25-46% errors of the ln-window heuristic (K8541 component 3).

## Falsifiable prediction for the next crossing (e^9 ~ 8103)

A scan to k >= 8200 should show, for every row j = 3..11, an
equal-run cluster straddling k ~ 8103 (crossing of alpha = 9,
j-independent): two sweep families with run lengths
(1 - delta_j)/|eps| on each side, and — for the row(s) whose stall
phase lands inside the window (probability ~ 1 - delta_j per row)
— a single long run of length up to ~sqrt(2 e^9 (1 - delta_j))
(j=3: up to ~40; j=9: up to ~16). The long-term lanes can use
this as a cheap post-processing target: equal points are exactly
{A_{j-1}} > delta_j, no dictionary queries needed.

## Status labels

- L1-L3: computed (float analysis layer on top of the published
  exact equal tables; the underlying equal/run data is exact and
  blob-pinned in 778b58e9).
- L4-L5 and the e^9 prediction: heuristic (mechanism reading, not
  a theorem; no equidistribution claim is made or needed).
- 11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
  adjudication is the chain owner's exclusive right.
