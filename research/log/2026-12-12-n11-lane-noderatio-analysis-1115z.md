# 2026-12-12 n11 lane node-ratio analysis (1115z, third-party)

Session: 1050z long-lane third-party session, fourth block. Kit
published 11:14-11:17Z.

## Published

- Kit: `research/experiments/n11-lane-noderatio-analysis-1115z-20261212/`
  (commit 15694ab9bd08a6d531092f284d706c7f63a9ad53, 8 files,
  **fetch-back 8/8 git blob SHA byte-exact**).
- This session log (separate commit, per the 0950z MANIFEST convention).

## Findings (132 gate-done rows at the ~10:50Z mount snapshot)

1. **third/gate node-ratio invariant**: n=131 pairs, mean 1.1490,
   sd 0.0151, min 1.1176, median 1.1493, max 1.2060. Proposed anomaly
   band [1.10, 1.21] for future rows; 0 of 131 outside. The
   independent third engine consistently expands ~1.15x the gate
   engine's df-pn ledger nodes — a cheap cross-engine screening
   heuristic for pin adoption.
2. **Escalation census**: only 20423 r6908 and r6912 (15M INDET ->
   30M result=2). 19299 0/58, 20417 0/51. All 132 rows result=2
   (adoption-pending scratch; no verdict consumed).
3. **nodes~legal pooled r2 = 0.015** (n=132): node cost is NOT
   predictable from legal count; coordinator cost estimates must use
   measured medians, not legal-count proxies.
4. **Pace projection** (lane logs): 20417 median 122s/row (last-20
   128s), 8 rows remaining -> ~17 min (~11:25Z ETA); 20423 median 144s
   (last-20 160s), 35 rows remaining -> ~93 min (~12:40Z ETA).
   Projections, not commitments.

Script `scripts/analyze_noderatio.py`: CSV mode and live-mount mode,
both exit 0, deterministic (x2 byte-identical), modes agree modulo the
single `# mode:` line. FINAL `NODERATIO1115Z_OK=5 BAD=0`.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances. The
ratio invariant is an empirical regularity of the two current engine
builds, not a theorem. check.py/build.py not run (no repo checkout;
n11-lane convention). The user's computer was not reachable
(scheduled task run). Lane outputs were read only; no driver was
launched or touched.
