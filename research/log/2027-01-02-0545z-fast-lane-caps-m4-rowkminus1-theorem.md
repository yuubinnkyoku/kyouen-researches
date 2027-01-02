# 2027-01-02 0545z fast lane: caps m4 row k-1 universal closed-form theorem (K8500, proved)

Closes the K8496 next-candidate #1 ("row k-1 tie identity for all
k: derivable from the P/S structure?") with a full universal proof,
and explains five published finite observations at once.  Kit
`caps-m4row-rowkminus1-theorem-20270102`: 478,353 checks, PASS,
~1m45s, rerun byte-identical, tamper 7/7 internal + 2 external
(both caught at P0 by blob pins), published-engine cross-check
through the blob-SHA-pinned T35 module and the K8494 anatomy json.

## Headline results (all hand-proved universal claims; kit
machine-verifies on recorded grids)

1. **Lemma A (lead law), all a>=6, 1<=t<=a-1**: published NumL
   (K8406) has x^a coeff 0 and x^{a-1} coeff exactly 3·t^a·(a-5)
   (e_1 bookkeeping: bracket 4e_1(b1)−2e_1(b3)−2e_1(b5)+t(a−1) =
   3t(a−5)); W lead t^{a−t}; hence lead(Q_t)=3·t^t·(a−5) for ALL
   a>=2 by K8423 DIV-UNIV.  Generalizes the T31/T35 kit G1 pins.
2. **Theorem ROW-KMINUS1, all k>=3, a>=k+1**:
   P_{k−1}(a)=3k^k(a−5), S_{k−1}(a)=3(k−1)^k(a−5) (s^{k−1}
   extraction: P=lead(Q_k), S=(k−1)·lead(Q_{k−1})).
3. **C1 tie identity with the exact base-free value**:
   t_{k−1,0}=t_{k−1,1}=((k−1)/k)^k at EVERY base (both families
   linear in a with common root 5, S=μ_k·P).  This is the
   universal version of K8496 F3 (8/8), K8498 (11/11), K8499
   (15/15) and prelims k=36..44, and explains the base
   invariance mechanically.
4. **C2**: ncP/ncS row k−1 = [3k^k(B−5), 3k^k, 0..] /
   [3(k−1)^k(B−5), 3(k−1)^k, 0..] at every base (nonzero law
   (k+1)−i at i=k−1, universally).
5. **C3 failure criterion + no-tie lemma**: row k−1 fails
   (nbad=3) iff k^(N+k−1)<(k−1)^(N+k); equality k^(M−1)=(k−1)^M
   has no integer solutions for k>=3 (gcd argument), so both
   threshold positions flip at the same N at every base.
6. **C4 row k−1 exit law + THRESH-FLIP reinterpretation**: row
   k−1 fails exactly on N<=a0(k)−k−1=NEXP−1, first passes exactly
   at NEXP=a0(k)−k at EVERY base B>=6, count exactly 3 throughout.
   The published THRESH-FLIP conditions ARE the row k−1
   fail/pass pair (M=N+k substitution).  Universalizes the K8494
   anatomy observation (8/8 kits) and the terminal-3-run END +
   count of the k=38..44 prelim logs.
7. **C5 one-condition a0**: a0(k)=min{A: k^(A−1)>(k−1)^A}
   (ψ strictly increasing with ratio k/(k−1), so the first
   THRESH-FLIP condition is implied by minimality of the second).

## Kit verification

P0 provenance (t35 script blob 3f36104f… + K8494 anatomy json blob
707dcae7… + engine regression), G1 Lemma A (662 grid points,
independent full-length engine vs published module, 0 mismatches),
G2 closed forms (783 points, k=3..45), G3 Newton rows + tie value
+ base sweep (k=28..45, canonical a0−2 plus 89/100/a0−17/a0+13/
a0+28/200), G4 failure-set law two paths per (k,N) + boundary
equivalences + no-tie + C5, G5 published cross-validation (K8494
8/8 kits row k−1 exit=NEXP=a0(k)−k; prelim literals k=41 run
[105,109], k=44 run [117,120], both ending at NEXP−1 with count 3),
G6 tamper 7/7 internal + external (t35 blob tamper exit 1 at P0;
entrans json tamper exit 1 at P0; restored run byte-identical).
a0(k) matches the published series (…,156,160,165,170).

## NOT claimed (next candidates)

- Table-level first-pass law (ALL rows pass at NEXP) would need
  every other row's threshold <= mu_k; other rows' anatomy remains
  finite observation.  This is the natural next target: the row
  k−1 side is now universal, so the table law reduces to a
  threshold-dominance statement.
- Terminal-run START (second-to-last row's exit) not universal.
- k=45 en-scan prelim (watch items in the k=44 prelim log:
  f(55)=10 or 9, head row 4th consecutive at 10 or drop, band
  break width 4→5, a0(45)=170 first pass 125) not started this
  run; deferred to the next fast-lane execution.

## Limits

Universal claims are hand-proved; the kit machine-verifies on the
recorded grids only.  T-FACTOR exactness for ALL a>=2 is cited
from K8423 (proved) and re-verified on the grid.  check.py/
build.py not run (PC unreachable, scheduled task); generated-area
rebuild deferred to integration.  11x11 empty board UNKNOWN;
verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's
prerogative.
