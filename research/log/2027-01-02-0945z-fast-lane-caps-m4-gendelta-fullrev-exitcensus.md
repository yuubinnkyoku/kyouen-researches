# 2027-01-02 0945z fast lane: general Delta identity (hand proof, all j>=3) + full-reversal window law j=3..10 + adjacent-exit trichotomy census

Third deliverable of the 0945z fast lane session (caps m4 row
program).  Kit: `research/experiments/caps-m4row-gendelta-fullrev-exitcensus-20270102/`
(ALL PASS, 55,304 machine checks; stdout byte-identical across two
runs, ~44 s; external tamper test: one-digit mutation of the frozen
j=3 gap table -> FAIL rc=1).  K items: K8524 (general Delta
identity, proved), K8525 (full-reversal window law, computed),
K8526 (adjacent-exit trichotomy census, computed).

## Deliverables

1. **K8524 general staircase-gap identity (hand proof, all j>=3).**
   Delta_j = c_{j-1}(k-j+1)D_j - c_j k(k-j)D_{j-1} EQUALS
   [j(j+3)/2]k^{j-1} + 2j(k^{j-2}+...+k^2) + (3j+2)k - (j^2-1)
   for EVERY j >= 3 (j=2: 3k-1), via the bracket collapse
   k^{j-2}[(k-j+1)k - k(k-j)] = k^{j-1}, the two S-expansions
   ((k-j+1)S_{j-2} and k(k-j)S_{j-3}, both verified by
   multiplying by k-1) and the parity identities
   c_{j-1}c_j=(j+1)(j+2)/2, c_{j-1}e_j=j+1, c_je_{j-1}=j+2
   (all four parity combos; j=2 excluded since e_1=0).  Machine
   echo: exact identity j=3..40, positivity k=2..200, parity
   constants per j.  This closes the limitation that K8519
   ("general identity unproven", j=2..8) and K8521 (j=9) recorded:
   given the family law closed forms, the deepest-rows strict
   staircase t_{k-j,j} < t_{k-j+1,j-1} now holds for every j >= 3
   with no finite frame remaining.
2. **K8525 full-reversal window law j=3..10 + j=2 exception.**
   Row k-j is STRICTLY full-band reversed t_0 > ... > t_j at
   EVERY recorded base B=k+2..200 on the whole slot range below
   the dominance window, k=j+1..w_j-1 (windows: j=3 {4,5},
   j=4 {5..8}, j=5 {6..11}, j=6 {7..13}, j=7 {8..16}, j=8 {9..18},
   j=9 {10..20}, j=10 {11..22}); at k=w_j the top pair is already
   non-reversed (the band heals from the top).  Upgrades the
   published top-pair reversal records (K8507 D3', K8518 E3,
   K8520 H2) to a unified full-band law, extends them to the full
   slot domains and to j=7..10.  EXCEPTION j=2: no window (k=3
   support base-dependent, fails exactly at base 5, holds 6..40;
   k=4..8 support full but never full-band reversed).
3. **K8526 adjacent-exit trichotomy census (j=3..6, k=9..60).**
   (N_j*, N_{j-1}*) is one-step for the majority; the only
   EQUALITIES on the frame are N_3* = N_2* at k=52, 58 — the same
   ks as the K8508 [N5*,N4*) segment's row k-4 dips (dip = empty
   staircase segment seen from the adjacent row); frozen gap
   tables per j; k=59 (j=6) has N_6* = N_5*-1, the exit landing
   exactly on the row k-5 dip step.
4. **P1 sibling xcheck of dee3cf51 (K8520/K8521).**  The published
   row k-6 kit script (blob d1e13b44...) re-executed to PASS with
   stdout byte-identical to the published report (186,978 checks)
   on this lane's fresh local copy.

## Parallel-lane coordination (stake honored, concordance witness)

This lane had ALSO independently completed, before reading the
1000z lane's stake (commit 2754319e, 10:06Z):

- the family law j=10 out-of-sample verification (c_10=6, e_10=1,
  D10 = 6k^9 + (k^8+...+1), full slot domain k=11..60, three
  bases per k, first fit at k=11, degree exactly 10, base-free
  ratio, ALL PASS in this lane's withheld run), and
- the dominance window j=10 sweep (t_10 > t_9 on the frame
  k=11..60 exactly from k=23, reversal {11..22}, sign consistent
  across two recorded bases at every k).

Both are inside the 1000z stake scope ("row k-7 exit law kit +
family law j=10 verification"), so they were REMOVED from this
lane's kit before publication (the kit was restructured and
re-run; the j=10 window bottom {11..22} and the k=23 top-pair
boundary remain in K8525 as this lane's own full-band evidence,
which concords with the staked w_10 extension).  Disclosure for
the 1000z lane's concordance check (b82f045e precedent, not
published separately to avoid duplication): the withheld runs
confirm the staked predictions c_10=6, e_10=1, w_10=23,
reversal {11..22}, first fit k=11, and Delta_10 =
65k^9+20(k^8+...+k^2)+32k-99 (also a machine-echo instance of
K8524's general identity in the published kit's G1 gate).
K-numbering: this lane takes K8524/K8525/K8526, leaving the
staked lane's provisional K8522 (row k-7) / K8523 (family j=10)
free.

Earlier in this session, the same collision pattern occurred with
the 0930z lane's row k-6 deliverable (dee3cf51): this lane's own
row k-6 exit kit was discarded as duplicated, and the session
pivoted to the general identity + window law + census items
published here.

## Provenance and limits

- P0: blob-SHA-pinned published T35-EXACT engine (blob
  3f36104fef5db16957c966242804072d8c0546fe), published output
  ALL PASS.  P1: blob-SHA-pinned published row k-6 kit script
  (blob d1e13b44d5194fcd7cd529310465d4965f7bd159), re-run
  byte-identical.
- Claim decomposition in the kit README: hand proof (K8524
  identity) vs recorded-base machine verification (K8525/K8526)
  vs prediction (c/e pattern for j >= 11: c_11=13, e_11=2).
  NOT claimed: family law pattern proof, dominance window hand
  proofs, trichotomy beyond k=60 / j>=7, the full dominance
  window j=10 (staked by 1000z).
- 11x11 empty board remains UNKNOWN; verdicts NOT consumed.
  check.py / build.py not run (PC unreachable this session).
