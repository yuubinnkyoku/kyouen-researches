# n11 15601 lane third-party inflight preverify ~0225Z 2026-12-09 (read-only live snapshot, not the lane owner)

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this experiment; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only live-snapshot pre-verification of the 219th class-15601
lane (probe worklist rows 2780-2835, 56 rows) by a third-party
session (the ~02:10Z long-term-lane session that reclaimed
14161/14168/14170/8583, claim 526dd133). The lane is owned and
ACTIVELY DRIVEN by the parallel ~02:06Z session (reclaim bf55f70a
01:41:41Z; r2815 third pair in flight during the snapshot). This
kit writes nothing into the lane directory.

## Parser

Byte-identical re-run of the parser published in kit 67b9dcf6
(`research/experiments/n11-lane-preverify-15601-34197-20261208/scripts/preverify_15601.py`),
sha256
`3d9d1d83a77807e873a3d096cd6df2f4800e65c98ee04ecb11d8f15b8c136113`
(cmp-verified against the repo blob lineage via the staging mount
copy; copy included here as `scripts/preverify_15601.py`). No code
changes.

## Snapshot

- Snapshot window ~02:23-02:24Z: rows 2780-2814 fully measured (35
  rows; r2814 closed 02:12:27Z WIN(1) two-impl), r2815 in flight
  (gate LOSS(2) @5,550,541 @15M done 02:16:23Z; third A@15M written
  02:19Z; third B in flight), r2816-r2835 pending.
- 2 runs, byte-identical outputs (`report-*-run1.txt` /
  `report-*-run2.txt`, cmp clean). Parser exit 1 both runs: the
  single FAIL is the live in-flight race on r2815 (third.done not
  yet written), disclosed and excluded; substantive PREVERIFY_BAD=0.
- `manifest-15601-0225z.txt`: sha256 of all 528 files in the lane
  output dir at ~02:25Z (live dir; r2815 partials included as
  snapshot; no read errors).

## Result (headline)

- **rows total=56 PASS=35 FAIL=1(race) PENDING=20. Substantive
  PREVERIFY_BAD=0.**
- **PASS verdicts: 10 WIN / 22 LOSS / 3 INDET.**
- vs the owner's 17:52Z Dec-8 preverify (67b9dcf6: 21 PASS 7W/13L/1I):
  +14 rows, 0 substantive failures.
- Two-impl agreement 32/35 (10 WIN + 22 LOSS, all gate 4/4
  node-exact + third A/B node-identical); 3 full INDETs at 30M
  (r2795/r2802/r2809, gate+third runlimit).
- Closeout blockers disclosed: the staged 100M batteries for r2795
  and r2802 have NEVER RUN (output dirs empty), and r2809 has no
  battery staged. These three rows block a fully-secured 15601
  closeout (with the 20 pending rows).

## Dupkey scan (see dupkey-scan-0225z.txt)

36 gate-done rows vs the .done rows of 18 raws-present lanes: 0
cross-lane duplicate keys, 0 intra-segment dups. No dupkey
obligations attach to the measured rows at this snapshot.

## Pins (verified this session)

host_bin 36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...,
probe-worklist.csv 202992f5434aeeaa..., k18.input.csv
40a6aa78aa4eb769... (4/4 fleet-identical).

## Epistemic state

11x11 UNKNOWN at all times. check.py / build.py not run (no repo
checkout; customary disclosure). User's computer unreachable
(scheduled task run).
