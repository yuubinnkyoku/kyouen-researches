# Gate battery rows 545-703 completion (143rd host gate lane)

Standard 11x11, third-impl scratch worklist rows 545-703 (three closure-class
segments), gate-engine 4-pass confirmation battery. This kit publishes the
completed battery and its assembly for all 159 rows:

- class 13758 segment: rows 545-597 (53 rows)
- class 14103 segment: rows 598-650 (53 rows)
- class 16513 segment: rows 651-703 (53 rows)

## What was measured

Protocol per row (identical to the 120th-lane gate battery): 4 independent
fresh-cold passes of the gate engine (`host_bin --n=11 --memo=22 --only=5
--exact-order=count --exact-replay=<row input> --exact-replay-budget=<cap>`)
at the 15M-node cap; node-exactness across the 4 passes asserted on replay
fields 4-8 (legal, is_or, budget, result, nodes). If 4/4 INDET at 15M, a
decisive 30M battery (4 more passes) is run. The k18 calibration row is
re-verified at every battery start against the published pin
(`88,0,15000000,2,2794769`, pair-identical).

Engine binary sha256 prefix `36542394eb3f7ab0` (same binary as all battery
starts recorded in `output/gate-battery-143h.log`; binary not included,
node-exactness is the acceptance criterion per lane convention).

## Results (gate engine, adoption-pending scratch, verdicts NOT consumed)

| segment | rows | WIN(1) | LOSS(2) | 30M escalations |
|---|---|---|---|---|
| 13758 | 545-597 | 3 (574, 582, 585) | 50 | 574 |
| 14103 | 598-650 | 11 (598, 599, 601, 608, 617, 618, 622, 635, 636, 638, 649) | 42 | 608, 611, 616, 617, 648 |
| 16513 | 651-703 | 46 | 7 (666, 670, 677, 683, 689, 691, 694) | 657, 658, 660, 665, 667, 669, 673, 674, 678, 679, 684, 685, 690, 693, 695 |

All 159 rows gate-decisive (no gate-indef rows). Every row agrees with the
published third-impl premeasure verdicts (127th/128th-129th/131st hosts) on
key, legal and verdict: `asm/verify-report.txt` reports `agree_third=1` for
159/159 rows and `BAD=0`. Node counts differ between the two implementations
by design; agreement is at verdict level (plus key/legal identity).

## Sources

Three gate-engine raw sources are consolidated by `scripts/assemble_gate_results.py`:

- A: rows 545-574, run 2026-12-05 01:18-02:13Z by the 120th-lane session
  (naming `r{row}.pp{p}.out`, 15M = pp1-4, 30M = pp5-8). Unpublished until
  this kit.
- B: 16513 rows 651,652,653,654,660,666,670,677,683,689,691,694,695, run
  2026-12-05 14:49-15:12Z by the 16513-gate-kit session. Unpublished until
  this kit.
- C: rows 575-650 plus the remaining 16513 rows, run 2026-12-06 00:26-04:35Z
  by the 143rd-host gate lane sessions (battery starts 00:26:14Z, 01:21:35Z,
  and the completion session 03:38-04:35Z which finished rows 673-703 minus
  rows already done).

`output/gate-battery-143h.log` is the unmodified primary battery log of
source C (all battery starts, per-row 4/4 node-exactness results, escalations,
deadline stops, and the final `GATE_LANE_DONE`).

## Verification stack

1. Per-row 4/4 (or 4+4) node-exactness asserted by the battery script at run
   time (fields 4-8 of the replay line, wall excluded).
2. `scripts/assemble_gate_results.py` independently re-parses every per-pass
   raw file, re-asserts node-exactness per row, resolves the decisive cap,
   cross-checks key/legal/verdict against `ref/third*.csv`, and emits
   `asm/verify-report.txt` (`BAD=0`).
3. `.done` files (battery verdict records) cross-checked against the
   assembled results CSV for all 116 source-C queue rows: 116/116 exact
   (cap, verdict, nodes).
4. Coverage check: assembled results cover rows 545-703 completely
   (159/159, no missing rows).
5. Input integrity: `scen/input-sha256.txt` pins sha256 of all 130 input
   CSVs (k18 + rows 575-703); verified 130/130 OK before the completion runs.

## Files

- `queue.txt` - source-C run queue (116 rows; 13 gate-confirmed 16513 rows
  excluded, they are source B)
- `input/` - replay input CSVs (k18 calibration + rows 575-703)
- `ref/` - published third-impl premeasure results (cross-check reference)
  and segment queues
- `scen/` - input sha256 pins, segment queues, battery queue
- `scripts/gate-battery-143h.sh` - battery driver (unmodified lane script,
  resume-safe, reset-safe: skips rows with a valid `.done`, skips passes
  whose `.out` contains `# replay_done`)
- `scripts/gate-battery-143h-row.sh` - one-line derived copy of the battery
  script (QUEUE_FILE parameterization, diff = 1 line) created by the
  completion session to run rows individually under the 300s command cap
- `scripts/assemble_gate_results.py` - assembly + verification
- `output/gate-battery-143h.log` - primary battery log (source C)
- `asm/` - per-segment results CSVs, consolidated per-pass raws
  (all resolving passes incl. wall_s), verify report

## Honesty / incidents

- Two bash-command timeouts (300s cap) killed the battery mid-row during the
  completion session (r678 and r693, both during the 30M escalation passes).
  Both rows were completed by follow-up invocations that reused the already
  finished passes (the battery is resume-safe at pass granularity); all
  passes of both rows are node-exact and are re-verified by the assembly.
  The timeouts are visible in the log as battery restarts without a
  `DEADLINE_STOP` for the interrupted start.
- The 143rd host number is shared with the parallel verification-kit session
  (143rd host kits 1-7); the gate lane artifacts are named `143h` throughout.
- Verdicts are adoption-pending scratch; WIN/LOSS rulings remain with the
  chain owner. nodes/wall_s are df-pn bookkeeping.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third move
{100,108}, S2, and all closure classes (12643/13758/14103/16513) remain
UNKNOWN at all times. This kit is a gate-engine measurement and confirmation
of third-impl scratch rows only; no verdict is consumed and no win/loss
claim is made about the empty board.
