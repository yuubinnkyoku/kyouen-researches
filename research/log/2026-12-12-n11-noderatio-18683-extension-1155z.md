# 2026-12-12 n11 noderatio 18683 extension 1155z (third-party)

Session: independent 1155z long-lane session (same session as the 1155z
laneside addendum, commit 2c053d1f). Extends the 1115z node-ratio
analysis to the one lane it did not cover: the DONE 180th class-18683
lane (58/58).

Kit: `research/experiments/n11-lane-noderatio-18683-extension-1155z-20261212/`
(9 files incl. MANIFEST; fetch-back verified git blob SHA byte-exact).

Findings (NODERATIO18683_OK=8 BAD=0, both modes, pairs byte-identical):

1. Invariant holds on the fourth lane: 57/57 resolved 18683 pairs in
   band [1.10, 1.21], n=57 mean 1.1661 sd 0.0118 min 1.1420 max 1.2038.
   Pooled four lanes: n=188 mean 1.1542 sd 0.0162, 0 outside.
2. Lane-level center shift: 18683 mean 1.1661 is many within-lane sigma
   above 19299/20417/20423 (1.1449-1.1544). Screening heuristic should
   be per-lane calibrated; pooled band remains the outer guard.
3. Saturation signature: the result=0 row r6687 has ratio 1.00000003
   (both engines exhaust the 30M cap). Band screening must exclude
   saturated rows; ratio ~= 1.0 marks saturation, not anomaly.
4. WIN rows follow the invariant too (r6677 1.1564, r6689 1.1643): the
   ratio screens implementation consistency, not outcome.

Input CSV: 58 rows extracted verbatim from the 18683 primary raws,
byte-pinned; live mode re-extraction is row-for-row identical (58/58).

Epistemic state: 11x11 empty board UNKNOWN. No verdict consumed;
adoption-pending scratch values; WIN/LOSS adjudication chain-owner
only; nodes are df-pn ledger counts. check.py/build.py not run (no repo
checkout; n11-lane convention). Lanes read only.
