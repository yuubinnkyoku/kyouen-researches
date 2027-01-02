# 2027-01-02 0745z fast lane: caps m4 k=46..48 en-scan tables — ALL closed-form predictions verified (K8500..K8508 first live test beyond k=45), a0(47)=180 / a0(48)=184 first computations, head row drops to 9, break width 5→6, dip depth record −35, identical stalls 33

Session deliverable: the k = 46, 47, 48 en_scan tables of the
K8490..K8499 threshold program, computed for the first time in any
form (two independent paths per k, zero mismatches), published as
kit `caps-m4row-enscan-threshold-k46-48-20270102` + provisional
K8510.  The session's primary target was chosen because three
prediction logs published by the 0545z/0630z lanes (2c8b43ab row
k-2, 41349e2b row k-3, d4416ab4 row k-4) left the FIRST LIVE TEST
of the row k-1..k-4 closed-form theorem kits (K8500, K8501/K8503,
K8505/K8506, K8507/K8508, grid-verified only to k=45) outstanding,
and it is completable in-session.

## 1. Verification outcome: every prediction holds (fail-closed, exact)

Pipeline provenance: published T35-EXACT engine pinned by blob SHA
3f36104f…, and an end-to-end validation mode (val39, 5896 checks)
that reproduces the PUBLISHED K8499 k=39 table (base 140, 792 bad
entries) and the PUBLISHED T35 en_scan (base 121) EXACTLY,
machine-to-machine, before any new k is touched.

Per k (8075/8402/8729 checks, all PASS, rerun byte-identical):

- a0(46)=175 (re-derivation), **a0(47)=180 and a0(48)=184 FIRST
  COMPUTATIONS** — both match the prediction logs exactly.
- First pass NEXP = a0−k = 129/133/136: the a0−k first-pass law
  extends to k=36..48, **13 consecutive k**.
- Row k−1 (K8500): count exactly 3 on the whole failing range,
  fails exactly on N ≤ NEXP−1, exits NEXP.  Verified at all three k.
- Row k−2 (K8501/K8503): count exactly 4 throughout, exits
  127/131/135.  Verified.
- Row k−3 (K8505/K8506): count exactly 5 throughout, exits
  126/130/134.  Verified.
- Row k−4 (K8507/K8508): count exactly 6 throughout, exits
  125/129/133.  Verified — the K8508 count-6 watch risk (canonical
  base below the open-quartic B4(k) domain) does NOT materialize at
  k=46..48, exactly as the prediction logs anticipated.
- All segments verified exactly, e.g. k=46:
  [124]={42:6,43:5,44:4,45:3}, [125]={45:3,44:4,43:5},
  [126]={45:3,44:4}, [127]=[128]={45:3}, [129]={}; k=48 terminal
  pure segment [135,136) has length 1 (the K8500 pure-segment
  length 2 degenerates to 1 for the first time in this program).
- The K8508 closed form N4*(k) = min{N: k^(N+k−4)(3k³+k²+k+1) ≥
  3(k−4)(k−1)^(N+k−1)} independently reproduces the measured row
  k−4 exits 125/129/133 (formula vs table, third path).

**Grid verification of the K8500..K8508 closed forms now extends to
k=48** (12 predicted exits, 36 count-laws, all segments, 3 a0
values; finite verification of universal hand-proved statements).

## 2. New measurements (k=46..48 anatomy, canonical bases 173/178/182)

- **f(55) = 9 at all three k: the head row DROPS from 10 (4
  consecutive k) to 9** (3 consecutive k).  Shift constant
  C = f(55)+k: 55(45,46), 56(47), 57(48) — C stalled once at 55
  then resumed +1/k.  C series k=35..48: 49,49,49,50,51,51,52,52,
  53,54,55,55,56,57.
- Head-row modes: k=46 **entry-marginal, 3rd instance** (row 9
  fails only at N=55 with count 35 vs full staircase 39, exits 56);
  k=47 full staircase 40 with exit-1 dip; k=48 full staircase 41
  with exit-1 dip.
