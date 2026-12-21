# n11 lane noderatio all-lanes census (1155z, 2026-12-12) — 46-lane calibration of the third/gate node-ratio screening law: near-cap exclusion family, refined outer band [1.09, 1.25], per-lane z-score form with 0 flags over 2297 clean pairs

## What this is

Independent 1155z long-lane session (same session as the 1155z laneside
addendum, commit 2c053d1f, and the 18683 extension, commit a2994df4).
This kit supersedes the calibration of the 1115z noderatio analysis
(`n11-lane-noderatio-analysis-1115z-20261212`: anomaly band [1.10, 1.21]
over n=131 pairs from 3 lanes) by running the same measurement over
EVERY lane directory in the knowledge mount that has full
two-implementation batteries: **46 lanes (43 DONE, 3 in flight at the
~10:50Z snapshot), 2474 rows, 2449 resolved pairs**.

## Findings (CSV mode + live mode agree; 6 OK / 0 BAD CSV, 7 OK / 0 BAD live)

1. **The 1115z band is too tight over the full census.** [1.10, 1.21]
   flags 27 of 2449 resolved pairs (1.1%). Decomposition of the 27:
   - **near-cap family (the important correction):** 152 resolved rows
     have gate or third at >= 99% of the resolving cap (e.g. 176th
     r5840 gate 29,642,973 / third 30,000,001 @30M; 217th r3029 gate
     29,892,243 WIN-form / third 30,000,001). When either engine
     exhausts its budget the ratio compresses toward 1.0 and carries no
     implementation-difference signal. This family includes
     result=0 INDET rows (25 over the census, ratio ~= 1.0) AND
     gate-resolved-but-third-exhausted rows (ratio 1.00-1.05). The
     1155z 18683 kit's saturation signature therefore generalizes to:
     **exclude any row with either engine >= 99% of cap**.
   - **genuine high-ratio rows:** clean rows reach 1.2427 (216th r5426:
     gate 20,912,015 / third 25,986,604 @30M, both well under cap) and
     1.2386 (167th r1405). These are legitimate search-cost variation,
     not anomalies — so the upper edge of a usable pooled band is
     ~1.243, not 1.21.
2. **Refined pooled law (clean rows, both engines < 99% of cap):
   n=2297, mean 1.1612 sd 0.0194, min 1.1109 max 1.2427,
   0 outside [1.09, 1.25].**
3. **Per-lane calibration is the right screening form.** 46 lane means
   span [1.1361, 1.1846] (median 1.1613); 46 lane sds span
   [0.0099, 0.0193] (median 0.0151). **0 of 2297 clean rows have
   per-lane |z| > 4.** Recommended screening for future lane rows:
   (a) exclude result=0 and near-cap rows; (b) flag per-lane |z| > 4
   against the lane's own resolved-row distribution (or the pooled
   [1.09, 1.25] as the coarse outer guard for a lane's first rows).
   The 1115z kit's own three lanes sit inside this law (19299 mean
   1.1503, 20417 1.1449, 20423 1.1544 — all within the lane-mean span).

## Checks

- **NEW script `scripts/analyze_noderatio_census.py`** (disclosed as
  new). Deterministic, stdlib only.
  - CSV mode (default, primary reproduction path): twice,
    byte-identical, exit 0 — `NODERATIOCENSUS_OK=6 BAD=0`.
  - Live mode (`LANE_CENSUS_LIVE=1`): re-extracts all 46 lanes from the
    mount, **cross-checks row-for-row identical to the pinned CSV
    (2474/2474)**, then the same checks — twice, byte-identical,
    exit 0 — `NODERATIOCENSUS_OK=7 BAD=0`.
- **Input**: `input/lane-rows-census-1155z.csv` — 2474 rows (lane, row,
  result, gate_nodes, cap, third_nodes), fields copied verbatim from the
  primary raws (gate .done + third.done); byte-pinned in MANIFEST.
- The in-flight lanes are pinned at this session's ~10:50Z snapshot
  state (20417: 51 rows, 20423: 23, 209th: 20); DONE lanes are stable.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result fields are
adoption-pending scratch battery values copied verbatim; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). The user's computer was not reachable (scheduled task
run). Lanes read only; no driver launched.

## Reproduce

```
python3 scripts/analyze_noderatio_census.py          # CSV mode
LANE_CENSUS_LIVE=1 python3 scripts/analyze_noderatio_census.py   # live mode
```

Both are deterministic: two consecutive runs are byte-identical.
