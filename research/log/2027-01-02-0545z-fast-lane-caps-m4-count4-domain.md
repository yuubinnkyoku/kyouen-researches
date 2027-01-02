# 2027-01-02 0545z fast lane: caps m4 row k-2 count-4 domain (K8503, proved) - five canonical counterexamples close the K8501 gap

Fifth deliverable of this fast-lane execution (after K8500
f27c59a4b6, k45 prelim df7ac23e72, K8501+K8502 df16fa79).
Completes the one gap K8501 C5 left open: the base-dependent
inequality t_{k-2,0} >= r(N2(k)-1) behind "count exactly 4".

## Headline results

1. **C6 (count-4 domain, per-k universal in B)**: count exactly
   4 on the whole failing range [1, N2(k)-1] iff
   h_k(B) = S_{k-2}(B) - r(N2-1) P_{k-2}(B) > 0 (row sign
   conditions).  h_k is a convex quadratic (lead
   2 alpha_P (t_2 - r(N2-1)) > 0 by the K8501 C1 crossing), so
   count-4 holds for EVERY base B >= B1(k) and fails for
   k+1 <= B < B1(k), with B1(k) the unique in-domain sign change
   (machine-computed per k, single-crossing + constant positive
   second difference + strict increase past B1 verified).
2. **B1 table (k=5..45)**: B1(k) = k+1 (count-4 throughout the
   domain) except {6:13, 9:44, 14:64, 17:28, 18:149, 23:702,
   24:43, 28:64, 31:40, 33:68, 35:61, 40:52, 44:98}; max 702 at
   k=23, no monotonicity pattern.
3. **C8 (canonical census)**: at the canonical base a0(k)-2,
   count-4 FAILS for exactly k = 6, 9, 14, 18, 23 (top-of-range
   counts 1, 1, 2, 1, 1) - the first published canonical-base
   counterexamples to the count-4 observation - and the failures
   are exactly the k with B1(k) > a0(k)-2.  The published K8501
   G7 (18/18 for k=28..45) is thereby explained as the k-range
   where B1(k) <= a0(k)-2.
4. **C7 (exit law extension)**: exit == N2(k) at the canonical
   base for ALL k = 5..45 (41/41; up from K8501's 18/18), and at
   every other probed base (~6 per k: B1-1, B1, B1+1, B1+5,
   k+13, 2k+30).

## Method notes

- Discovery path: the count-4 domain emerged from extending the
  canonical census below k=28; the engine showed count 1 at
  N = N2-1 for k=23 (base 69) and k=18 (base 49), then the
  closed-form h_k reproduced and explained the failures.
- One measurement trap recorded: evaluating the K8501 closed
  forms OUTSIDE their domain (B < k+1) produces plausible-looking
  but invalid values (an early B1 scan used B=6,7,8 samples for
  k=23 and returned 356 instead of 702); all kit evaluations are
  in-domain and the kit states the domain explicitly.
- Environment reset occurred mid-session (local work area
  wiped); all previously published artifacts were already on
  main (fetch-back verified earlier), the blob-pinned T35 engine
  was re-fetched from main and its blob SHA re-verified
  identical (3f36104f...), and the kit3 run is post-reset.

## Kit verification

Kit `caps-m4row-count4-domain-20270102`: P0 provenance (blob
pin), G1 lead positivity k=5..45 with alpha cross-check, G2 B1
sign structure, G3 equivalence all4 ⟺ h(B) > 0 + exit == N2 at
~6 bases per k (engine, exact arithmetic) + ncP[k-2][0..2] > 0,
G4 census + five anomalies with exact top counts, G5 independent
reproduction of the published K8501 G7 range, G6 tamper 4/4.
205,213 checks ALL PASS, rerun byte-identical.

## Watch items (falsifiable)

- k >= 46: if B1(k) > a0(k)-2, the canonical table shows row
  k-2 with count < 4 at the top of its failing range (first
  check: k=46 table, row 44).  B1 is erratic (702 at k=23), so
  this is a real risk.
- Universal-in-k bound on B1(k): open, no visible pattern.

## Limits

C6 is per-k universal in B (lead positivity is the
universal-in-k part, from K8501 C1); B1 values are per-k machine
computations for k=5..45.  C7/C8 canonical-base statements are
machine facts for k=5..45.  check.py/build.py not run (PC
unreachable, scheduled task).  11x11 empty board UNKNOWN;
verdicts NOT consumed; WIN/LOSS adjudication is the chain
owner's prerogative.
