# 2027-01-02 0430z fast lane: caps m4 en-scan threshold k39 pre-publication kit + K8499 (third deliverable)

Third deliverable of the 0430z fast-lane session (caps m4 row).
Extends the K8490/K8491/K8492/K8495/K8497/K8498 threshold program to
k = 39 BEFORE any T39-EXACT kit exists (T36/T37/T38 kits still
unpublished; the k = 39 en_scan table has never been published in any
form), and extends the base-sensitivity study (K8498) to k = 39.
Kit `caps-m4row-enscan-threshold-k39-20270102` (18881 checks, ALL PASS
~60s, rerun byte-identical, tamper 10/10 internal + external script
tamper exit 1) + K8499 + this log.

## What was run

The published T35-EXACT kit (K8493, 79e42333) was imported
main-guard-safe from the pinned published bytes (blob SHA 3f36104f…,
published output ALL PASS required).  The k=39 G-decomposition
objects were built with the published S-side convention (12th
consumption, mult power = divisor = 38):
R_39(a,s) = 38^38 Q_39(a,(a-38+s)/38) and
R_38'(a,s) = 38^38 (s+1) Q_38(same substitution).  Integrality, the
bivariate identity, and deg_a validation passed on the first attempt.
Construction: apts 51..90, spts 51..89, base 140 = a0(39)-2, window
N = 55..103 (K8497/K8498 convention; a0(39) = 142 re-derived in-kit
by THRESH-FLIP, together with a0(40) = 146).

## Results (all exact, finite, machine-checked)

1. **k=39 table, first time in any form**: threshold model vs
   direct exact scan, ZERO mismatches (N = 55..103, 792 bad entries,
   first pass 103 = a0(39)-39; the a0-k first-pass law extends:
   92, 95, 99, 103).
2. **G6 row-0 truncation soundness proved for the future T39 kit in
   advance**: LP > 38*LS (361/354 bits) implies top40(N) > 0 for ALL
   N >= 1, so the future kit's 39-point row-0 scan is
   verdict-equivalent to the true 40-point certificate for every
   N >= 1.  The T39 kit can consume this; no erratum will be needed.
   G6 pattern now 5-for-5 (k = 35..39).
3. **f(55) = 12 for the THIRD consecutive k**: the shift constant
   increments again (49-k at 37, 50-k at 38, 51-k at 39) while
   f(55) is stuck at row 12.  Row 11 is clean at the canonical base
   (zero thresholds above r(55), whole window) -- but the K8498
   watch item resolves as BASE-RELATIVE: at bases <= 100 row 11
   FAILS at N=55 with small pinned counts (15/12/9/7/4 at bases
   60/70/80/90/100; base 60 also fails N=56), i.e. f(55) = 11 =
   50-k there.  Unlike k=38, the break is not base-robust.
4. **Head-row LATE COLLAPSE (new marginal-head mode)**: row 12
   enters as a full staircase row (29 = 41-12, 28 thresholds above
   r(55)), holds 29 through N=56/57, then collapses to count 4 at
   N=58 (exit 59).  Dip depth -25 is a NEW PROGRAM RECORD (previous
   -24 at k=37 row 12).  Two distinct marginal-head modes are now
   catalogued: entry-marginal (k=37) and exit-collapse (k=39), both
   odd k, both row 12.  The N=55 failing set is a perfect staircase
   41-i on rows 12..38 (27 rows).
5. **Census**: violations rows 24..37, jmax = k-i, lo(39) = 24: the
   +1/k lo trend RESUMES (after the k=38 stall) and the [k-14,k-2]
   band law breaks AT THE CANONICAL BASE for the second consecutive
   k -- again marginally (row 24 near-tie, gap(t_15,t_0) ~ 4.3e-4;
   flips to jmax=0 at bases <= 90; row 23 is the crossover row,
   jmax=0, top1-top2 gap 5.2e-5).
