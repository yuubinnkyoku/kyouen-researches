# 2027-01-02 0430z fast lane: caps m4 en-scan threshold k38 pre-publication kit + K8498 (second deliverable)

Second deliverable of the 0430z fast-lane session (caps m4 row).
Extends the K8490/K8491/K8492/K8495/K8497 threshold program to k = 38
BEFORE any T38-EXACT kit exists (T36/T37 kits still unpublished at
04:41Z; the k = 38 en_scan table has never been published in any
form), and adds the first systematic BASE-SENSITIVITY study in the
program.  Kit `caps-m4row-enscan-threshold-k38-20270102` (15297
checks, ALL PASS ~50s, rerun byte-identical, tamper 10/10 internal +
external script tamper exit 1) + K8498 + this log.

## What was run

The published T35-EXACT kit (K8493, 79e42333) was imported
main-guard-safe from the pinned published bytes (blob SHA 3f36104f…,
published output ALL PASS required).  The k=38 G-decomposition
objects were built with the published S-side convention (11th
consumption, mult power = divisor = 37):
R_38(a,s) = 37^37 Q_38(a,(a-37+s)/37) and
R_37'(a,s) = 37^37 (s+1) Q_37(same substitution).  Integrality, the
bivariate identity, and deg_a validation passed on the first attempt.
Construction: apts 50..88, spts 50..87, base 135 = a0(38)-2, window
N = 55..99 (K8497 convention; a0(38) = 137 re-derived in-kit by
THRESH-FLIP, together with a0(39) = 142).

## Results (all exact, finite, machine-checked)

1. **k=38 table, first time in any form**: threshold model vs
   direct exact scan, ZERO mismatches (N = 55..99, 688 bad entries,
   first pass 99 = a0(38)-38; the a0-k first-pass law extends:
   92, 95, 99).
2. **G6 row-0 truncation soundness proved for the future T38 kit in
   advance**: LP > 37*LS (349/342 bits) implies top39(N) > 0 for ALL
   N >= 1, so the future kit's 38-point row-0 scan is
   verdict-equivalent to the true 39-point certificate for every
   N >= 1.  The T38 kit can consume this; no erratum will be needed.
   G6 pattern now 4-for-4 (k = 35..38).
3. **The 49-k band-start law breaks at k = 38, cleanly**: f(55) = 12
   != 11 = 49-38 (the law held exactly three consecutive k).  Row 11
   has ZERO thresholds above r(55) and is clean on the whole window,
   so the break is robust; f(55) = 50-38.  Start gap returns to 2
   (series 3, 2, 1, 2): the monotone decrease breaks.
4. **k=37's marginal band head does not recur**: row 12 re-enters as
   a full staircase row (count 28 = 40-12, 27 thresholds above
   r(55)); the N=55 failing set is a perfect staircase 40-i on rows
   12..37.  The k=37 marginal head was transient.
5. **Census**: violations rows 23..36, jmax = k-i, lo(38) = 23 =
   lo(37): the +1/k lo trend stalls and the [k-14,k-2] band law
   breaks AT THE CANONICAL BASE -- but marginally (row 23 near-tie,
   gap(t_15,t_0) ~ 2.2e-4; flips to jmax=0 at bases <= 105).  Unlike
   the f(55) break, this one is base-relative.
6. **Base sensitivity (first systematic study in the program)**:
   - k=38 verdict/exit plateau at bases 90..200 (identical failing
     row sets and exit tables); count diffs confined to the four dip
     points, drifting monotonically with the base (pinned per base);
     bases 60/70/80 shift early-N verdicts (pinned).
   - The lo-row is a base-drifting near-tie at EVERY k = 35..38
     (flip points pinned: k=35 at base 121, k=36 at bases 100 and
     200, k=37 at bases 90 and 137, k=38 at base 110).  The
     published lo(k) series is canonical-base-relative.  This
     refines, and does not contradict, K8497's k=36 base-robustness
     claim (which held at bases 100/126/128; the k=36 flips sit at
     bases 80/90 and 200).
   - Mechanism: lo(k) is the t_0-vs-top-of-support crossover row;
     gap(t_jmax,t_0) < 1e-3 at k = 35..38 (4.7e-6, 2.8e-4, 5.0e-4,
     2.2e-4; exact Fractions recorded).
   - The tie identity t_{37,0}==t_{37,1} is base-INVARIANT (14/14
     sweep bases).
7. **Anatomy**: identical stalls 14, incl. the FIRST-EVER window-
   start stall (N=55) and the (97,98) degenerate pair {37:3} with
   exit 99 (even-k pair type; parity alternation 7th consecutive k);
   deviant stalls 4 (new program record); dips (62,14):-11,
   (67,16):-15, (85,26):-9, (89,29):-2 all at N = exit-1; the dip
   rows LEAVE the band head for the first time (head row 12 clean;
   dips at dec rows 14,16 and inc rows 26,29); no other anomalies.
8. **Two-reading census**: j0-early {26,29} (7 -> 9 total);
   transition band [21,24] width 4 (second ever); split iff anomaly
   bijection 4/4 (doubled from 2/2), j0-early subtype 2/4; tie
   identity 11/11.

## Series updates (finite observations)

- identical stalls k=28..38: 0,2,4,4,7,5,10,9,12,14,14; deviant:
  1,0,0,1,0,3,0,3,2,1,4 (record).
- f(55): 48-k (k<=34), 49-k (35..37), 50-k (38).  Watch: f(55) at
  k=39 = 11 or 12 decides whether the shift constant increments
  every ~3 k.
- start gap: 3,2,1,2.  lo(k) canonical: ...,22,23,23.  Transition
  width: ...,4,3,4.  a0(k): 123,128,132,137,142.

## Coordination notes

- The 0245z sibling lane is preparing the T36-EXACT kit (three
  prelim logs published: 101de35e, 46b4500a, 7d1e1c6f).  When the
  T36/T37/T38 kits appear, they can consume the G6 lemmas proved
  here and in K8497 (no erratum needed), and their en_scan tables
  must match the model_table dumps published in K8497 (k=36/37) and
  here (k=38).
- K8496 remains double-numbered on main (lattice b7f6f650 vs jmax
  63012e53); the newer (jmax) is the renumbering candidate at
  integration (recorded in the 0430z log too).
- k=39 watch items: a0(39)=142 (exact, re-derived here); f(55) = 11
  or 12; lo(39) and whether the k-14 band law stays broken at the
  canonical base; whether the near-tie mechanism persists.

## Limits

All k=38 results are finite exact computations; the band-start
shift, lo stall, base plateau, near-tie mechanism and series are
observations, not universal claims.  The G6 lemma is proved for the
k=38 objects only.  The T38-EXACT kit remains the owner of the
universal proof.  check.py/build.py not run (PC unreachable); the
generated-area rebuild is deferred to integration.  11x11 empty
board UNKNOWN; verdicts not consumed.
