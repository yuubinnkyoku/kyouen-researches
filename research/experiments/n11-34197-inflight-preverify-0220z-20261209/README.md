# n11 34197 lane third-party inflight preverify ~0220Z 2026-12-09 (read-only live snapshot, not the lane owner)

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this experiment; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only live-snapshot pre-verification of the 217th class-34197
lane (probe worklist rows 3004-3059, 56 rows) by a third-party
session (the ~02:10Z long-term-lane session that reclaimed
14161/14168/14170/8583, claim 526dd133). The lane is owned and ACTIVELY
DRIVEN by the parallel ~02:06Z session (reclaim bf55f70a 01:41:41Z;
r3050 gate in flight during the snapshot). This kit writes nothing
into the lane directory; all reads are from the knowledge mount.

## Parser

Byte-identical re-run of the parser published in kit 67b9dcf6
(`research/experiments/n11-lane-preverify-15601-34197-20261208/scripts/preverify_34197.py`),
sha256
`6d9caef8650d0f4cabb46ffa10909a4da422f950897fb897a7b3dff6f2dcd81d`
(cmp-verified against the repo blob before the run; copy included
here as `scripts/preverify_34197.py`). No code changes. The parser
re-derives every completed row's verdict from the raw per-pass gate
transcripts and third A/B files only (no .done trust), cross-checked
against the .done / .third.done markers.

## Snapshot

- Snapshot window ~02:17-02:18Z: rows 3004-3049 measured (46 rows;
  r3049 closed 02:14:13Z LOSS(2) two-impl), r3050 in flight since
  02:14:16Z (gate pp1-2 @15M written), r3051-r3059 pending.
- 2 runs, byte-identical outputs, exit 0 both (`report-*-run1.txt`
  / `report-*-run2.txt`, cmp clean).
- `manifest-34197-0220z.txt`: sha256 of all 616 files in the lane
  output dir at ~02:20Z (live dir; r3050 partials included as
  snapshot; no read errors).

## Result (headline)

- **rows total=56 PASS=46 FAIL=0 PENDING=10. PREVERIFY_BAD=0.**
- **PASS verdicts: 5 WIN / 39 LOSS / 2 INDET.**
- vs the owner's 17:52Z Dec-8 preverify (67b9dcf6: 20 PASS 3W/16L/1I
  + 1 then-FAIL r3024 third.done-missing race): +26 rows, and the
  r3024 FAIL is resolved (third.done `0 30000001 30000000 indef`
  now exists; row is a clean full-INDET at 30M).
- Two-impl agreement: 44/46 (39 LOSS + 3 WIN two-impl rows, all
  gate 4/4 node-exact + third A/B node-identical); 2 INDET rows
  are gate+third runlimit at 30M (see below).
- Verdict detail: 3 two-impl WINs r3013 (gate @6,674,221 + third
  @7,828,962 @15M), r3014 (gate @10,959,714 + third @13,066,851
  @15M), r3045 (gate 30M WIN(1) @19,511,061 after 15M INDET +
  third pair WIN(1) @23,013,161 @30M clean); 39 two-impl LOSS;
  2 gate-only WINs r3006 (externally resolved WIN(1) two-impl by
  the r3006 third-60M battery: third pair @30,500,189 @60M clean)
  and r3029 (owner preregistered the third-60M battery at 02:15:35Z,
  commit a9b347c2, launch in flight); 2 full INDETs r3005 (externally
  resolved LOSS(2) @100M by the 232nd kit; lane raws show 30M indef)
  and r3024 (gate+third indef @30M; the staged 100M battery
  `_n11-r3024-indef100m-battery-20261208` has never run - script
  present, output dir empty).

## Dupkey scan (see dupkey-scan-0220z.txt)

46 measured rows vs the pinned 2230Z-census ledger parts (1,258
rows) and vs the .done rows of 18 raws-present lanes: exactly the 2
known cross-lane dup anchors r3013=r659 and r3014=r696, both
re-verified node-exact this session (gate node counts identical;
34197 adds the first third-side measurements). 0 new dup candidates,
0 intra-segment dups. Pending obligations r3054=r1174 / r3058=r1175
(LOSS(2) expected) remain unmeasured.

## Pins (verified this session)

host_bin 36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...,
probe-worklist.csv 202992f5434aeeaa..., k18.input.csv
40a6aa78aa4eb769... (4/4 fleet-identical).

## Epistemic state

11x11 UNKNOWN at all times. check.py / build.py not run (no repo
checkout; customary disclosure). User's computer unreachable
(scheduled task run).
