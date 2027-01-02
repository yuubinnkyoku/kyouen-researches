# caps-m4row-enscan-threshold-k35 (2027-01-02, 0330z fast lane)

Threshold-model verification of the published k=35 E_N en-scan table
(T35-EXACT / K8493, kit `caps-m4row-t35exact-20270102`). Together with
K8491 (k = 31..34) and K8492 (k = 28..30) this closes the loop: **every
published en_scan kit (k = 28..35) is now reproduced from the
single-scalar threshold model of K8490 with zero mismatches.**

## Model (K8490, proved for all k)

Newton-coefficient transform is linear, so at base a0(k)−2 = 121 the
scaled Newton coefficients of E_i^N = 35^N·P_i − 35·34^N·S_i are

  s_j(N) = r(N)·ncP[i][j] − ncS[i][j],   r(N) = 35^(N−1)/34^N,

and the kit failure rule is  nbad = #{j : s_j < 0} + (1 if s_0 ≤ 0).
Row i fails at N iff nbad > 0. All arithmetic is exact (Fraction).

## Method

The published kit module `verify_t35exact.py` is imported from a repo
checkout (import-safe: gates under a main guard) and pinned by git blob
SHA `3f36104f…`. famP/famS are rebuilt with the kit's own g4
construction parameters, machine-read from the published source
(apts = range(47, 83), spts = range(47, 82), P35_s_coeffs(a, 34, 34),
R34p_s_coeffs(a), scan N = 55..88, scan points a = 121..155, A0 = 123,
NEXP = 88; every literal regex-extracted, none hand-typed).

Run (from anywhere, fail-closed, exit 1 on any mismatch):

```
python3 research/experiments/caps-m4row-enscan-threshold-k35-20270102/scripts/threshold_k35_scan.py <repo_root>
```

The recorded run used a repo-mirroring layout whose t35/K8494 files
are byte-identical to the published blobs (t35 script sha256
419b9455813c…, K8494 output sha256 4952db5bd352…).

## Results (all exact, finite, machine-checked; 1401 checks, status PASS)

| gate | content | result |
|------|---------|--------|
| G1 | published table reproduced, N = 55..88, 417 bad entries | 0 mismatches; first pass exactly NEXP = 88 = a0−k |
| G2 | ncP ≥ 0 (35×35); prefix support law; nonzero law (k+1)−i | all hold; row 0 must be read in its TRUE 36-point form (36 nonzero), the published 35-pt truncation only *appears* to break the law (35) |
| G3 | j=0 row-max census | **law re-broken at k=35**: rows 21..33 have jmax = k−i (TOP of support); rows 0..20 and 34 keep jmax = 0 |
| G4 | the 3 anomaly bundles | (57,14): early j∈{16..21} / late j∈{0..15}, j=0 late; (74,23): early {0..7} / late {8..12}, **j=0 early (k=31 row-26 type)**; (83,30): early {0,1,2} / late {3,4,5}, j=0 early; dips −6 / **−9 (deepest published, previous record −4 at k=28)** / −4 |
| G5 | full k=35 anatomy cross-check vs the K8494 output json (machine-read) | identical stalls [55,58,60,62,64,66,68,71,77] (9), deviant [56,73,82] (3), 21-row exit table, gap census, f(55)=14 (band-start law 48−k broken: 14 ≠ 13), start gap 3 — all exact |
| G6 | **row-0 truncation soundness lemma (new)** | see below |
| G7 | tamper battery | 7/7 in-memory mutations detected; plus 3 external scratch-repo tampers (table count / script body / K8494 anatomy) all exit 1; clean rerun byte-identical |

## G6: the 35-point row-0 evaluation is sound (no erratum needed)

The published t35 en_scan evaluates every row at 35 points
(a = 121..155), but deg(P_0) = 35, so for row 0 the true certificate
has 36 Newton coefficients; the published form drops the 36th,

  top36(N) = 35^N·LP − 35·34^N·LS,   LP = lead(P_0) ≠ 0, LS = lead(S_0) ≠ 0.

Machine proof that this is harmless: **LP > 34·LS** (one integer
comparison, LP 313 bits, LS 306 bits), hence for every N ≥ 1

  35·34^N·LS < 35·34^(N−1)·LP ≤ 35^N·LP  ⟹  top36(N) > 0,

so the omitted coefficient is always positive, the first 35
coefficients are shared (divided differences), and the 35-point and
36-point row-0 verdicts coincide for every N ≥ 1. Belt-and-suspenders
finite scans agree: top36 > 0 on N = 55..91 and the full 36-point
row-0 nbad equals the published 35-point nbad (= 0) at every
N = 55..88. The published row-0 data (row 0 never fails), the
T35-EXACT theorem, its N = 88 minimality, and K8494's k=35 row-0
anatomy are all sound. Rows i ≥ 1 have deg ≤ 34 (famP[i][35] = 0),
so the 35-point form is exact for them by degree.

## Structural findings (new beyond K8491/K8492)

1. **The j=0 row-max law is NOT monotone in k.** K8492 observed it
   "emerges" between k=30 and k=31 and holds through k=34 (k=31's
   row-26 exception a remnant). k=35 re-breaks it on a 13-row band
   with a clean pattern: rows 21..33 have the row-max threshold at
   j = k−i, the top of the row's support, while rows 0..20 and 34
   keep j = 0. Empirical, finite (k = 28..35 only).
2. **The nonzero law survives at k=35 in the true form.** The apparent
   row-0 break (35 nonzero vs (k+1)−0 = 36) is purely the 35-point
   truncation; in the 36-point form row 0 has exactly 36 nonzero
   entries, so count(i) = (k+1)−i holds for all 35 rows. The prefix
   support law (support = {j ≤ k−i}) also holds for every row.
3. **Anomaly mechanism census complete for k=35.** All three dips are
   bundle splits at the row's last failing N; two of three
   ((74,23), (83,30)) have j=0 in the early bundle — the k=31 row-26
   type — while (57,14) has j=0 late. Row 23's dip −9 is the deepest
   published count anomaly (k=28's −4 was the record).
4. **Fourth independent reproduction of the k=35 anatomy.** The
   threshold model reproduces the full K8494 anatomy (stalls, exits,
   gaps, f(55), start gap, anomalies) from scratch, after the T35
   kit's own run, the K8494 kit's recompute, and the K8494 table
   extraction.

## Limitations

- Finite computation for k = 35 (plus the already-published k = 28..34).
  The j=0 re-break, the truncation lemma, and the bundle structure are
  observations/lemmas about published objects, not universal claims
  about all k (the G6 lemma IS a proof for the k = 35 objects).
- check.py/build.py not run (PC unreachable at publication time);
  generated-region regeneration deferred to consolidation.

## Contents

- `scripts/threshold_k35_scan.py` — self-contained fail-closed verifier.
- `output/threshold_k35_report.json` — recorded run (status PASS,
  1401 checks, full model table and per-gate detail).
- `MANIFEST.sha256` — sha256 of README, script, output.
