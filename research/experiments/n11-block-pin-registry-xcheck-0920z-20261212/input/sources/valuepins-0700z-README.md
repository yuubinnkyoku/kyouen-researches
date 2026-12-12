# n11 20417/20423 groundwork r6717+r6723 value-pin addendum (0650z, 2026-12-12)

Third-party (fresh repo-side long-term-lane session, ~06:37Z start)
value-pin registration for the LAST unpinned 18683-lane-derived
backward obligations of the future class-20417 and class-20423
preregs: **r6869==r6723 (class 20417, OB-c)** and **r6927==r6717
(class 20423, OB-c)**. The in-flight class-18683 lane (owner lineage
0450z claim -> 0510z relaunch -> 0614z relaunch 2) measured r6717 at
06:51:19Z (gate) / 06:52:47Z (third) and r6723 at 07:01:28Z (gate) / 07:02:01Z (third, the lane's final
row, LANE18683_DONE 07:02:01Z) on
2026-12-12; this kit reads the lane output dir READ-ONLY, verifies
the full batteries from primary raws, and registers the node-exact
pins that r6869 / r6927 must reproduce when the staged-unstarted
20417/20423 lanes eventually run. As a bonus it also registers the
FW2 pin **r8225==r6715 (class 20418)** -- the 20418 lane is not even
staged yet, but the r6715 measurement is landed and pinning it early
costs nothing.

Extends: the 20417/20423 prereg groundwork kit (17bf8a16, 0535z
session), its third-party xcheck (a08bfa8d/ce331fef/099955dc, 0545z
session), and the 18683 prereg obligations kit (86cccf90, FW3/FW4
rows). With these pins, the backward obligation tables become:

- class 20417: OB-a (r842) pinned, OB-b (r1995) pinned, OB-c
  (r6723) pinned HERE, OB-d (r6838, 19299 lane not started) PENDING,
  OB-e (r912) pinned.
- class 20423: OB-a (r835) pinned, OB-b (r1994) pinned, OB-c
  (r6717) pinned HERE, OB-d (r6837, 19299 lane not started) PENDING,
  OB-e (r914) pinned, OB-f (r6896==r6951) MUTUAL PAIR (intra-block,
  whichever of 20417/20423 runs first pins the other).

## Registered pins (from primary raws, full battery)

- **r6717** (class 18683, key 1152921642046849024:67109376, legal
  100): gate `2 12132825 15000000` (result 2, 4/4 node-exact
  battery), third `2 14301147 15000000 pair-identical` (A/B
  node-identical, == third.done). Lane log: START 06:49:40Z, gate
  06:51:19Z, third 06:52:47Z. Obligation: r6927 (class 20423) must
  reproduce node-exactly.
- **r6723** (class 18683, key 1152921642046849024:66048, legal 98,
  LAST queue row 58/58): gate `2 4719242 15000000` (result 2, 4/4
  node-exact battery), third `2 5449443 15000000 pair-identical`.
  Lane log: START 07:00:51Z, gate 07:01:28Z, third 07:02:01Z.
  Obligation: r6869 (class 20417) must reproduce node-exactly.
- **r6715** (class 18683, key 1153062242095203328:68720001024,
  legal 100): gate `2 9845678 15000000`, third `2 11644822 15000000
  pair-identical`. Lane log: START 06:46:05Z, gate 06:47:33Z, third
  06:48:52Z. Obligation: r8225 (class 20418, lane not staged) must
  reproduce node-exactly when it eventually runs.

No prior measurement of these keys exists on the 20417/20423/20418
side, so there is no WIN/LOSS conflict to check at registration
time; the conflict check fires when those lanes measure their rows.
Result 2 values are adoption-pending scratch measurements, NOT
verdicts.

## What was verified

1. **Battery from primary raws** (`scripts/verify_18683_forward_battery.py`,
   extended with the FW2 row; stdlib only): per row, gate .done ==
   battery value; pp1-pp4 all node-exact (result+nodes+budget),
   key-exact, legal == worklist legal; third A/B pair-identical,
   key-exact, result == gate result; third.done == third.A nodes.
   Live-mount run (after LANE18683_DONE): FINAL18683FWBATTERY_OK=8
   BAD=0 PENDING=0, run1 == run2 byte-identical, exit 0 (FW1
   re-confirmed == the 0630z kit 802a0c15 pin). Self-contained run with
   `LANE_OUTPUT_DIR=<kit>/input`: FW2+FW3+FW4 OK from the
   transported raws, run1 == run2 byte-identical, exit 0.
2. **Groundwork analysis rerun** (`scripts/analyze_block_dups.py`,
   byte-exact repo copy, blob sha a40ae971...): rerun twice AFTER
   r6717/r6723 landed -- both runs exit 0,
   FINALBLOCKGROUNDWORK_OK=5 BAD=0, byte-identical, and the two
   previously-PENDING OB-c rows now read
   `r6869==r6723 (class 18683): PIN gate [2 4719242 15000000] third
   [2 5449443 15000000 pair-identical]` and
   `r6927==r6717 (class 18683): PIN gate [2 12132825 15000000]
   third [2 14301147 15000000 pair-identical]`. This differs from
   the published 0545z snapshot output exactly in those two rows
   (timing dependency, same class as the 19299 kit's
   analyze-determinism note; the 20417/20423 OB-d rows remain
   PENDING until the 19299 lane runs).

## Self-containedness

`input/` carries the 24 primary raw files for r6715/r6717/r6723
(4x pp .out, .done, third.A, third.B, third.done per row, copied
read-only from the lane output dir after the .done markers landed).
The battery verifier reproduces with `LANE_OUTPUT_DIR=<kit>/input`.
The analyze script is mount-based by design (pinned worklist + live
lane outputs).

```
LANE_OUTPUT_DIR=<kit>/input python3 scripts/verify_18683_forward_battery.py
python3 scripts/analyze_block_dups.py
```

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all registered
result=2 values are adoption-pending scratch measurements; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. The 18683 lane was NOT touched read-write; the staged
19299/20417/20423 lanes remain NOT STARTED (output/ 0 files each,
re-checked at publication time). check.py/build.py not run (no repo
checkout; n11-lane convention).
