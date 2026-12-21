# n11 14171 lane third-party inflight preverify ~0315Z 2026-12-09 (read-only live snapshot, not the lane owner)

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class are UNKNOWN at all
times. No verdict is consumed by this experiment; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
nodes/wall_s are df-pn bookkeeping, not win/loss distance.**

## What this is

Read-only live-snapshot pre-verification of the 218th class-14171
lane (probe worklist rows 2724-2779, 56 rows) by a third-party
session (the ~02:10Z long-term-lane session, claim 526dd133). The lane
is owned and ACTIVELY DRIVEN by the parallel ~02:06Z session
(r2772 in flight during the snapshot). This kit writes nothing into
the lane directory; all reads are from the knowledge mount.

## Parser

`scripts/preverify_lane.py` — the generic from-scratch V0-V4 parser
first published in the owner integrity audit kit (f23b70bc), itself
adapted from the 5160 from-scratch parser (kit 5e0cc901). No
owner-published parser existed for this lane. Checks: V0 fleet pins,
V1 input-vs-worklist, V2 backward string-key dup scan, V3 k18cal
fleet values, V4 INFLIGHT-THIRD live-race classification, plus full
per-row re-derivation from raw transcripts (no .done trust).

## Snapshot

- Snapshot window ~03:03-03:06Z: rows 2724-2771 measured (48 rows),
  r2772 in flight, r2773-r2779 pending.
- 2 runs, byte-identical outputs (`report-run1.txt` / `report-run2.txt`,
  cmp clean; exit 1 both = the 3 known README dups counted in
  PREVERIFY_BAD, 0 substantive).
- `manifest-14171-0315z.txt`: sha256 of all 667 files in the lane
  output dir at ~03:05Z (live dir; no read errors).

## Result (headline)

- **rows total=56 PASS=48 FAIL=0 PENDING=8. Substantive
  PREVERIFY_BAD=0** (3 counted = the README-disclosed backward dups,
  re-derived exactly: r2742=r1280, r2759=r585, r2766=r638).
- **PASS verdicts: 11 WIN / 36 LOSS / 1 INDET.**
- Two-impl agreement: 47/47 decisive rows (gate 4/4 node-exact +
  third A/B node-identical).
- **r2770 = full INDET** (gate 0 @30M indef + third 0 @30,000,001 @30M
  indef): the lane's closeout blocker. Disclosure: the owner session
  has staged an r2770 indef-100M battery (commit 309c70c2, "r2770/r2809
  100M batteries staged (full-INDET closeout assets)"); at snapshot the
  battery had not yet run to completion.
- **r2771 = WIN(1) two-impl** (gate 4/4 @5,365,380 @15M + third pair
  @6,297,761 @15M clean, closed 03:00:51Z, captured in this snapshot).
  Cross-lane significance (disclosed): r2771 is the backward-dup
  partner of 14161's pending r5793 (14161 README: "r5793 = r2771,
  unmeasured on both sides" at staging). r2771's measurement creates
  a node-exact reproduction obligation for r5793: expected WIN(1),
  gate @5,365,380 @15M, third @6,297,761 @15M pair-identical.
- V0 pins 4/4 (host_bin 36542394eb..., third_impl 08ea958ff...,
  worklist 202992f543..., k18.input 40a6aa78...); V1 56/56 exact;
  V3 k18cal OK.

## Epistemic footer

Standard 11x11 empty board remains UNKNOWN. This kit is a read-only
third-party snapshot verification of scratch lane rows; it does not
adjudicate, consume, or publish any verdict. All rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
check.py/build.py not run (no repo checkout; conventional disclosure).
Computer unreachable (scheduled-task execution).
