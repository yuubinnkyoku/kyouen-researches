# caps-m4row-enscan-threshold-k36-37 (2027-01-02, 0430z fast lane)

Pre-publication extension of the K8490/K8491/K8492/K8495 single-scalar
threshold program to **k = 36 and k = 37**, BEFORE the T36/T37-EXACT kits
are published, plus a forward extension of the just-published K8496
two-reading census (63012e53, k = 28..35) to the same two k.  The
k = 36 E_N scan was pre-run by the sibling lane as a finite observation
(log `101de35e`, on the published T35 kit machinery); this kit
re-derives it by TWO INDEPENDENT PATHS (direct exact-integer Newton
scan vs the K8490 threshold model), cross-checks every literal recorded
in the prelim log, and extends the whole program one more k (k = 37,
whose en_scan table has never been published in any form).  It also
machine-proves the row-0 truncation soundness lemma (the K8495 G6
pattern) for BOTH future kits in advance, and records the band-start /
start-gap / marginal-head structure across k = 35..37.

## Model (K8490, proved for all k)

Newton-coefficient transform is linear, so at base a0(k)−2 the scaled
Newton coefficients of E_i^N = k^N·P_i − k·(k−1)^N·S_i are

  s_j(N) = r(N)·ncP[i][j] − ncS[i][j],   r(N) = k^(N−1)/(k−1)^N,

and the kit failure rule is  nbad = #{j : s_j < 0} + (1 if s_0 ≤ 0).
Row i fails at N iff nbad > 0. All arithmetic is exact (Fraction).

## Method

The published kit module `verify_t35exact.py` is imported from a repo
checkout (import-safe: gates under a main guard) and pinned by git blob
SHA `3f36104f…`; its published output json must be ALL PASS.  The k = 36
objects are built per the published S-side convention (9th consumption,
as documented in the prelim log 101de35e):

  R_36(a,s)  = 35^35 · Q_36(a, (a−35+s)/35),
  R_35'(a,s) = 35^35 · (s+1) · Q_35(a, (a−35+s)/35),

(mult power = divisor = k−1), and the k = 37 objects per the same
convention (10th consumption, divisor 36).  Construction parameters:
k = 36: apts 48..84 (37 pts), spts 48..83 (36 pts), scan base 126 =
a0(36)−2, window N = 55..92 (prelim log 101de35e); k = 37: apts 49..86
(38 pts), spts 49..85 (37 pts), base 130 = a0(37)−2, window N = 55..95
(convention; a0(37) = 132 exact-confirmed in log 7d1e1c6f).  Every
shape parameter is require()-checked.  a0(36) = 128 and a0(37) = 132
are re-derived inside the kit (THRESH-FLIP conditions with a minimality
scan).  The k = 35 jmax census is re-derived on the published t35
parameters machine-read from the published source (C1), so the
three-k band claim is entirely in-kit.

Run (from anywhere, fail-closed, exit 1 on any mismatch; the report
json goes to stdout, the STATUS line to stderr):

```
python3 research/experiments/caps-m4row-enscan-threshold-k36-37-20270102/scripts/threshold_k36_37_scan.py <repo_root>
```

The recorded run used a repo-mirroring layout whose t35 files are
byte-identical to the published blobs.  Clean rerun is byte-identical;
an external tamper of the published t35 script (one comment byte) exits
1 at P0 (blob sha mismatch).

## Results (all exact, finite, machine-checked; 14539 checks, status PASS)

| gate | content | result |
|------|---------|--------|
| P0/P1 | provenance + a0 re-derivation | t35 script blob-pinned, published output ALL PASS; a0(36)=128, a0(37)=132 (minimality scans) |
| A1/B1 | k=36/k=37 construction | integrality everywhere; bivariate identity div^div·G_k = k^(a−k)R_k − k·div^(a−k)R_{k−1}' on a ∈ {a0, a0+1, 150} × s ∈ 0..k−1; deg_a validation at a ∈ {a0, a0+1, 165}; famP[0] deg_a = k, famP[i≥1] ≤ k−1, famS rows ≤ k−1 |
| A2/B2 | model vs direct scan | **0 mismatches both k**; k=36: N = 55..92, 500 bad entries, first pass 92 = a0−36; k=37: N = 55..95, 591 bad entries, first pass 95 = a0−37 (the published 7d1e1c6f NEXP forecast confirmed by two paths) |
| A3 | k=36 prelim cross-check (log 101de35e literals) | first pass 92; degenerate pair N=91/90 both {35:3}; tail staircase N=85..89; N=55 rows 13..35 counts 25..3 totalling 322; anomalies (56,13):22, (83,28):8 — all exact |
| A4/B3 | ncP laws | nonnegativity, prefix support j ≤ k−i, nonzero law (k+1)−i; row 0 in its TRUE (k+1)-point form has k+1 nonzero (the k-point scan form shares the first k) — law holds for ALL rows in true form, both k |
| A5/B4/C1 | jmax census (VALUE reading) | k=36: violations exactly rows 22..34, jmax = k−i; k=37: exactly rows 23..35, jmax = k−i; k=35 re-derivation: rows 21..33 (matches published K8495 G3 and K8496 F1). **K8496 F1 band law [lo(k), k−2] extends: lo(36)=22, lo(37)=23** (series k=28..37: 20,19,19,19,20,20,21,21,22,23); k=36 census base-robust (bases 100/126/128 identical) |
| A8/B7 | **K8496 two-reading extension to k=36/37** | D1 VALUE band as above; D2 EXIT-N: j0-early rows {28} at k=36, {31} at k=37 (published 5 rows → 7 total); D3 regime map within failing rows: strictly-decreasing starting at f(55) (13..19 / 12..20), transition band {20..23} at k=36 (**WIDTH 4, first ever**; published series 0,1,2,3,3,3,3,3 → …,4,3) and {21..23} at k=37, strictly-increasing ending exactly at k−2, tie identity t_{k−1,0}==t_{k−1,1} (published 8/8 → 10/10); D4 split-exit-bundle ⟺ count-anomaly bijection at both k (k=36 rows {13,28}, k=37 rows {12,31}), j0-early a 2/4 sub-type |
| A6 | k=36 anatomy | identical stalls 12 [57,59,60,62,64,66,68,70,73,75,78,90] (the degenerate pair (90,91) is the final exit-missing stall), deviant 2 [55,82], 23-row exit table, f(55)=13 = **49−k (the 48−k band-start law stays broken, 2nd consecutive k)**, start gap 2, dips (56,13):−3 and (83,28):−2 both at N=exit−1, no other count anomalies; failure type pair (even k; parity alternation 5th consecutive k) |
| A7/B6 | **row-0 truncation soundness (G6 pattern), proved for the k=36 and k=37 objects** | see below |
| B5 | k=37 anatomy (all new) | identical stalls 14 [56,58,59,61,63,64,66,68,70,72,74,77,80,83], deviant 1 [88], solo type N=94 {36:3} (parity alternation 6th consecutive k), f(55)=12 = 49−k (3rd consecutive), **start gap 1 (series 3, 2, 1 at k = 35..37)**, full staircase 39−i on rows 13..36, dip (89,31):−3 at exit−1, and the **MARGINAL BAND HEAD row 12** (see below) |
| G8 | tamper battery | 10/10 in-memory mutations of pinned expectations detected; plus the external script-tamper exit-1 above |

