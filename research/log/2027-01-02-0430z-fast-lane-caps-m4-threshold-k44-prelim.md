# 2027-01-02 0430z fast lane: caps m4 k44 en-scan prelim (eighth deliverable, finite observations)

Pre-publication prelim for k = 44 of the K8490/K8491/K8492/K8495/
K8497/K8498/K8499 threshold program, BEFORE any T44-EXACT kit exists.
All numbers below are exact-arithmetic (Fraction / integer)
computations against the published T35-EXACT engine (blob SHA
3f36104f…, published output ALL PASS); the k=44 en_scan table has
never been published in any form.  Two independent paths agree with
ZERO mismatches on the whole window.  No kit yet: this log pins the
measurements for the future k=44 kit.  It tests the k=44 watch
items left open by the k=43 prelim (2c778e39).

## Headline results (exact, finite)

1. **a0(45) = 170** (first computation; THRESH-FLIP re-derivation,
   with minimality scan).  a0 series: ..., 156, 160, 165, 170.
2. **k=44 table, first time in any form**: model vs direct, ZERO
   mismatches, N = 55..121, 1414 bad entries, first pass
   121 = a0(44) - 44.  The a0-k first-pass law extends to TEN
   consecutive k: 92, 95, 99, 103, 106, 110, 114, 117, 121.
3. **f(55) = 10 = 54-k: the C-alternation prediction FAILS** (the
   k=43 log predicted a stall at C=53; C incremented to 54).
   C series: 49, 50, 51, 51, 52, 52, 53, 54 -- since k=39 the
   steps are +1, 0, +1, 0, +1, +1: no simple alternation.
   f(55) series k=34..44: 14,14,13,12,12,12,11,11,10,10,10 (the
   head row stays at 10 for a THIRD consecutive k, all as full
   staircase rows 44-i / 45-i / 46-i, base-robust).
4. **Head mode clean**: row 10 exits at 58 holding 36 throughout
   (no head dip).  Head-mode catalog: entry-marginal (37), clean
   (38), late collapse (39), immediate collapse (40), clean (41),
   entry-marginal (42), full+immediate dip (43), clean (44).
5. **Identical stalls 29 -- NEW PROGRAM RECORD** [55,56,58,59,60,
   62,63,64,66,67,69,70,73,76,78,79,81,83,84,86,88,90,92,94,97,
   99,102,105,109] (series 0,2,4,4,7,5,10,9,12,14,14,18,15,21,
   24,23,29), including the THIRD window-start stall run
   (N=55,56,57 failing sets identical; after k=39 and k=41).
   Deviant stalls 3 [71,74,115].  Start gap 3 (series 3,2,1,2,4,
   2,3,1,2,3).
6. **Dips 3, all at N = exit-1 (3/3), zero other count anomalies
   (machine-checked)**: (72,14):-22, (75,15):-24, (116,39):-3.
7. **Terminal 3-run length 4**: row 43 holds count 3 at
   N = 117,118,119,120 (exit 121).  Run-length series: 2, 1, 2,
   5, 4, 4, 4.
8. **Census: the band break WIDENS TO FOUR rows**: violations rows
   26..42 (17 rows), jmax = k-i, lo(44) = 26 = lo(43) (stall).
   Band [30,42] vs violations [26,42] (rows 26,27,28,29 below).
   Break-row gaps: 1.11e-4, 4.70e-4, 7.93e-4, 1.083e-3 -- row 29
   now ALSO exceeds 1e-3 (the sub-1e-3 near-tie region is
   shrinking from the top); band-head gap keeps growing (row 30:
   1.341e-3, after 1.276e-3).  Break-width series: 1, 1, 2, 2, 3,
   3, 4 (k=38..44) -- still dissolving, roughly one row per two k
   now.
9. **G6 row-0 truncation soundness holds at k=44 (10th
   consecutive)**: LP > 43*LS (422/415 bits) => top45(N) > 0 for
   ALL N >= 1; the future T44 kit's 44-point row-0 scan is
   verdict-equivalent to the true 45-point certificate for every
   N >= 1.
10. **Tie identity** t_{43,0} == t_{43,1} holds at the canonical
    base 163.
11. **Base sensitivity (quick probes)**: the verdict/exit plateau
    MOVED UP again to bases 160..180 (k=43: 140..170; tracks
    base ~ a0-2 +/- ~15); bases 130/140 shift at N=58,62,69;
    base 150 at N=69; base 200 at N=75.  Row 10 is base-robust
    (35 thresholds above r(55) at every probed base 100..200).
    lo-row sweep: lo = 28 @bases 80..90, 27 @bases 100..140, 26
    @bases 163..200 (flips at bases 100 and between 140 and 163;
    the lo-row near-tie drifts at every k = 35..44, 10
    consecutive k).

## Series updates (finite observations)

- f(55) k=34..44: 14,14,13,12,12,12,11,11,10,10,10.  C: 48(<=34),
  49(35..37), 50(38), 51(39,40), 52(41,42), 53(43), 54(44).
- Head row: 13 (36), 12 (37..39), 11 (40,41), 10 (42,43,44).
- identical stalls k=28..44: 0,2,4,4,7,5,10,9,12,14,14,18,15,21,
  24,23,29 (record); deviant: 1,0,0,1,0,3,0,3,2,1,4,3,7,4,3,6,3.
- start gap: 3,2,1,2,4,2,3,1,2,3.  lo(k) canonical: ...,24,24,25,
  25,26,26.
- a0(k): 123,128,132,137,142,146,151,156,160,165,170(45).  First
  pass: 92,95,99,103,106,110,114,117,121.
- dip depths (max per k): ..., -26 (41), -29 (42, record), -28
  (43), -24 (44).  Terminal 3-run lengths: 2,1,2,5,4,4,4.
- Band break width: 1,1,2,2,3,3,4.  Band-head gap: 4.3e-4 (39),
  9.9e-4 (40), 1.101e-3 (41), 1.194e-3 (42), 1.276e-3 (43),
  1.341e-3 (44).

## k=45 watch items

- f(55) = 10 (C=55) or 9 (C stalls at 54): no simple pattern
  survives; both branches live.
- Head row: 4th consecutive k at 10, or drop to 9?
- Band break width 4 -> 5? Does the sub-1e-3 region keep
  shrinking?
- Terminal run length after 4, 4, 4.
- a0(45) = 170 (exact, computed here); first pass 125 = 170-45?

## Limits

All k=44 results are finite exact computations (two paths, zero
mismatches); the series readings, head-mode catalog, terminal-run
observation, plateau and near-tie mechanism are observations, not
universal claims.  The G6 lemma is proved for the k=44 objects
only (one integer comparison).  No kit yet: the pinned values
above are prelim measurements for the future k=44 kit, which must
re-verify everything fail-closed.  check.py/build.py not run (PC
unreachable).  11x11 empty board UNKNOWN; verdicts not consumed.
