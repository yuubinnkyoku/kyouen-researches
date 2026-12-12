# n11 lane noderatio 18683 extension (1155z, 2026-12-12) — fourth-lane test of the third/gate node-ratio invariant: 57/57 resolved pairs in band, lane-level center shift (18683 mean 1.1661), saturation signature ratio≈1.0

## What this is

Independent 1155z long-lane session (same session as the 1155z laneside
addendum kit, commit 2c053d1f). Extends the 1115z node-ratio structural
analysis (`n11-lane-noderatio-analysis-1115z-20261212`, n=131 pairs over
the 19299/20417/20423 lanes, mean 1.1490 sd 0.0151, anomaly band
[1.10, 1.21]) with the one lane it did not cover: the DONE 180th
class-18683 lane (rows 6666-6723, 58/58 landed, lane-marker verdict mix
2 WIN / 55 LOSS / 1 INDET; the INDET row r6687 was later closed WIN(1) by
the external 60M two-impl battery, 0830z kit — lane markers unchanged).

## Findings (all from the pinned CSV; live mode cross-checks row-for-row)

1. **The invariant holds on the fourth lane.** All 57 resolved 18683
   pairs have third/gate ratio within [1.10, 1.21]:
   **n=57 mean 1.1661 sd 0.0118 min 1.1420 med 1.1655 max 1.2038**.
   Pooled over all four lanes: **n=188 mean 1.1542 sd 0.0162,
   0 outside the band** (19299 n=58 mean 1.1503, 20417 n=50 mean 1.1449,
   20423 n=23 mean 1.1544 at this session's ~10:50Z mount snapshot).
2. **Lane-level center shift (new structural fact).** The 18683 mean
   1.1661 is decisively above the other three lanes (1.1449-1.1544):
   the shift is ~0.011-0.021 against a within-lane sd of 0.0118 (n=57,
   sem ~0.0016), i.e. many sigma. The ratio distribution is tight
   per lane but its center moves per lane (class-dependent search-tree
   structure interacting with the implementation difference). The
   screening heuristic should therefore be **per-lane calibrated**
   (lane median ± a few lane-sd), with the pooled band [1.10, 1.21] as
   the coarse outer guard — which all 188 pairs still satisfy.
3. **Saturation signature (new guard for the heuristic).** The one
   result=0 (INDET, cap-exhausted) row, r6687, has third/gate ratio
   **1.00000003 ≈ 1.0** (gate 30000000, third 30000001 at the 30M cap):
   both engines exhaust the budget, so the ratio carries no
   implementation-difference signal. Band screening must EXCLUDE
   saturated rows; ratio ≈ 1.0 is the signature of saturation, not an
   anomaly. (The 1115z kit's three lanes had no saturated rows, so this
   failure mode was invisible there.)
4. **WIN rows also follow the invariant.** r6677 (5041501 → 5829819,
   ratio 1.1564) and r6689 (18065772 → 21034306, ratio 1.1643): the
   ratio band does not distinguish WIN from LOSS rows — it screens
   implementation consistency, not outcome. No verdict is consumed by
   anything in this kit; WIN/LOSS adjudication is chain-owner only.

## Checks

- **NEW script `scripts/analyze_noderatio_18683.py`** (disclosed as new;
  not byte-identical to the 1115z analyzer). Deterministic, stdlib only.
  - CSV mode (default, primary reproduction path; the 18683 lane is
    DONE so the CSV is stable): twice, byte-identical, exit 0.
  - Live mode (`LANE18683_DIR` set): re-extracts the 18683 lane from
    the mount, cross-checks **row-for-row identical to the pinned CSV
    (58/58)**, then re-extracts all four lanes and reports per-lane +
    pooled stats; twice, byte-identical, exit 0.
  - **`NODERATIO18683_OK=8 BAD=0`** in both modes.
- **Input**: `input/lane-rows-18683.csv` — 58 rows extracted from the
  18683 lane output (row, result, gate nodes, cap, third nodes, legal),
  fields copied verbatim from the primary raws; byte-pinned in MANIFEST.

## Relationship to the 1115z kit

Direct extension of its A2 axis (third/gate ratio). The 1115z kit's
analyzer is NOT rerun here (its LANES table has no 18683 entry and its
A3 check assumes all rows result=2, which 18683 violates by design);
the new script is the 18683-aware form. The 1155z laneside addendum kit
(commit 2c053d1f) reran the 1115z analyzer byte-identical on the three
in-flight lanes (132 rows, 131 pairs, 0 outside) — this kit adds the
fourth, DONE lane.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result fields are
adoption-pending scratch battery values copied verbatim; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). The user's computer was not reachable (scheduled task
run). Lanes read only; no driver launched.

## Reproduce

```
python3 scripts/analyze_noderatio_18683.py                     # CSV mode
LANE18683_DIR=/home/user/knowledge/kyouen-research/_n11-180th-class18683-lane \
python3 scripts/analyze_noderatio_18683.py                     # live mode
```

Both are deterministic: two consecutive runs are byte-identical.