## G6 pattern: the k-point row-0 evaluation is sound at k = 36 AND k = 37

The future T36/T37 kits will evaluate every row at k points
(a = a0−2 .. a0−2+k−1), but deg(P_0) = k, so for row 0 the true
certificate has k+1 Newton coefficients; the k-point form drops the
top one,

  top_{k+1}(N) = k^N·LP − k·(k−1)^N·LS,  LP = lead(P_0), LS = lead(S_0).

Machine proof that this is harmless for BOTH k: **LP > (k−1)·LS** (one
integer comparison; k=36: LP 325 bits / LS 318 bits; k=37: 337 / 330),
hence for every N ≥ 1

  k·(k−1)^N·LS < k·(k−1)^(N−1)·LP ≤ k^N·LP  ⟹  top_{k+1}(N) > 0,

and the first k coefficients are shared (divided differences), so the
k-point and (k+1)-point row-0 verdicts coincide for every N ≥ 1.
Belt-and-suspenders finite scans: top > 0 on the whole window (+3) and
the true (k+1)-point row-0 verdict equals the k-point scan verdict
(row 0 never bad) on N = 55..92 / 55..95.  **The upcoming T36/T37 kits
can consume this: their k-point row-0 scans are verdict-equivalent to
the true (k+1)-point certificates for all N ≥ 1; no erratum will be
needed.**  (Lemma proved for the k=36/k=37 objects only, like K8495.)

## The marginal band head at k = 37 (new structure)

At k = 37 the failure band at N = 55 is rows 12..36, but the head row
12 is *marginal*: it fails with count 3 (only 2 thresholds above r(55),
plus a nonpositive constant term), exits immediately at N = 56, and
its count is 24 below the staircase standard 27 = (k+2)−12 — a dip of
**−24, the deepest ever recorded in the en_scan program** (previous
record −9 at k=35 row 23, K8495).  Row 11 (the 48−k prediction) is
clean on the whole window (0 thresholds above r(55)).  The full
staircase (k+2)−i holds on rows 13..36.  This is the first observed
band head that enters marginally instead of at full staircase depth.

## Series updates (finite observations)

- identical stalls k = 28..37: 0, 2, 4, 4, 7, 5, 10, 9, **12**, **14**;
  deviant: 1, 0, 0, 1, 0, 3, 0, 3, **2**, **1**.
- f(55): 48−k held for k = 28..34; **49−k for k = 35, 36, 37** (the
  K8494 break was not a one-off; the shifted value holds three
  consecutive k).
- start gap: 3, 2, 1 at k = 35, 36, 37 (monotone so far).
- failure type: pair/solo strictly alternates with k parity for six
  consecutive k (32..37): pair(32), solo(33), pair(34), solo(35),
  pair(36), solo(37) — the K8490/K8491 mechanism prediction confirmed
  twice more.
- first pass N = a0(k)−k continues: 92 = 128−36, 95 = 132−37.
- K8496 lo(k): 20,19,19,19,20,20,21,21,**22**,**23**; transition
  width: 0,1,2,3,3,3,3,3,**4**,**3**; j0-early rows: +{28} (k=36),
  +{31} (k=37); tie identity 10/10.

## Limits

- k = 36 and k = 37 finite computations (plus the k = 35 census
  re-derivation).  The K8496 lo(k)/transition series extensions, the
  49−k band-start, the start-gap series and the marginal-head structure
  are OBSERVATIONS, not universal claims (k = 38 watch items recorded).
  The G6-pattern lemmas are proved for the k = 36 / k = 37 objects
  only.  The threshold model itself is K8490's (proved for all k).
- The k = 36 cross-check target is the published prelim log 101de35e
  (finite observation, same T35 machinery); the independent path here
  is the K8490 model.  The T36-EXACT kit remains the owner of the
  universal proof; nothing in this kit is a universal claim about
  d_36/d_37.
- check.py/build.py not run (PC unreachable, scheduled task); the
  generated-area rebuild is deferred to integration as usual.
- 11×11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS
  adjudication is the chain owner's prerogative.
