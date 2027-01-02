# 2027-01-02 0545z fast lane: caps m4 k45 en-scan prelim (ninth deliverable, finite observations)

Pre-publication prelim for k = 45 of the K8490/K8491/K8492/K8495/
K8497/K8498/K8499 threshold program, BEFORE any T45-EXACT kit exists.
All numbers below are exact-arithmetic (Fraction / integer)
computations against the published T35-EXACT engine (blob SHA
3f36104f…, published output ALL PASS); the k=45 en_scan table has
never been published in any form.  Two independent paths (direct
exact Newton scan vs the K8490 threshold model) agree with ZERO
mismatches on the whole window (9237 checks, PASS).  No kit yet:
this log pins the measurements for the future k=45 kit.  It tests
the k=45 watch items left open by the k=44 prelim (27c1b0fb1) and
cross-checks the fresh table against the row k−1 universal theorem
published this run (K8500, commit f27c59a4).

## Headline results (exact, finite)

1. **a0(46) = 175** (first computation; THRESH-FLIP re-derivation,
   with minimality scan).  a0 series: ..., 156, 160, 165, 170, 175.
2. **k=45 table, first time in any form**: model vs direct, ZERO
   mismatches, N = 55..125, 1559 bad entries, first pass
   125 = a0(45) - 45.  The a0-k first-pass law extends to ELEVEN
   consecutive k: 92, 95, 99, 103, 106, 110, 114, 117, 121, 125.
3. **f(55) = 10 = 55-k: C INCREMENTS to 55** (the k=44 watch item
   is answered: C did not stall at 54).  C series k=35..45:
   49, 49, 49, 50, 51, 51, 52, 52, 53, 54, 55 -- steps since 39:
   +1, 0, +1, 0, +1, +1, +1.  f(55) series k=34..45: 14,14,13,12,
   12,12,11,11,10,10,10,10 (the head row stays at 10 for a FOURTH
   consecutive k, as a full staircase row 47-i, base-robust: 36
   thresholds above r(55) at every probed base 60..200).
4. **Head mode: full + immediate dip, now as a head TRIO**: rows
   10, 11, 12 each hold their full staircase count (37, 36, 35) and
   collapse at N = exit-1: (59,10) 37->9 depth -28, (63,11) 36->16
   depth -20, (67,12) 35->6 depth **-29, TYING THE PROGRAM RECORD**
   (k=42, -29).  Head-mode catalog: entry-marginal (37), clean
   (38), late collapse (39), immediate collapse (40), clean (41),
   entry-marginal (42), full+immediate dip (43), clean (44),
   full+immediate dip trio (45).
5. **Start gap 5 -- NEW PROGRAM RECORD** (series 3,2,1,2,4,2,3,1,2,
   3,5).
6. **Identical stalls 30 -- NEW PROGRAM RECORD** [55,56,57,60,61,
   64,65,68,69,71,72,74,75,77,78,80,81,83,85,88,90,92,94,96,98,
   101,103,106,109,123] (series 0,2,4,4,7,5,10,9,12,14,14,18,15,
   21,24,23,29,30), including the FOURTH window-start stall run
   (N=55,56,57 failing sets identical; after k=39, 41, 44).
   Deviant stalls 5 [58,62,66,86,113].
7. **Dips 5, all at N = exit-1 (5/5), zero other count anomalies
   (machine-checked)**: (59,10):-28, (63,11):-20, (67,12):-29
   (record tie), (87,19):-9, (114,35):-8.  Split <-> anomaly
   bijection 5/5.
8. **Terminal 3-run length 2**: row 44 holds count 3 at
   N = 123,124 (exit 125); the last two Ns form an identical pair
   {44:3} (the odd/even terminal alternation has been dead since
   k=41; run-length series 2,1,2,5,4,4,4,2).
9. **Census**: violations rows 27..43 (17 rows), jmax = k-i,
   **lo(45) = 27: the +1/k lo trend resumes** (26 -> 27).  Band
   [31,43] vs violations [27,43]: **break width STAYS 4** (rows
   27,28,29,30 below the band head).  Break-row gaps: 2.77e-4,
   6.03e-4, 8.96e-4, 1.160e-3 -- the sub-1e-3 region keeps exactly
   3 rows (27,28,29; row 30 now exceeds 1e-3, as row 29 did at
   k=44).  Band-head gap keeps growing (row 31: 1.394e-3, after
   1.341e-3).  Crossover row 26: jmax = 0, top1-top2 gap 3.7e-5.
