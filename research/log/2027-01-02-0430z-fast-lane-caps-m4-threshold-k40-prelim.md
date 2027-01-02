# 2027-01-02 0430z fast lane: caps m4 k40 en-scan prelim (fourth deliverable, finite observations)

Pre-publication prelim for k = 40 of the K8490/K8491/K8492/K8495/
K8497/K8498/K8499 threshold program, BEFORE any T40-EXACT kit exists
and before the k=40 kit.  All numbers below are exact-arithmetic
(Fraction / integer) computations against the published T35-EXACT
engine (blob SHA 3f36104f…, published output ALL PASS); the k=40
en_scan table has never been published in any form.  Two independent
paths (Newton-form model vs direct evaluation) agree with ZERO
mismatches on the whole window.  No kit yet: this log pins the
measurements for the future k=40 kit (next fast-lane run can consume
them directly).

## Headline results (exact, finite)

1. **a0(41) = 151** (first computation; THRESH-FLIP re-derivation,
   with minimality scan).  a0 series: ..., 137, 142, 146, 151.
2. **k=40 table, first time in any form**: model vs direct, ZERO
   mismatches, N = 55..106, 906 bad entries, first pass
   106 = a0(40) - 40.  The a0-k first-pass law extends:
   92, 95, 99, 103, 106.
3. **f(55) = 11: the shift constant STALLS at 51** (49-k at 37,
   50-k at 38, 51-k at 39, 51-k at 40).  The "increments every k"
   hypothesis is dead.  Simpler reading: the f(55) series is
   non-increasing, 14, 14, 13, 12, 12, 12, 11 (k = 34..40), dropping
   by 0 or 1 per k.  Watch: k=41 gives f(55) = 11 (C=52) or 10 (C=51).
4. **The band head RETURNS to row 11 as a FULL staircase row**: the
   N=55 failing set is rows 11..39 (29 rows) with the perfect
   staircase (k+2)-i = 42-i; row 11 has count 31 = 42-11 with 30
   thresholds above r(55).  Unlike k=39's base-relative row-11
   appearance, this one is BASE-ROBUST: 30 thresholds above r(55) at
   every probed base 100..200.  First head-row move DOWN in the
   series (12 -> 11).
5. **Head mode "immediate collapse"**: row 11 enters full (31),
   dips to 11 at N=56 (exit 57), depth -20.  Head-mode catalog now:
   entry-marginal (k=37), clean (k=38), late collapse (k=39, held 3
   Ns), immediate collapse (k=40, held 1 N).  Both collapse dips sit
   at N = exit-1 like every other dip.
6. **Dips 7 (record count)**: (56,11):31->11 (-20), (68,15),
   (73,17), (83,22), (88,25), (91,27), (100,34) -- ALL at
   N = exit-1 (7/7).  The dips-at-exit-minus-1 law now holds at
   every k so far.
7. **Deviant stalls 7 -- NEW PROGRAM RECORD** [55, 67, 72, 82, 87,
   90, 99] (series 1,0,0,1,0,3,0,3,2,1,4,3,7; previous record 4 at
   k=38).  Identical stalls 15 [57,58,60,61,63,64,66,69,71,74,76,
   78,80,85,94] (series ...,14,14,18,15): NO window-start stall at
   k=40 (the k=39 pair N=55/56 does not recur); first stall pair is
   (57,58).  Start gap 2 (series 3,2,1,2,4,2).
8. **Census**: violations rows 24..38 (15 rows), jmax = k-i,
   lo(40) = 24 = lo(39): the +1/k lo trend stalls again.  The
   [k-14,k-2] band law break WIDENS to TWO rows: band [26,38] vs
   violations [24,38]; rows 24 and 25 both violate below the band.
   Still marginal: gap(t_jmax,t_0) = 1.7e-4 (row 24), 6.0e-4
   (row 25), and even the band head row 26 sits at 9.9e-4 -- the
   whole crossover region is compressing below 1e-3.  Rows 22/23
   have jmax = 0 (top1-top2 gaps 9.7e-5 / 6.7e-5).
9. **G6 row-0 truncation soundness holds at k=40 (6th consecutive)**:
   LP > 39*LS (373/366 bits) => top41(N) > 0 for ALL N >= 1; the
   future T40 kit's 40-point row-0 scan is verdict-equivalent to the
   true 41-point certificate for every N >= 1.
10. **Tie identity** t_{39,0} == t_{39,1} holds at the canonical
    base 144.
11. **Base sensitivity (quick probes)**: verdict/exit plateau at
    least bases 120..150 (identical failing sets and exit tables);
    bases 160/200 shift ONLY at N=73 -- the dip (73,17) is
    base-relative at k=40 (as the head dips were at k=39).  lo-row
    sweep: lo = 26 @base 80, 25 @bases 90..110, 24 @bases 120..200
    (flips at bases 90 and 120; the lo-row near-tie drifts at every
    k = 35..40 now).  Row 11 is base-robust (see item 4).
12. **Pair type at even k**: degenerate pair (104,105) both
    {39:3}, exit 106.  Parity alternation 9th consecutive k.

## Series updates (finite observations)

- f(55) k=34..40: 14,14,13,12,12,12,11 (non-increasing).
- identical stalls k=28..40: 0,2,4,4,7,5,10,9,12,14,14,18,15;
  deviant: 1,0,0,1,0,3,0,3,2,1,4,3,7 (record).
- start gap: 3,2,1,2,4,2.  lo(k) canonical: ...,22,23,23,24,24.
- a0(k): 123,128,132,137,142,146,151(41).  First pass: 92,95,99,
  103,106.  Dip counts: ...,4,3,7 (record).

## k=41 watch items

- f(55) = 11 (C=52) or 10 (C=51): decides whether the shift constant
  resumes incrementing.
- Whether the head row stays at 11 or the staircase head moves
  again; whether the immediate-collapse mode recurs.
- lo(41) and whether the 2-row band break widens further (the
  crossover region gaps are all < 1e-3 now -- the band law may be
  dissolving rather than breaking).
- a0(41) = 151 (exact, computed here).

## Limits

All k=40 results are finite exact computations (two paths, zero
mismatches); the series readings, head-mode catalog, plateau and
near-tie mechanism are observations, not universal claims.  The G6
lemma is proved for the k=40 objects only (one integer comparison).
No kit yet: the pinned values above are prelim measurements for the
future k=40 kit, which must re-verify everything fail-closed.
check.py/build.py not run (PC unreachable).  11x11 empty board
UNKNOWN; verdicts not consumed.
