# caps-m4row-enscan-threshold-k28-30 (2027-01-02, 0330z fast lane)

Third-party threshold-model verification of the three remaining published
E_N en-scan tables, k = 28, 29, 30. Together with K8491 (k = 31..34) this
closes the loop: **every published en_scan kit (k = 28..34) is now reproduced
from the single-scalar threshold model of K8490 with zero mismatches.**

## Model (K8490, proved for all k)

Newton-coefficient transform is linear, so at base a0(k)−2 the scaled
Newton coefficients of E_i^N = k^N·P_i − k·(k−1)^N·S_i are

  s_j(N) = r(N)·ncP[i][j] − ncS[i][j],   r(N) = k^(N−1)/(k−1)^N,

and the kit failure rule is  nbad = #{j : s_j < 0} + (1 if s_0 ≤ 0).
Row i fails at N iff nbad > 0. All arithmetic here is exact (Fraction).

## Method

The published kit modules `verify_t{28,29,30}exact.py` are imported
(import-safe: gates under a main guard) and famP/famS are rebuilt with the
kit's own g4 construction parameters, machine-read from the published
sources:

| k | apts | spts | P-family | S-family | base | published N range |
|---|------|------|-----------|-----------|------|-------------------|
| 28 | range(40,69) | range(40,68) | P28_s_coeffs(a,27,27) | R27p_s_coeffs(a) | 90 | 55..64 |
| 29 | range(41,71) | range(41,70) | P29_s_coeffs(a,28,28) | R28p_s_coeffs(a) | 94 | 55..68 |
| 30 | range(42,73) | range(42,72) | P30_s_coeffs(a,29,29) | R29p_s_coeffs(a) | 99 | 55..71 |

Run (from a repo checkout, fail-closed, exit 1 on any mismatch):

```
python3 research/experiments/caps-m4row-enscan-threshold-k28-30-20270102/scripts/threshold_k28_30_scan.py <repo_root>
```

Local kit copies used for the recorded run are byte-identical to the
published blobs (git blob SHA: t28 script 4f8a3dea…, t29 script a813577b…,
t30 script 9062e9f4…, t30 output 03ab89b6…; t29/t28 outputs fetched from
main directly).

## Results (all exact, finite, machine-checked; 324 checks, status PASS)

| k | table reproduced | first pass = a0−k | ncP ≥ 0 | nonzero law (k+1)−i | stalls | stall = missing exit | j=0 row-max exceptions |
|---|------------------|--------------------|---------|----------------------|--------|----------------------|--------------------------|
| 28 | EXACT (0 mismatches, N=55..64) | 64 ✓ | ✓ | ✓ | **0** (unique) | n/a | rows 20..26 |
| 29 | EXACT (N=55..68) | 67 ✓ | ✓ | ✓ | 3 = 2 nontrivial + 1 trivial post-pass | ✓ | rows 19..27 |
| 30 | EXACT (N=55..71) | 71 ✓ | ✓ | ✓ | 4 | ✓ | rows 19..28 |

Structural findings (new beyond K8491):

1. **j=0 row-max law is NOT a low-k phenomenon.** It holds for every failing
   row at k=32/33/34 and for all but row 26 at k=31 (K8491), but fails for
   most failing rows at k=28 (rows 20..26), k=29 (19..27), k=30 (19..28).
   The law "emerges" between k=30 and k=31; k=31's single row-26 exception
   is a remnant. Empirical observation only; no general-k claim.
2. **k=28 is the only published kit with zero stalls**, and it carries the
   deepest published staircase anomalies: N=60 {24:2} (count falls 6 → 2;
   four thresholds of row 24 exit at N=60 while one stays plus the constant
   term) and N=61 {25:3}. Both are bundle splits with early j=0 exit,
   mechanistically explained by the threshold table. k=29/30 staircases are
   perfectly uniform (count(i) = (k+2)−i) despite the j=0 exceptions, because
   those rows' j=0 thresholds exit in the same N-bundle as their row-max.
3. **k=29 is the only kit whose published scan range extends past the first
   pass** (N=68 after the first all-pass N=67); its third "stall" (67,68) is
   the trivial empty-empty pair.
4. Band law confirmed at k=28..30: at N=55 the failing rows are exactly
   (48−k)..(k−1), and first pass is exactly NEXP = a0(k)−k.
5. Stall counts across all seven kits: 0 (k=28), 2+1 (k=29), 4 (k=30),
   4 (k=31), 7 (k=32), 5 (k=33), 10 (k=34). No monotone law claimed.

## Tamper battery

Single-row tamper (published k=28 N=60 row-24 count 2 → 6) is detected:
status FAIL, exit 1. Restore re-runs PASS.

## Limitations

- Finite computation for k=28..30 (plus the already-published k=31..34).
  The j=0 emergence, stall-count growth, and anomaly structure are
  empirical observations, not theorems.
- T25..27 kits publish no en_scan table (their outputs predate the scan),
  so nothing below k=28 is verifiable this way.
- check.py/build.py not run (PC unreachable at publication time);
  generated-region regeneration deferred to consolidation.

## Contents

- `scripts/threshold_k28_30_scan.py` — self-contained fail-closed verifier.
- `output/threshold_k28_30_report.json` — recorded run (status PASS,
  324 checks, per-kit tables and structural fields).
- `MANIFEST.sha256` — sha256 of README, script, output.