10. **G6 row-0 truncation soundness holds at k=45 (11th
    consecutive)**: LP > 44*LS (434/427 bits) => top46(N) > 0 for
    ALL N >= 1; the future T45 kit's 45-point row-0 scan is
    verdict-equivalent to the true 46-point certificate for every
    N >= 1 (46-pt vs 45-pt machine-checked on the whole window).
11. **Tie identity t_{44,0} == t_{44,1} == (44/45)^45 EXACT** --
    the first prelim where the tie identity is an instance of a
    published THEOREM (K8500 C1, this run): pinned here at the
    canonical base and at all 18 sweep bases.
12. **K8500 cross-check (first table-level consumption of the
    theorem)**: row 44 fails exactly on N <= 124 = NEXP-1 with
    count exactly 3 and exits at 125 = a0(45)-45, machine-checked
    against the fresh two-path table on the whole window.

## Base sensitivity (quick probes)

- The verdict/exit plateau is bases **130..190** (10 probed bases
  give identical failing-row sets and exit tables; k=44: 160..180).
  The plateau WIDENS and re-centers near a0-2 = 168.
- Off-plateau: base 60 shifts 30 verdicts (from N=55), 70: 15,
  80: 10, 90: 8, 100: 4, 110: 3, 120: 2 (N=55,74), 200: 1 (N=67
  -- the row-12 dip point flips; high base loses the head dip, as
  at k=39/44).
- Head row 10 is base-robust (36 thresholds above r(55) at every
  probed base 60..200).
- lo-row sweep: lo = 31 @60, 30 @70, 29 @80, 28 @90..110,
  27 @120..190, 26 @200 (flips at base 120 and between 190 and
  200; the lo-row near-tie drifts at every k = 35..45, 11
  consecutive k).  The published lo(k) series is canonical-base
  relative, as at every previous k.
- Tie identity holds at all 18 sweep bases (K8500: universal).

## Series updates (finite observations)

- f(55) k=34..45: 14,14,13,12,12,12,11,11,10,10,10,10.  C:
  48(<=34), 49(35..37), 50(38), 51(39,40), 52(41,42), 53(43),
  54(44), 55(45).
- Head row: 13 (36), 12 (37..39), 11 (40,41), 10 (42,43,44,45).
- identical stalls k=28..45: 0,2,4,4,7,5,10,9,12,14,14,18,15,21,
  24,23,29,30 (record); deviant: 1,0,0,1,0,3,0,3,2,1,4,3,7,4,3,6,
  3,5.
- start gap: 3,2,1,2,4,2,3,1,2,3,5 (record).  lo(k) canonical:
  ...,24,24,25,25,26,26,27.
- a0(k): 123,128,132,137,142,146,151,156,160,165,170,175(46).
  First pass: 92,95,99,103,106,110,114,117,121,125.
- dip depths (max per k): ..., -26 (41), -29 (42, record), -28
  (43), -24 (44), -29 (45, record tie).  Terminal 3-run lengths:
  2,1,2,5,4,4,4,2.
- Band break width: 1,1,2,2,3,3,4,4.  Band-head gap: 4.3e-4 (39),
  9.9e-4 (40), 1.101e-3 (41), 1.194e-3 (42), 1.276e-3 (43),
  1.341e-3 (44), 1.394e-3 (45).

## k=46 watch items

- f(55) = 10 (C=56) or 9 (C stalls at 55)?
- Head row: FIFTH consecutive k at 10, or drop to 9?
- Terminal run length after the drop to 2.
- Band break width 4 -> 5?  Does the sub-1e-3 region shrink
  below 3 rows?
- a0(46) = 175 (exact, computed here); first pass 130 = 175-46?
- Plateau: widens further past 130..190, or shrinks?

## Limits

All k=45 results are finite exact computations (two paths, zero
mismatches, 9237 checks); the series readings, head-mode catalog,
terminal-run observation, plateau and near-tie mechanism are
observations, not universal claims.  The G6 lemma is proved for
the k=45 objects only (one integer comparison).  The row k-1
anatomy IS universal, but by K8500 (published theorem), not by
this prelim.  No kit yet: the pinned values above are prelim
measurements for the future k=45 kit, which must re-verify
everything fail-closed.  check.py/build.py not run (PC
unreachable).  11x11 empty board UNKNOWN; verdicts not consumed.
