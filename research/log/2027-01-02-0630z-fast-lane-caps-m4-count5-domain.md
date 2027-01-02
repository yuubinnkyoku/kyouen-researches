# 2027-01-02 0630z fast lane: caps m4 row k-3 count-5 domain (K8506, proved) - the h3 cubic closes the K8505 D5b gap

Seventh deliverable of this fast-lane execution (after K8505
3bbcdd5b; session also saw K8503 9c67b020, predictions 2c8b43ab,
misere K8504 6f345f56e, K8502/K8499/K8500 xchecks by the parallel
lanes).  Completes the one gap the K8505 row k-3 theorem left
open: the base-dependent inequality r(N3-1) < t_0(B) behind
"count exactly 5" - the row k-3 analog of the K8503 count-4
domain.

## Headline results

1. **C9 (count-5 domain; per k universal in B)**: under the row
   k-3 sign conditions (ncP[k-3][0..3] > 0) and the increasing
   chain (both machine-verified at EVERY base B0inc(k) <= B <=
   1500, k=7..45, 57,438 points), count exactly 5 on [1, N3(k))
   <=> h3_k(B) = S_{k-3}(B) - r(N3-1) P_{k-3}(B) > 0, STRICT
   (at h3 = 0 the top step N = N3-1 has count 4, not 5).
2. **Lead positivity universal in k**: the cubic's lead is
   alpha_S - r(N3-1) alpha_P = alpha_P (t_{k-3,3} - r(N3-1)) > 0
   by minimality of N3 + the K8505 D4 no-tie lemma - the same
   mechanism as K8503's 2 alpha_P (t_2 - r(N2-1)) > 0.
3. **Single-crossing structure (machine, k=7..45)**: per k the
   cubic has ONE in-domain sign change B3(k) (k=7,8: none),
   h3 < 0 strictly before, h3(B3) > 0, h3 > 0 on [B3, 1500],
   and h3' > 0 on [B3, inf) by exact quadratic root analysis -
   so h3 > 0 for ALL B >= B3(k) and count-5 holds for EVERY
   base B >= max(B3(k), B0inc(k)), failing for
   B0inc(k) <= B < B3(k).
4. **B3 table (k=7..45)**: 8, 9, 11, 47, 16, 15, 21, 17, 20,
   27, 51, 21, 23, 24, 26, 26, 27, 70, 43, 36, 33, 95, 43, 36,
   64, 41, 97, 44, 89, 44, 64, 44, 52, 82, 47, 53, 67, 125, 51.
   Max 125 at k=44; no monotonicity - but far milder than
   K8503's B1 (max 702 at k=23): the first quantitative
   row-to-row comparison of count-domain roughness.
5. **Canonical census**: h3_k(a0(k)-2) < 0 exactly for
   k = 10, 17, 28 = B3(k) > a0(k)-2 - precisely the three
   canonical count-5 failures of the K8505 D5b census; dips
   {10: {9:2}, 17: {27:3}, 28: {61:3}} reproduced by direct
   engine evaluation and matching the published K8505 report
   fields (g6/g9) exactly.  The k=28 dip is the published K8494
   anomaly (61,25):3 (canonical base 90 < B3(28) = 95).
6. **Below the chain domain (recorded)**: k=7 bases 8..17 (below
   B0inc(7)=18) show the equivalence still holding empirically,
   with exit == N3 everywhere except the domain edge B=8
   (exit = 4 > N3 = 3); k=9's crossing neighborhood B=10 (below
   B0inc(9)=11) has the chain intact, so its gate is full.

## Method notes

- Discovery path: the K8505 D5b census showed all three
  canonical failures are single LAST-STEP dips at N = N3-1,
  which pinned count-5 to the one binding inequality
  r(N3-1) <= t_0(B) and suggested the h3 cubic; the sign scan
  then showed at most one in-domain crossing per k, and the
  derivative's quadratic root analysis promoted "positive to
  1500" to "positive for all B >= B3(k)".
- One convention subtlety recorded: the equivalence is STRICT
  (h3 = 0 gives count 4 at the top step, because the boundary
  indicator [r <= t_0] counts j=0 but s_0 = 0 is not < 0);
  no integer-B zeros of h3 occurred anywhere in the scanned
  range (strict signs on both sides of B3).
- Kit design lesson: exit == N3 is a chain-domain theorem; at
  k=7 B=8 (domain edge, chain broken) exit = 4 != N3 = 3.  The
  first kit draft required exit == N3 at every probe and failed
  in 0.9 s; the fix records below-chain bases instead of
  claiming them.

## Kit verification

Kit `caps-m4row-count5-domain-20270102`: P0 provenance (blob
pin + published K8505 report PASS re-check), G1 lead positivity
+ closed-form cross-check, G2 B3 structure (cubic fit
reproduction, single crossing, strict signs, exact derivative
analysis), G3 equivalence count-5 <=> h3 > 0 at ~8 probed bases
per k (engine, exact arithmetic; chain-domain probes also gate
ncP > 0, chain, exit == N3; canonical/B3-1/B3 probes direct with
chain status recorded), G4 canonical census + dips + published
K8505 report cross-check, G5 ncP > 0 and chain at every base
B0inc(k) <= B <= 1500 (57,438 points; extends K8505's
[B0inc,199]), G6 tamper 5/5.  173,692 checks ALL PASS, rerun
byte-identical, ~37 s.

## Watch items (falsifiable)

- k=46 table, row 43: if B3(46) > a0(46)-2, the canonical
  count-5 fails there (first live test beyond k=45).
- B3(k) closed form or all-k bound: open; the cubic's
  coefficients are explicit rational functions of k (K8505
  Taylor table + r(N3-1)), so symbolic analysis is in principle
  possible.
- Lemma D / x^{t-4} (row k-4, quartic families): the next rung
  of the ladder; the count-6 domain analog would then be a
  quartic h4.

## Limits

C9's equivalence is per k universal in B under the stated
conditions (machine-recorded for B0inc(k) <= B <= 1500); B3
values are per-k machine computations for k=7..45; the
single-crossing structure is per-k (only lead positivity is
universal in k); bases below B0inc(k) are recorded, not
claimed (k=7 B=8 has exit > N3).  check.py/build.py not run (PC
unreachable, scheduled task).  11x11 empty board UNKNOWN;
verdicts NOT consumed; WIN/LOSS adjudication is the chain
owner's prerogative.
