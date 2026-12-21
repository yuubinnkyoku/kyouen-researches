# n11 gate-vs-third verdict agreement check (2026-12-07 ~21:2xZ): 906/906 rows agree across the two independent implementations, 0 true conflicts; the 3 same-cap discrepancies are third-side budget-boundary effects, each resolved by a node-identical higher-cap third pair

Experiment date: 2026-12-07 (~21:15-21:3xZ session). Long-term lane.
Point-in-time verification record, not a host kit (no host ordinal
consumed; census precedent).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn bookkeeping.**

## What this check is

Every lane row is measured twice, by two independent implementations:
the gate df-pn binary (`host_bin`, 4 fresh-cold passes, node-exact)
and the pinned `third_impl.js` (an A/B pair, node-identical). This
check tallies, for the first time system-wide, whether the two
implementations agree on the verdict for every row that has both
records (`rNNN.done` + `rNNN.third.done`).

Scope: the lane-era raw records (all `_n11-*-lane` dirs plus the
three indef-100m battery dirs). The pre-lane era (rows 1-544 etc.,
ledger-covered in the union census) is not covered here; its
two-implementation status lives in the earlier published kits.
151 gate-done rows were still awaiting their third record at
snapshot time (lanes in flight) and are not counted.

## Results (output/gate-vs-third-run2.txt, 21:2xZ)

- rows with both gate and third records: **906**
- direct verdict agreement: 903
- discrepancies: 3, all of the same shape (gate decisive at 30M,
  third INDET at its 30M cap = third-side budget boundary, NOT a
  verdict conflict), and all three resolved by node-identical
  higher-cap third pairs whose verdict equals the gate verdict:
  - r724: gate WIN(1) @26,474,935 (30M, 4/4) + third WIN(1)
    @31,766,947 (60M A/B pair, the 180th third-60M kit, second-host
    verified by the 190th kit)
  - r730: gate LOSS(2) @25,735,327 (30M, 4/4) + third LOSS(2)
    @31,233,637 (60M A/B pair, same 180th kit)
  - r660: gate WIN(1) @26,911,874 (30M, 4/4, re-measured by the
    209th-class16513 lane, node-exact vs the published 143rd
    battery) + third WIN(1) @32,196,566 (100M A/B pair,
    `r660.thirdx.100000000.A/.B` in the 209th lane output)
- **UNRESOLVED discrepancies: 0**
- effective two-implementation verdict agreement: **906/906**

Run 1 (output/gate-vs-third-run1.txt, ~21:18Z) is kept as the
intermediate record (905 rows, before one more row completed and
before the resolution pass was added to the script).

## Reproduction

`python3 scripts/gate_vs_third_check.py` (absolute paths to the
knowledge mount; minutes on a busy mount; lanes keep progressing
while it runs, so counts drift upward between runs).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed; this is a verification
record only.
