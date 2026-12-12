# n11 lane node-ratio structural analysis (1115z, 2026-12-12) — third/gate node-ratio invariant over 132 measured rows + escalation census + pace projection

## What this is

Third-party (1115z session) measured structural analysis of the three
n11 block lanes at the ~10:50Z knowledge-mount snapshot:
`_n11-181st-class19299-lane` (58/58 DONE), `_n11-182nd-class20417-lane`
(51 rows landed), `_n11-183rd-class20423-lane` (23 rows landed) —
132 gate-done rows in total. This is not a verification kit; it
extracts a cross-engine invariant and lane-pace measurements that the
verification line can reuse as a cheap anomaly detector.

## Findings

1. **third/gate node-ratio invariant (A2, the main finding).** Across
   all 131 rows with both engines' ledgers (58 + 50 + 23), the ratio
   third_nodes / gate_nodes is extremely tight:
   **mean 1.1490, sd 0.0151, min 1.1176, p25 1.1371, median 1.1493,
   p97.5 1.1760, max 1.2060.** The independent third implementation
   (third_impl) consistently expands ~1.15x the gate engine's (host_bin)
   df-pn ledger nodes on the same position at the same cap. Proposed
   reuse: any future lane row whose ratio falls outside the anomaly
   band [1.10, 1.21] deserves scrutiny before pin adoption. All 131
   rows are inside the band (0 outside).
2. **Escalation census (A3).** Only 20423 has escalated rows so far:
   r6908 (15M INDET -> 30M result=2 @ 15,066,255) and r6912
   (-> 30M @ 16,861,962). 19299: 0/58, 20417: 0/51. All 132 rows
   carry result=2 (adoption-pending scratch; no verdict consumed).
3. **Node cost is NOT predictable from the legal count (A4).** Pooled
   nodes~legal Pearson r2 = 0.015 (n=132; per-lane 0.005-0.167).
   Coordinator prioritization cannot use legal count as a cost proxy;
   the measured median is the only sound estimator.
4. **Pace projection (A5, from the lane logs at snapshot).** 20417:
   START->third-pair median 122s/row (last-20 median 128s), 8 rows
   remaining -> ~17 min (~11:25Z ETA). 20423: median 144s (last-20
   160s), 35 rows remaining -> ~93 min (~12:40Z ETA, escalation risk
   on the high side). These are projections, not commitments.

## Reproduce

```
python3 scripts/analyze_noderatio.py            # CSV mode (default)
LANE19299_DIR=... LANE20417_DIR=... LANE20423_DIR=... \
  python3 scripts/analyze_noderatio.py          # live mount mode
```

Both modes exit 0, are deterministic (two consecutive runs
byte-identical), and agree modulo the single `# mode:` line.
`input/lane-rows-1115z.csv` is the byte-pinned extraction
(132 rows + header) from the mount at kit-build time.

FINAL: **`NODERATIO1115Z_OK=5 BAD=0`** (both modes).

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn ledger counts, not distances. The
ratio invariant is an empirical regularity of the two current engine
builds, not a theorem; it is proposed as a screening heuristic only.
check.py/build.py not run (no repo checkout; n11-lane convention). The
user's computer was not reachable (scheduled task run). Lane outputs
were read only; no driver was launched or touched.
