# 2026-12-12 n11 noderatio all-lanes census 1155z (third-party)

Session: independent 1155z long-lane session (same session as the 1155z
laneside addendum 2c053d1f and the 18683 extension a2994df4). Extends
the node-ratio measurement to every lane in the knowledge mount with
full two-implementation batteries: 46 lanes, 2474 rows, 2449 resolved
pairs.

Kit: `research/experiments/n11-lane-noderatio-all-lanes-census-1155z-20261212/`
(fetch-back verified git blob SHA byte-exact).

Findings (NODERATIOCENSUS_OK=6 BAD=0 CSV mode, 7 OK / 0 BAD live mode,
pairs byte-identical, live==CSV 2474/2474 row-for-row):

1. The 1115z band [1.10, 1.21] flags 27/2449 (1.1%) over the full
   census. Decomposition: (a) near-cap family — 152 resolved rows with
   gate or third >= 99% of cap (incl. 25 result=0 INDET rows), where
   the ratio compresses toward 1.0 and is uninformative; (b) genuine
   high-ratio clean rows up to 1.2427 (216th r5426, both engines well
   under cap).
2. Refined pooled law over clean rows (n=2297): mean 1.1612 sd 0.0194,
   min 1.1109 max 1.2427, 0 outside [1.09, 1.25].
3. Per-lane calibration: 46 lane means in [1.1361, 1.1846], lane sds in
   [0.0099, 0.0193], 0 of 2297 clean rows with per-lane |z|>4.
   Screening form for future rows: exclude result=0 + near-cap
   (>=99% cap either engine), then per-lane z-score (|z|>4), pooled
   [1.09, 1.25] as the outer guard.

Input CSV: 2474 rows extracted verbatim from the primary raws,
byte-pinned; live re-extraction row-for-row identical.

Epistemic state: 11x11 empty board UNKNOWN. No verdict consumed;
adoption-pending scratch values; WIN/LOSS adjudication chain-owner
only; nodes are df-pn ledger counts. check.py/build.py not run (no
repo checkout; n11-lane convention). Lanes read only.
