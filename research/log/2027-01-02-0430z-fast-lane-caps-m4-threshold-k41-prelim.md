# 2027-01-02 0430z fast lane: caps m4 k41 en-scan prelim (fifth deliverable, finite observations)

Pre-publication prelim for k = 41 of the K8490/K8491/K8492/K8495/
K8497/K8498/K8499 threshold program, BEFORE any T41-EXACT kit exists.
All numbers below are exact-arithmetic (Fraction / integer)
computations against the published T35-EXACT engine (blob SHA
3f36104f…, published output ALL PASS); the k=41 en_scan table has
never been published in any form.  Two independent paths (Newton-form
model vs direct evaluation) agree with ZERO mismatches on the whole
window.  No kit yet: this log pins the measurements for the future
k=41 kit.  It resolves the f(55) fork left open by the k=40 prelim
(0369bc57).

## Headline results (exact, finite)

1. **a0(42) = 156** (first computation; THRESH-FLIP re-derivation,
   with minimality scan).  a0 series: ..., 142, 146, 151, 156.
2. **k=41 table, first time in any form**: model vs direct, ZERO
   mismatches, N = 55..110, 1019 bad entries, first pass
   110 = a0(41) - 41.  The a0-k first-pass law extends:
   92, 95, 99, 103, 106, 110.
3. **f(55) = 11 = 52-k: the shift constant RESUMES incrementing**
   (C: 49, 50, 51, 51, 52 across k = 37..41).  The k=40 stall was
   one-off.  f(55) series k=34..41: 14,14,13,12,12,12,11,11
   (non-increasing).  Head row STAYS at 11 for a second
   consecutive k, as a full staircase row (43-i on rows 11..40,
   30 rows; row 11 count 32 with 31 thresholds above r(55)),
   BASE-ROBUST (31 above at every probed base 100..200).
4. **Head mode clean at k=41**: row 11 exits at 58 holding 32
   throughout (no dip).  Head-mode catalog: entry-marginal (37),
   clean (38), late collapse (39), immediate collapse (40),
   clean (41).
5. **Dip depth -26 -- NEW PROGRAM RECORD**: (61,12): 31->5
   (previous -25 at k=39).  Dips 4: (61,12):-26, (64,13):-15,
   (67,14):-17, (77,18):-6 -- ALL at N = exit-1 (4/4).  The
   dips-at-exit-minus-1 law holds at every k so far.
6. **Identical stalls 21 -- NEW PROGRAM RECORD** [55,56,58,59,62,
   65,68,70,71,73,75,78,80,82,84,87,89,92,95,99,108] (series
   0,2,4,4,7,5,10,9,12,14,14,18,15,21), including the SECOND
   ever window-start stall run (N=55,56,57 failing sets all
   identical; first was k=39).  Deviant stalls 4 [60,63,66,76].
   Start gap 3 (series 3,2,1,2,4,2,3).
7. **Terminal FIVE-run: parity alternation is DEAD**: row 40 holds
   count 3 at N = 105,106,107,108,109 (exit 110) -- a terminal
   3-run of length FIVE, after lengths 2 (k=38), 1 (k=39), 2
   (k=40).  The odd-k-solo / even-k-pair alternation (9
   consecutive k) ends at k=41; the terminal run length is now
   its own object of study.  Watch: k=42 run length.
8. **Census**: violations rows 25..39 (15 rows), jmax = k-i,
   lo(41) = 25: the +1/k lo trend RESUMES (24 -> 25).  The
   [k-14,k-2] band law 2-row break CONTINUES (band [27,39] vs
   violations [25,39]; rows 25,26 below).  NEW: the band head row
   27 itself now has gap 1.101e-3 -- the first time a band-head
   gap exceeds 1e-3 (k=39 row 24: 4.3e-4; k=40 row 26: 9.9e-4;
   k=41 row 27: 1.101e-3).  The break rows remain near-ties (row 25:
   3.65e-4, row 26: 7.55e-4) but the crossover region is
   widening: the band law is dissolving, not breaking cleanly.
   Rows 23/24 have jmax = 0 (top1-top2 gaps 7.6e-5 / 4.8e-5).
9. **G6 row-0 truncation soundness holds at k=41 (7th
   consecutive)**: LP > 40*LS (385/378 bits) => top42(N) > 0 for
   ALL N >= 1; the future T41 kit's 41-point row-0 scan is
   verdict-equivalent to the true 42-point certificate for every
   N >= 1.
10. **Tie identity** t_{40,0} == t_{40,1} holds at the canonical
    base 149.
11. **Base sensitivity (quick probes)**: verdict/exit plateau at
    least bases 120..160 (identical failing sets and exit
    tables); base 200 shifts ONLY at N=61 -- the record dip
    (61,12) is base-relative at k=41.  lo-row sweep: lo = 26
    @bases 80..100, 25 @bases 110..160, 24 @base 200 (flips at
    bases 110 and 200; the lo-row near-tie drifts at every
    k = 35..41, 7 consecutive k).

## Series updates (finite observations)

- f(55) k=34..41: 14,14,13,12,12,12,11,11.  Shift constant C:
  48(<=34), 49(35..37), 50(38), 51(39,40), 52(41).
- identical stalls k=28..41: 0,2,4,4,7,5,10,9,12,14,14,18,15,21
  (record); deviant: 1,0,0,1,0,3,0,3,2,1,4,3,7,4.
- start gap: 3,2,1,2,4,2,3.  lo(k) canonical: ...,23,23,24,24,25.
- a0(k): 123,128,132,137,142,146,151,156(42).  First pass: 92,
  95, 99, 103, 106, 110.
- dip depths (max per k): ..., -24 (37), -11 (38: max), -25 (39),
  -20 (40), -26 (41, record).  Terminal 3-run lengths: ..., 2,
  1, 2, 5.
- Head row: 13 (36), 12 (37..39), 11 (40, 41).

## k=42 watch items

- f(55) = 11 (C=53) or 10 (C=52): does C stall again?
- Terminal run length after the 5-run: 1, 2, 3, 6...?
- lo(42) and the band dissolution (does the 2-row break widen to
  3? does the band-head gap keep growing?).
- a0(42) = 156 (exact, computed here); first pass 114 = 156-42?

## Limits

All k=41 results are finite exact computations (two paths, zero
mismatches); the series readings, head-mode catalog, terminal-run
observation, plateau and near-tie mechanism are observations, not
universal claims.  The G6 lemma is proved for the k=41 objects
only (one integer comparison).  No kit yet: the pinned values
above are prelim measurements for the future k=41 kit, which must
re-verify everything fail-closed.  check.py/build.py not run (PC
unreachable).  11x11 empty board UNKNOWN; verdicts not consumed.
