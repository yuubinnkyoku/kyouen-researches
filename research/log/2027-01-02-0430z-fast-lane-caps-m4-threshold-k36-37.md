# 2027-01-02 0430z fast lane: caps m4 en-scan threshold k36-37 pre-publication kit + K8497

Single deliverable of the 0430z fast-lane session (caps m4 row).
Extends the K8490/K8491/K8492/K8495 threshold program to k = 36 and
k = 37 BEFORE the T36/T37-EXACT kits are published, and forward-extends
the K8496 two-reading census (published 63012e53 at 04:33Z, k = 28..35)
to the same two k.  Kit `caps-m4row-enscan-threshold-k36-37-20270102`
(14539 checks, ALL PASS ~4s, rerun byte-identical, tamper 10/10
internal + external script tamper exit 1) + K8497 + this log.

## What was run

The published T35-EXACT kit (K8493, 79e42333) was imported
main-guard-safe from freshly fetched published bytes (blob SHA
3f36104f… pinned, published output ALL PASS required).  The k=36 and
k=37 G-decomposition objects were built with the published S-side
convention (9th/10th consumption, mult power = divisor = k-1):
R_k(a,s) = (k-1)^(k-1) Q_k(a,(a-(k-1)+s)/(k-1)) and
R_{k-1}'(a,s) = (k-1)^(k-1) (s+1) Q_{k-1}(same substitution).
Integrality, the bivariate identity, and deg_a validation all passed
on the first attempt at both k (the convention's 11th year of
reliability continues).

## Results (all exact, finite, machine-checked)

1. **k=36**: threshold model vs direct exact scan, ZERO mismatches
   (N = 55..92, 500 bad entries, first pass 92 = a0(36)-36; a0(36)=128
   re-derived in-kit).  Every literal recorded in the published prelim
   log 101de35e matches exactly: degenerate pair N=91/90 both {35:3},
   tail staircase N=85..89, N=55 staircase rows 13..35 counts 25..3
   totalling 322, anomalies (56,13):22 and (83,28):8.  Third-party
   verification of the prelim; the independent path is the K8490 model.
2. **k=37 (never published in any form)**: model vs direct, ZERO
   mismatches (N = 55..95, 591 bad entries, first pass 95 = a0(37)-37,
   confirming the 7d1e1c6f NEXP forecast by two paths; a0(37)=132
   re-derived).  Solo type at odd k (N=94 {36:3} alone), extending the
   pair/solo parity alternation to SIX consecutive k.
3. **G6 row-0 truncation soundness, proved for BOTH future kits in
   advance**: LP > (k-1)*LS (k=36: 325/318 bits, k=37: 337/330 bits)
   implies top_{k+1}(N) > 0 for ALL N >= 1, so the future kits' k-point
   row-0 scans are verdict-equivalent to the true (k+1)-point
   certificates for every N >= 1 (finite scans agree on the whole
   windows).  The T36/T37 kits can consume this; no erratum will be
   needed.  (The G6 pattern is now 3-for-3 across k = 35/36/37;
   K8495's worry that it "always recurs at row 0" is confirmed as a
   stable design constraint.)
4. **K8496 two-reading extension**: F1 VALUE band [lo(k),k-2] extends
   with lo(36)=22, lo(37)=23 (series k=28..37:
   20,19,19,19,20,20,21,21,22,23), jmax=k-i on the whole band;
   F2 j0-early rows {28} (k=36) and {31} (k=37), 5 published -> 7
   total; F3 regime map within failing rows holds at both k
   (strictly-decreasing from f(55), strictly-increasing ending exactly
   at k-2, tie identity t_{k-1,0}==t_{k-1,1} now 10/10), and the k=36
   transition band has WIDTH 4 - the first ever (published series
   0,1,2,3,3,3,3,3 -> ...,4,3); F4 split-exit-bundle iff count-anomaly
   bijection holds 2/2 at each new k (k=36 {13,28}, k=37 {12,31}),
   j0-early a 2/4 sub-type.
5. **Band-start correction (my own reading error caught in-session)**:
   the 48-k band-start law is NOT healed at k=36 - f(55)=13 vs 48-36=12.
   The shifted value f(55) = 49-k holds for THREE consecutive k
   (14, 13, 12 at k = 35/36/37).  Start gap series 3 -> 2 -> 1.
6. **k=37 MARGINAL BAND HEAD (new structure)**: the failure band at
   N=55 is rows 12..36, but head row 12 enters marginally - count 3
   (only 2 thresholds above r(55)), exits immediately at 56, and sits
   24 below the staircase standard 27: a dip of -24, the deepest ever
   recorded in the en_scan program (previous record -9, k=35 row 23,
   K8495).  Row 11 (the 48-k prediction) is clean on the whole window.
   First observed band head that enters marginally instead of at full
   staircase depth.  Watch item for k=38: does the marginal head
   recur, and where does the full staircase start?
7. **Series updates**: identical stalls k=28..37:
   0,2,4,4,7,5,10,9,12,14; deviant: 1,0,0,1,0,3,0,3,2,1.  ncP laws
   (nonneg / prefix support / nonzero (k+1)-i) hold at both k, row 0
   read in its true (k+1)-point form.

## Collision / coordination notes

- The 0400z sibling lane published the jmax two-reading census
  (K8496, 63012e53, 04:33:06Z) while this session was computing.  The
  kit was reframed BEFORE publication to extend K8496 rather than
  re-discover the band structure; the D gates (A8/B7) use K8496's
  exact VALUE/EXIT-N definitions (exitN(t) = max{N in window :
  r(N) < t}) so the series extensions are like-for-like.
- **K8496 is currently DOUBLE-BOOKED on main**: the lattice lane
  published K8496-lattice-angular-progression-square-cap (b7f6f650,
  04:21:48Z) first, then the jmax census published
  K8496-caps-m4row-jmax-two-reading-census (63012e53, 04:33:06Z).
  Per AGENTS.md the newer item is the renumber candidate at
  consolidation.  This session takes K8497 (verified free at push
  time: latest items are the two K8496s; the n11-30645 commits
  a2ab5f4c/0aa015e5/d306cfc8/02b8b91d carry no K items).
- T36-EXACT (sibling 0245z lane) was NOT yet published at push time;
  if it lands, its en_scan_base126 table should match this kit's
  model_table_36 dump exactly (and the T36 kit can consume the A7 G6
  lemma for its row-0 design, per the K8495 precedent).

## Session notes

All computation ran from the PUBLISHED T35 kit bytes fetched fresh from
main (no unreproducible local state).  The kit needs only <repo_root>
with the published t35 script+output.  check.py/build.py not run (PC
unreachable, scheduled task); generated-region regeneration deferred
to integration.  11x11 empty board UNKNOWN; verdicts NOT consumed;
WIN/LOSS adjudication is the chain owner's prerogative.

Next candidates for this lane: (1) k=38 forward peek (lo(38)=24?
marginal head recurrence? transition width?) once a0(38) is
exact-confirmed; (2) the marginal-head mechanism (why row 12's
threshold distribution is compressed - a threshold-table dissection of
row 12 vs row 13); (3) theoretical explanation of the 49-k band-start
shift and the start-gap series 3,2,1.
