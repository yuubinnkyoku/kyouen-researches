# caps-m4row-enscan-threshold-k38 (2027-01-02, 0500z fast lane)

Pre-publication extension of the K8490/K8491/K8492/K8495/K8497
single-scalar threshold program to **k = 38**, BEFORE any T38-EXACT kit
exists (at publication time even the T36/T37 kits are unpublished; the
k = 38 en_scan table has never been published in any form), plus the
first **systematic base-sensitivity study** in the program.  The kit
computes the k = 38 table by TWO INDEPENDENT PATHS (direct exact
Newton scan vs the K8490 threshold model), machine-proves the row-0
truncation soundness lemma (K8495 G6 pattern) for the future T38 kit
in advance, extends the K8496 two-reading census to k = 38, and
dissects how the k = 38 objects behave under a change of the Newton
scan base (14-base table sweep; 12-base lo-row sweep at k = 35..38).

## Model (K8490, proved for all k)

Newton-coefficient transform is linear, so at base a0(k)−2 the scaled
Newton coefficients of E_i^N = k^N·P_i − k·(k−1)^N·S_i are

  s_j(N) = r(N)·ncP[i][j] − ncS[i][j],   r(N) = k^(N−1)/(k−1)^N,

and the kit failure rule is  nbad = #{j : s_j < 0} + (1 if s_0 ≤ 0).
Row i fails at N iff nbad > 0. All arithmetic is exact (Fraction).

## Method

The published kit module `verify_t35exact.py` is imported from a repo
checkout (import-safe: gates under a main guard) and pinned by git
blob SHA `3f36104f…`; its published output json must be ALL PASS.
The k = 38 objects are built per the published S-side convention
(11th consumption, divisor 37):

  R_38(a,s)  = 37^37 · Q_38(a, (a−37+s)/37),
  R_37'(a,s) = 37^37 · (s+1) · Q_37(a, (a−37+s)/37),

Construction parameters (K8497 convention): apts 50..88 (39 pts),
spts 50..87 (38 pts), scan base 135 = a0(38)−2, window N = 55..99.
Every shape parameter is require()-checked.  a0(38) = 137 and
a0(39) = 142 are re-derived inside the kit (THRESH-FLIP conditions
with a minimality scan).  The k = 35/36/37 families used by the
lo-row sweep (D2/D3) are rebuilt by the same convention and their
canonical censuses are pinned to the published values (k=35 [21,33]
= K8495 G3 / K8496 F1; k=36 [22,34], k=37 [23,35] = K8497).

Run (from anywhere, fail-closed, exit 1 on any mismatch; the report
json goes to stdout, the STATUS line to stderr):

```
python3 research/experiments/caps-m4row-enscan-threshold-k38-20270102/scripts/threshold_k38_scan.py <repo_root>
```

The recorded run used a repo-mirroring layout whose t35 files are
byte-identical to the published blobs.  Clean rerun is byte-identical;
an external tamper of the pinned blob SHA exits 1 at P0.  15297
checks, status PASS.

## Headline results (all exact-arithmetic machine checks)

1. **a0(38) = 137, a0(39) = 142** (THRESH-FLIP).  First pass
   N = 99 = a0(38)−38 by two paths (model vs direct: 0 mismatches,
   688 bad entries, N = 55..99).  The a0−k first-pass law extends.
2. **The 49−k band-start law breaks at k = 38 — cleanly.**
   f(55) = 12 ≠ 49−38 = 11 (the law held for exactly three consecutive
   k: 35, 36, 37).  The break is robust, not marginal: row 11 has
   ZERO thresholds above r(55) and is clean on the whole window;
   f(55) = 50−38 at k = 38.  Start gap returns to 2 (series 3, 2, 1,
   **2**): the monotone decrease breaks.
3. **k = 37's marginal band head does NOT recur.**  Row 12 re-enters
   as a FULL staircase row (count 28 = 40−12, 27 thresholds above
   r(55), exit 57); the N = 55 failing set is a perfect staircase
   40−i on rows 12..37 (26 rows).  The k = 37 marginal head was
   transient.
4. **The [k−14, k−2] census band law breaks at k = 38 at the
   canonical base — marginally.**  Violations are rows 23..36 with
   jmax = k−i, so lo(38) = 23 = lo(37): the +1/k lo trend stalls and
   the band [23,36] ≠ [24,36].  But row 23 is a NEAR-TIE:
   gap(t_15, t_0) ≈ 2.17e-4, and it flips to jmax = 0 at bases ≤ 105
   (D2).  So the break is base-relative, unlike the clean f(55)
   break.
