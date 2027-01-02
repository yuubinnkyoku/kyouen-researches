# 2027-01-02 0430z fast lane: caps m4 k42 en-scan prelim (sixth deliverable, finite observations)

Pre-publication prelim for k = 42 of the K8490/K8491/K8492/K8495/
K8497/K8498/K8499 threshold program, BEFORE any T42-EXACT kit exists.
All numbers below are exact-arithmetic (Fraction / integer)
computations against the published T35-EXACT engine (blob SHA
3f36104f…, published output ALL PASS); the k=42 en_scan table has
never been published in any form.  Two independent paths (Newton-form
model vs direct evaluation) agree with ZERO mismatches on the whole
window.  No kit yet: this log pins the measurements for the future
k=42 kit.  It resolves the k=42 watch items left open by the k=41
prelim (3742df3f).

## Headline results (exact, finite)

1. **a0(43) = 160** (first computation; THRESH-FLIP re-derivation,
   with minimality scan).  a0 series: ..., 146, 151, 156, 160.
2. **k=42 table, first time in any form**: model vs direct, ZERO
   mismatches, N = 55..114, 1146 bad entries, first pass
   114 = a0(42) - 42.  The a0-k first-pass law extends:
   92, 95, 99, 103, 106, 110, 114.
3. **f(55) = 10 = 52-k: C STALLS AGAIN at 52** (C: 49, 50, 51, 51,
   52, 52 across k = 37..42).  f(55) series k=34..42: 14,14,13,12,
   12,12,11,11,10 -- the head row moves DOWN a third time
   (12 -> 11 -> 10) and is now within 4 of the window start.
4. **Head row 10 is ENTRY-MARGINAL (second ever, after k=37)**:
   row 10 enters with count 10 (only 9 thresholds above r(55); the
   staircase would be 34) and exits immediately at N=56.  The
   N=55 failing set is row 10 (marginal) + rows 11..41 as a
   perfect staircase 44-i (31 rows).  Head-mode catalog:
   entry-marginal (37), clean (38), late collapse (39), immediate
   collapse (40), clean (41), entry-marginal (42).
5. **Dip depth -29 -- NEW PROGRAM RECORD**: (59,11): 33->4
   (previous -26 at k=41).  Dips 4: (55,10): entry-marginal count,
   (59,11):-29, (74,16):-2, (79,18):-20; the non-dip rows hold
   their staircase count over their whole life (ZERO other count
   anomalies on the window, machine-checked).
6. **Identical stalls 24 -- NEW PROGRAM RECORD** [56,57,60,61,63,
   64,66,67,69,70,72,75,77,80,82,84,86,88,91,93,96,100,104,112]
   (series 0,2,4,4,7,5,10,9,12,14,14,18,15,21,24).  No
   window-start stall (mt[55] != mt[56]; first stall pair (56,57)).
   Deviant stalls 3 [58,73,78].  Start gap 1 -- NEW MINIMUM
   (series 3,2,1,2,4,2,3,1).
7. **Terminal 3-run length 4**: row 41 holds count 3 at
   N = 110,111,112,113 (exit 114).  Run-length series: 2 (38), 1
   (39), 2 (40), 5 (41), 4 (42).  No parity structure survives.
8. **Census**: violations rows 25..40 (16 rows), jmax = k-i,
   lo(42) = 25 = lo(41): the +1/k lo trend stalls again.  The
   [k-14,k-2] band law break WIDENS TO THREE rows: band [28,40]
   vs violations [25,40] (rows 25,26,27 below).  The break rows
   remain near-ties (row 25: 1.39e-4, row 26: 5.3e-4, row 27:
   8.8e-4) while the band-head gap keeps growing (row 28:
   1.194e-3, after 1.101e-3 at k=41): the band law is dissolving
   progressively, 1 row per k (break width 1, 1, 2, 2, 3 at
   k = 38..42).  Rows 23/24 have jmax = 0 (top1-top2 gaps
   8.3e-5 / 5.7e-5).
9. **G6 row-0 truncation soundness holds at k=42 (8th
   consecutive)**: LP > 41*LS (397/390 bits) => top43(N) > 0 for
   ALL N >= 1; the future T42 kit's 42-point row-0 scan is
   verdict-equivalent to the true 43-point certificate for every
   N >= 1.
10. **Tie identity** t_{41,0} == t_{41,1} holds at the canonical
    base 154.
11. **Base sensitivity (quick probes)**: verdict/exit plateau at
    bases 120..160; base 170 shifts ONLY at N=59 (the record dip
    (59,11) is base-relative); base 200 shifts at N=59 and N=79.
    Row 10's marginal count is strongly base-relative (thresholds
    above r(55): 17@base 100 down to 2@base 200) but its N=55
    failing verdict is robust on the whole probed range.  lo-row
    sweep: lo = 27 @bases 80..90, 26 @bases 100..130, 25 @bases
    140..200 (flips at bases 100 and 140; the lo-row near-tie
    drifts at every k = 35..42, 8 consecutive k).

## Series updates (finite observations)

- f(55) k=34..42: 14,14,13,12,12,12,11,11,10.  Shift constant C:
  48(<=34), 49(35..37), 50(38), 51(39,40), 52(41,42).
- Head row: 13 (36), 12 (37..39), 11 (40,41), 10 (42).
- identical stalls k=28..42: 0,2,4,4,7,5,10,9,12,14,14,18,15,21,24
  (record); deviant: 1,0,0,1,0,3,0,3,2,1,4,3,7,4,3.
- start gap: 3,2,1,2,4,2,3,1 (min).  lo(k) canonical: ...,23,23,
  24,24,25,25.
- a0(k): 123,128,132,137,142,146,151,156,160(43).  First pass:
  92,95,99,103,106,110,114.
- dip depths (max per k): ..., -25 (39), -20 (40), -26 (41),
  -29 (42, record).  Terminal 3-run lengths: 2,1,2,5,4.
- Band break width (rows below k-14): 1 (38), 1 (39), 2 (40), 2
  (41), 3 (42).  Band-head gap: 4.3e-4 (39), 9.9e-4 (40), 1.101e-3
  (41), 1.194e-3 (42).

## k=43 watch items

- f(55) = 10 (C=53) or 9 (C=52): the head row is 10 rows from the
  window start; does it reach single digits?
- Whether the entry-marginal head recurs two k in a row (never
  seen: 37 then 38 clean).
- Band break width 3 -> 4? Band-head gap growth continues?
- Terminal run length after 4.
- a0(43) = 160 (exact, computed here); first pass 117 = 160-43?

## Limits

All k=42 results are finite exact computations (two paths, zero
mismatches); the series readings, head-mode catalog, terminal-run
observation, plateau and near-tie mechanism are observations, not
universal claims.  The G6 lemma is proved for the k=42 objects
only (one integer comparison).  No kit yet: the pinned values
above are prelim measurements for the future k=42 kit, which must
re-verify everything fail-closed.  check.py/build.py not run (PC
unreachable).  11x11 empty board UNKNOWN; verdicts not consumed.
