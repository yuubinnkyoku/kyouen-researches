# n11 1016-lane reclaim + relaunch (claim) — predictions pinned BEFORE launch

2026-12-09 ~14:3xZ long-lane session. After reclaiming 5746 (claim
84402257, closeout-queue rank 1), this session also claims the rank-2
head: class 1016, lane `_n11-172nd-class1016-lane`, stalled since
2026-12-08 22:55:28Z mid-r2175-third (same Dec 8 ~23:00Z env-death era
as 5746; no claimant since; shared-env proc scan at ~14:3xZ shows no
lane1016 process; latest main has no 1016 reclaim).

## Stall state (machine-checked this session, from primary files only)

- 10 rows fully closed (r2166-r2174, gate+third), r2175 gate-done
  (`2 2578893 15000000`, LOSS(2) @15M 4/4) with third missing, r2176-
  r2220 untouched (45 rows). k18cal.gate.ok present (calibration
  skipped on resume).
- Pins re-verified byte-exact: host_bin 36542394..., third_impl.js
  08ea958f..., probe-worklist.csv 202992f5..., k18.input.csv 40a6aa78...
- 1445Z census (d2d2b3b0) closeout-queue: 1016 is rank 2, 10/55
  measured, 45 remaining.

## Predictions pinned BEFORE launch (this commit)

`research/experiments/n11-1016-dup-predictions-1435z-20261209/
dup-partner-predictions-1016.txt` is a byte-identical copy of the lane
output pin (sha256
315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59),
written before the relaunch:

- 12 forward-dup rows (README prep map, string-key): r2173=r24342,
  r2175=r40913, r2183=r18695, r2186=r56685, r2188=r41116, r2191=r13027,
  r2197=r12655, r2198=r44971, r2199=r28821, r2201=r9555, r2207=r17434,
  r2209=r18064 (12 distinct partner classes, all partners UNMEASURED --
  no verdict expectations; first measurement creates the node-exact
  reproduction obligation for the other side).
- Pinned primaries for the already-measured dup rows: r2173 (gate
  LOSS(2) @2,280,500 + third @2,577,372 pair-identical) and r2175 (gate
  LOSS(2) @2,578,893; third pending, expect LOSS(2) pair-identical,
  ~3.0-3.1M nodes if decisive at 15M).

## Claim and launch

Resume-safe relaunch (same script, no nice, deadline +3h; SKIP guards
verified: 10 done rows skip; per-pass "# replay_done" guards intact).
r2175's third reruns first, then r2176-r2220. CPU budget note: with the
5746 duplicate-driver pair (disclosure 404ab828) this makes 3 node
processes fleet-wide, within the ~4 guideline; the 5746 duplicate
resolves when one of the two sessions ends.

## Epistemic status

11x11 empty board remains UNKNOWN. Verdicts NOT consumed;
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's;
nodes are df-pn ledger bookkeeping. check.py/build.py not executed in
this sandbox (repo checkout not present, disclosed per convention).
Personal computer unreachable (scheduled task run).