5. **Base sensitivity (first systematic study in the program).**
   - k = 38 verdict/exit plateau: bases 90..200 give IDENTICAL
     failing-row sets and exit tables; count differences are confined
     to the four dip points and drift monotonically with the base;
     bases 60/70/80 (windows reaching below the stable region) shift
     early-N verdicts (pinned diff sets).
   - The lo-row is a base-drifting near-tie at EVERY k = 35..38:
     lo flips 22→21 (k=35, base 121), 23→22 (k=36, base 100) and
     22→21 (k=36, base 200), 24→23 (k=37, base 90) and 23→22 (k=37,
     base 137), 24→23 (k=38, base 110).  The published lo(k) series
     is canonical-base-relative.  This REFINES (does not contradict)
     K8497's k=36 base-robustness claim, which held at bases
     100/126/128; the k=36 flips sit at bases 80/90 and 200.
   - Mechanism: lo(k) is the t_0-vs-top-of-support crossover row;
     gap(t_jmax, t_0) at the lo-row < 1e-3 at k = 35..38 (4.7e-6,
     2.8e-4, 5.0e-4, 2.2e-4; exact Fractions in the report).
   - The tie identity t_{k−1,0} == t_{k−1,1} is base-INVARIANT
     (14/14 sweep bases at k = 38).
6. **Anatomy.**  Identical stalls 14, including the FIRST-EVER
   window-start stall (N = 55: the two full staircases coincide) and
   the (97, 98) degenerate pair {37:3} with exit 99 (even-k pair
   type; parity alternation 7th consecutive k).  Deviant stalls 4
   (new program record; series max was 3).  Dips (62,14):−11,
   (67,16):−15, (85,26):−9, (89,29):−2, all at N = exit−1, and the
   dip rows LEAVE the band head for the first time (head row 12 is
   clean; dips sit at dec-regime rows 14, 16 and inc-regime rows 26,
   29).  No other count anomalies.
7. **Two-reading census.**  j0-early rows {26, 29} (published 7 → 9
   total).  Transition band [21, 24]: WIDTH 4, the second ever
   (k = 36 was the first).  Split ⟺ anomaly bijection 4/4 (doubled
   from 2/2 at k = 36/37), j0-early subtype 2/4.  Tie identity
   t_{37,0} == t_{37,1} (11/11).
8. **G6 row-0 truncation soundness for the FUTURE T38 kit.**
   LP > 37·LS (349/342 bits, one integer comparison) ⇒
   top39(N) = 38^N·LP − 38·37^N·LS > 0 for ALL N ≥ 1; the 38-point
   row-0 scan is verdict-equivalent to the true 39-point certificate
   for every N ≥ 1.  **The T38 kit can consume this; no erratum will
   be needed.**  (Lemma proved for the k = 38 objects only, like
   K8495/K8497.)

## Series updates (finite observations)

- identical stalls k = 28..38: 0, 2, 4, 4, 7, 5, 10, 9, 12, 14,
  **14**; deviant: 1, 0, 0, 1, 0, 3, 0, 3, 2, 1, **4** (record).
- f(55): 48−k for k ≤ 34; 49−k for k = 35..37; **50−k at k = 38**
  (the shift constant increments at k = 35 and k = 38; watch whether
  f(55) = 11 or 12 at k = 39).
- start gap: 3, 2, 1, **2** at k = 35..38.
- failure type: pair/solo alternates with k parity for seven
  consecutive k (32..38).
- first pass N = a0(k)−k continues: 92, 95, **99**.
- lo(k) at the canonical base: 20,19,19,19,20,20,21,21,22,23,**23**
  (canonical-base-relative; see D2).  Transition width: 0,1,2,3,3,3,
  3,3,4,3,**4**.  j0-early rows: +{26},{29}.  Tie identity 11/11.
- a0(k): …, 123 (35), 128 (36), 132 (37), **137 (38)**, **142 (39)**.

## Limits

- k = 38 finite computation (plus the k = 35..38 lo-row sweeps, all
  finite).  The band-start shift, the lo(k) stall, the base plateau,
  the near-tie mechanism and the series updates are OBSERVATIONS, not
  universal claims.  The G6-pattern lemma is proved for the k = 38
  objects only.  The threshold model itself is K8490's (proved for
  all k).
- The verdict/exit plateau (bases 90..200) and the off-plateau
  behaviour (bases 60/70/80) are empirical window-choice observations
  at this k; no theorem about base-invariance of verdicts is claimed.
- The T38-EXACT kit remains the owner of the universal proof;
  nothing in this kit is a universal claim about d_38.
- check.py/build.py not run (PC unreachable, scheduled task); the
  generated-area rebuild is deferred to integration as usual.
- 11×11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS
  adjudication is the chain owner's prerogative.