6. **Base sensitivity (K8498 study extended)**:
   - k=39 verdict/exit plateau at bases 110..150 (6 bases) --
     NARROWER than k=38's 90..200.  Count diffs confined to the
     three dip points on the plateau, drifting monotonically with
     the base (pinned per base).
   - Low bases (<= 100) grow row 11 at N=55 (see item 3).  High
     bases (160/200) LOSE the two head dips: verdict shifts at
     N=58/61 (rows 12/13 exit earlier); dip (71,17) survives at all
     bases (drifting 21/20 only).
   - The lo-row base-drifting near-tie extends to k=39 (flips
     25->24 at base 100 and 24->23 at base 150; k=35..38 flip
     points unchanged from K8498 D2).  The published lo(k) series
     remains canonical-base-relative.
   - The tie identity t_{38,0}==t_{38,1} is base-INVARIANT (15/15
     sweep bases).
7. **Anatomy**: identical stalls 18 (NEW PROGRAM RECORD; series
   0,2,4,4,7,5,10,9,12,14,14,18), incl. the FIRST run of TWO
   CONSECUTIVE window-start stalls (N=55 and N=56; N=55/56/57
   failing sets identical); deviant stalls 3 [57,60,70]; start gap 4
   (series 3,2,1,2,4); solo type at N=102 {38:3} with exit 103 (odd
   k; parity alternation 8th consecutive k); dips (58,12):-25
   (record), (61,13):-23, (71,17):-3 all at N = exit-1; no other
   anomalies.
8. **Two-reading census**: j0-early is EMPTY at k=39 (all 3 split
   rows {12,13,17} are dip-type, subtype 0/3); transition band
   [22,23,24] width 3; inc 25..37 ending at k-2; split iff anomaly
   bijection 3/3; tie identity 12/12.

## Series updates (finite observations)

- identical stalls k=28..39: 0,2,4,4,7,5,10,9,12,14,14,18 (record);
  deviant: 1,0,0,1,0,3,0,3,2,1,4,3.
- f(55): 48-k (k<=34), 49-k (35..37), 50-k (38), 51-k (39) -- the
  shift constant now increments EVERY k while f(55) is pinned at 12.
  Watch: k=40 decides between C=52 (f55=12 again) and C=50 (f55=10).
- start gap: 3,2,1,2,4.  lo(k) canonical: ...,23,23,24.  Transition
  width: ...,3,4,3.  a0(k): 123,128,132,137,142,146(40).  First
  pass: 92,95,99,103.
- lo(k) canonical series k=28..39: 20,19,19,19,20,20,21,21,22,23,
  23,24.

## Coordination notes

- The 0245z sibling lane is preparing the T36-EXACT kit (three
  prelim logs published: 101de35e, 46b4500a, 7d1e1c6f).  When the
  T36/T37/T38/T39 kits appear, they can consume the G6 lemmas proved
  here and in K8497/K8498 (no erratum needed), and their en_scan
  tables must match the model_table dumps published in K8497
  (k=36/37), K8498 (k=38) and here (k=39).
- K8496 remains double-numbered on main (lattice b7f6f650 vs jmax
  63012e53); the newer (jmax) is the renumbering candidate at
  integration (recorded in the 0430z logs too).
- k=40 watch items: a0(40)=146 (exact, re-derived here); f(55) = 10
  or 12 (shift-constant fork); whether the head-row late collapse
  recurs at even k; lo(40) and the band law; whether the plateau
  narrows further.

## Limits

All k=39 results are finite exact computations; the shift-constant
increment, lo resumption, plateau narrowing, near-tie mechanism and
series are observations, not universal claims.  The G6 lemma is
proved for the k=39 objects only.  The T39-EXACT kit remains the
owner of the universal proof.  check.py/build.py not run (PC
unreachable); the generated-area rebuild is deferred to integration.
11x11 empty board UNKNOWN; verdicts not consumed.
