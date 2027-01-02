# 2027-01-02 0430z fast lane: caps m4 k43 en-scan prelim (seventh deliverable, finite observations)

Pre-publication prelim for k = 43 of the K8490/K8491/K8492/K8495/
K8497/K8498/K8499 threshold program, BEFORE any T43-EXACT kit exists.
All numbers below are exact-arithmetic (Fraction / integer)
computations against the published T35-EXACT engine (blob SHA
3f36104f…, published output ALL PASS); the k=43 en_scan table has
never been published in any form.  Two independent paths agree with
ZERO mismatches on the whole window.  No kit yet: this log pins the
measurements for the future k=43 kit.  It resolves the k=43 watch
items left open by the k=42 prelim (3ac69f09).

## Headline results (exact, finite)

1. **a0(44) = 165** (first computation; THRESH-FLIP re-derivation,
   with minimality scan).  a0 series: ..., 151, 156, 160, 165.
2. **k=43 table, first time in any form**: model vs direct, ZERO
   mismatches, N = 55..117, 1277 bad entries, first pass
   117 = a0(43) - 43.  The a0-k first-pass law extends to NINE
   consecutive k: 92, 95, 99, 103, 106, 110, 114, 117.
3. **f(55) = 10 = 53-k: C RESUMES -- the alternating pattern is
   now 5 long** (C: 49, 50, 51, 51, 52, 52, 53 across k = 37..43;
   since k=39 the shift constant alternates +1, 0, +1, 0, +1).
   f(55) series k=34..43: 14,14,13,12,12,12,11,11,10,10.  Watch:
   k=44 stalls (C=53, f55=9) or increments (C=54, f55=10).
4. **Head row 10 marginal -> FULL staircase in one k (mirrors
   k=37 -> 38)**: row 10 enters with count 35 = 45-10 (34
   thresholds above r(55)); the N=55 failing set is rows 10..42
   (33 rows) as a perfect staircase 45-i.  The k=42 entry-marginal
   head did NOT recur (as at 37 -> 38).  Head mode: full staircase
   with immediate dip (56,10): 35->24 (-11, exit 57).
5. **Dips 6, all at N = exit-1 (6/6), zero other count anomalies
   (machine-checked)**: (56,10):-11, (60,11):-9, (64,12):-28,
   (67,13):-5, (76,16):-25, (110,36):-4.  Max depth -28 (the
   k=42 record -29 stands).
6. **Identical stalls 23** [57,58,61,62,65,68,69,71,72,74,77,79,
   81,82,84,86,88,90,93,95,98,101,104] (series ...,18,15,21,24,
   23).  Deviant stalls 6 [55,59,63,66,75,109].  Start gap 2
   (series 3,2,1,2,4,2,3,1,2).
7. **Terminal 3-run length 4**: row 42 holds count 3 at
   N = 113,114,115,116 (exit 117).  Run-length series: 2 (38), 1
   (39), 2 (40), 5 (41), 4 (42), 4 (43).
8. **Census**: violations rows 26..41 (16 rows), jmax = k-i,
   lo(43) = 26: the +1/k lo trend RESUMES (25 -> 26).  The
   [k-14,k-2] band law 3-row break CONTINUES (band [29,41] vs
   violations [26,41]; rows 26,27,28 below).  Break-row gaps:
   3.15e-4, 6.72e-4, 9.92e-4; band-head gap keeps growing (row
   29: 1.276e-3, after 1.101e-3 and 1.194e-3).  Row 25 has jmax=0
   (top1-top2 gap 4.2e-5).
9. **G6 row-0 truncation soundness holds at k=43 (9th
   consecutive)**: LP > 42*LS (409/402 bits) => top44(N) > 0 for
   ALL N >= 1; the future T43 kit's 43-point row-0 scan is
   verdict-equivalent to the true 44-point certificate for every
   N >= 1.
10. **Tie identity** t_{42,0} == t_{42,1} holds at the canonical
    base 158.
11. **Base sensitivity (quick probes)**: the verdict/exit plateau
    MOVED UP to bases 140..170 (k=42: 120..160; the plateau tracks
    base ~ a0-2 +/- ~15); bases 120/130 shift at N=81,93; base
    200 shifts at N=64,76.  lo-row sweep: lo = 28 @base 80, 27
    @bases 90..100, 26 @bases 110..170, 25 @base 200 (flips at
    bases 90, 110, 200; the lo-row near-tie drifts at every
    k = 35..43, 9 consecutive k).

## Series updates (finite observations)

- f(55) k=34..43: 14,14,13,12,12,12,11,11,10,10.  C: 48(<=34),
  49(35..37), 50(38), 51(39,40), 52(41,42), 53(43).
- Head row: 13 (36), 12 (37..39), 11 (40,41), 10 (42,43).
- identical stalls k=28..43: 0,2,4,4,7,5,10,9,12,14,14,18,15,21,
  24,23; deviant: 1,0,0,1,0,3,0,3,2,1,4,3,7,4,3,6.
- start gap: 3,2,1,2,4,2,3,1,2.  lo(k) canonical: ...,23,23,24,
  24,25,25,26.
- a0(k): 123,128,132,137,142,146,151,156,160,165(44).  First
  pass: 92,95,99,103,106,110,114,117.
- dip depths (max per k): ..., -25 (39), -20 (40), -26 (41),
  -29 (42, record), -28 (43).  Terminal 3-run lengths: 2,1,2,5,
  4,4.  Band break width: 1,1,2,2,3,3.  Band-head gap: 4.3e-4
  (39), 9.9e-4 (40), 1.101e-3 (41), 1.194e-3 (42), 1.276e-3 (43).

## k=44 watch items

- f(55) = 9 (C stalls at 53) or 10 (C=54): the alternation's next
  step says stall.
- Head row: stays 10 (full staircase again) or drops to 9?
- Band break width 3 -> 4? Band-head gap growth continues?
- Terminal run length after 4, 4.
- a0(44) = 165 (exact, computed here); first pass 121 = 165-44?

## Limits

All k=43 results are finite exact computations (two paths, zero
mismatches); the series readings, head-mode catalog, terminal-run
observation, plateau and near-tie mechanism are observations, not
universal claims.  The G6 lemma is proved for the k=43 objects
only (one integer comparison).  No kit yet: the pinned values
above are prelim measurements for the future k=43 kit, which must
re-verify everything fail-closed.  check.py/build.py not run (PC
unreachable).  11x11 empty board UNKNOWN; verdicts not consumed.