- **Dip depth −35 at k=47 (57,9): 40→5, NEW PROGRAM RECORD**
  (previous −29 at k=42/45); k=48 (63,10): 40→8, depth −32;
  k=48 (93,19): −29 ties the old record.  Dip counts 5/8/9 —
  **9 at k=48 is a record**; all dips at N = exit−1
  (machine-checked, zero other count anomalies at all three k).
- **Identical stalls 33 at k=46 (record) and 33 at k=48 (tie)**;
  deviant 4/8/9 — **9 at k=48 is a record**.  Window-start stall
  run N=55,56,57 at k=48 (5th ever, after 39/41/44/45); 2-run at
  k=47; none at k=46.
- **lo(k) = 27(46), 28(47), 28(48)**: the pairs pattern
  (23,23),(24,24),…,(28,28) continues — lo(k) = 23+⌊(k−37)/2⌋ fits
  k=37..48 (12 consecutive k, finite).
- **Band break width 5(46), 5(47), 6(48)**: the [k−14,k−2] band
  dissolution proceeds at exactly +1 row per 2 k — break width =
  ⌊(k−36)/2⌋ fits k=38..48 (11 consecutive k, finite).  Sub-1e-3
  break rows: 4(46), 3(47), 4(48).  Band-head gap keeps growing
  with deceleration: 1.438e-3(46), 1.474e-3(47), 1.509e-3(48).
- Terminal 3-run length: 2(46), 2(47), **1(48)**.  Start gap:
  1(46), 3(47), 4(48).
- **Row k−5 exits at N4*−1 at all three k** (124/128/132) — new
  3-instance observation, a candidate anchor for a future row k−5
  closed form.
- G6 row-0 truncation soundness: 12th/13th/14th consecutive k
  (LP > (k−1)·LS, bits 446/439, 459/452, 472/465).
- k=46 base sweep (21 bases): exit-table plateau **155..200** (the
  k=45 plateau 130..190 re-centers upward with the a0−2 = 173
  canonical base; the LOW edge moves up 130→155); count-identical
  only at 173/175 with count diffs confined to the dip points on
  the plateau; lo-row drift 30@80 → 27@160..200 (flips at 120/160).

## 3. Exit-permanence remark (new rigorization)

At a fixed base with ncP ≥ 0 (machine-verified at the canonical
bases), nbad(i,N) is nonincreasing in N (r(k,N) strictly increasing
in N, monotone threshold indicators), and the direct-table Newton
coefficients equal k·(k−1)^N times the model s-values (exact
identity, spot-verified).  So the observed first pass is a
PERMANENT pass for the model/direct readings: no row re-fails at
any N ≥ NEXP.  The a0−k first-pass law is thereby a clean
"fails-below, clean-above" statement from a finite scan
(base-relative; the a ≥ a0 universal statements belong to the
T-kits).

## 4. k=49..51 watch items (first computations, this session)

- **a0(49)=189, a0(50)=194, a0(51)=199** (THRESH-FLIP, first
  computations).  First passes 140/144/148.  a0 diffs: 5,4,5,5,5.
- N4*(49)=137 by the K8508 closed form (watch: row 45 count-6
  exits 137; row k−5 exit 136 = N4*−1 if the 3-instance pattern
  holds).
- f(55) at k=49: 9 (C=58) or 8 (C stalls at 57)?  Head row 9 4th
  consecutive or 8?
- Break width at k=49: stays 6 (⌊13/2⌋) or jumps?  lo(49): 29?
- Terminal run after the length-1 minimum.

## Limits

All k=46..48 results are finite exact computations (two paths per
k, zero mismatches, fail-closed gates); the series readings
(pairs lo law, break-width law, C series) are observations, not
universal claims.  The K8500..K8508 closed forms are universal by
their published hand proofs; this session extends their GRID
VERIFICATION to k=48, it does not modify their statements.  11x11
empty board UNKNOWN; verdicts not consumed.  check.py/build.py not
run (PC unreachable, scheduled task).
