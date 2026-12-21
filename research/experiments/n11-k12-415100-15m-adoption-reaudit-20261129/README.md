# n11 k12 415100 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `86175b2e`, the k12
adoption completion log).  Single-owner publish-then-execute; the
premeasure commit `c5708906` pre-registered every measured delta and
this reaudit CONFIRMED all of them fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the FOURTH worklist-head LOSS-row
adoption of the k01-k12 chain (k12 s5 415100, serving class 12264,
owner union [12264, 12267, 12268, 34880] graph-measured):

- BASE `dd36b1df...` (6,919 rows WIN 234 / LOSS 6,685, k11 head of
  record; k11 adoption-reaudit kit `2c261504` outputs as the BASE
  side, byte-reproduced on this host).
- SCEN `ad76f552...` (6,920 rows WIN 234 / LOSS 6,686, k12 head of
  record; adoption kit `4dce7a04` + fix `2d9356a2`, declaration
  `09c11c88`, completion `86175b2e`).

## Contents

- reaudit/scripts/refresh-adoption-k12-415100.py (sha `bb2e93c9`):
  3-region byte-clone of the published k11 reaudit refresh
  (`0db5f2ad`; docstring / CACHE path / expected cache sha only).
  Run x3, all outputs byte-identical: closure `f09bedb8`, per-root
  `aab5113f`, summary `d1a7772f` (differs from the premeasure
  summary `4b6c9b06` in exactly the one cache-path field), worklist
  `ac11dc55` (3,713,502 B, UNPUBLISHED per size policy, pinned by
  sha).  closure/per-root/worklist are byte-identical to the
  published premeasure SCEN outputs (commit `c5708906`).
- scripts/measurer-adoption-k12-415100.py (sha `8faa5433`):
  structural descendant of the k11 measurer (`9a2bf11f`); re-verifies
  every pin (graph, update8, policy, quarantine, board, BASE/SCEN
  cache shas, increment, manifest, the three published hand-merge
  audits under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/390
  identical; ladder 796 STAY with ZERO rank churn; serving class
  12264 rank 1 unknown_now 30 -> 29 via its OWN row; co-owners
  12267/12268/34880 drop 96 -> 95, 103 -> 102, 99 -> 98 off-ladder;
  update8 resolved 305 -> 306 at index 121, remaining_now 31,321,
  win-hit groups 40, groups_free_now 131; worklist 64,235 -> 64,234
  with new head s5 415101 key 1152921504611042337:0 legal 87; joint
  greedy 43,172 -> 43,171; exactly one per-root re-route root 5
  2,862 -> 2,861; group_best_options_nonfree 2,076; inputs
  6,919 -> 6,920 rows, LOSS 6,685 -> 6,686, cache_rows_in_universe
  1,075 -> 1,076, known_universe_indices 1,098 -> 1,099) plus the
  internal LOSS-row tamper battery (flip-to-WIN counterfactual
  win-hits ALL FOUR owner classes to unknown 34,331 / excluded_now
  189 exactly; delete restores BASE; append reproduces SCEN;
  tampered caches break the sha gate).  Run x3, census outputs
  byte-identical: output/census-deltas-k12-415100-adoption.json
  (accepted pin `a27f2eff`).
- scripts/battery-external-k12-415100.py (sha `808d37ac`): external
  tamper battery MT1-MT4 (SCEN verdict flip, BASE closure tamper,
  manifest nodes tamper, SCEN worklist row deletion) 4/4
  fail-closed + clean control PASS (census byte-identical to the
  accepted pin); stdout in output/tamper-battery-stdout.log
  (`e74f47dd`).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12267, 12268,
34880 included): UNKNOWN.  Nodes and wall_s are bookkeeping.  This
lane runs without access to the user's computer (scheduled task);
publication is via the GitHub API only.
