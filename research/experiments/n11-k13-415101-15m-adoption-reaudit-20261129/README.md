# n11 k13 415101 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `b6dfd24d`, the k13
adoption completion log).  Single-owner publish-then-execute; the
premeasure commit `548d959f` pre-registered every measured delta and
this reaudit CONFIRMED all of them fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the FIFTH worklist-head LOSS-row
adoption of the k01-k13 chain (k13 s5 415101, serving class 12264,
owner union [12264, 12275, 12276, 34702] graph-measured):

- BASE `ad76f552...` (6,920 rows WIN 234 / LOSS 6,686, k12 head of
  record; k12 adoption-reaudit kit `5b6307d9` outputs as the BASE
  side, byte-reproduced on this host).
- SCEN `a53b5863...` (6,921 rows WIN 234 / LOSS 6,687, k13 head of
  record; adoption kit `eee95d36` + `601f73f6` + `0362ef27`,
  declaration `11be4796`, completion `b6dfd24d`).

## Contents

- reaudit/scripts/refresh-adoption-k13-415101.py (sha `ab589b35`):
  3-region byte-clone of the published k13 premeasure refresh
  (`73b8928e`; docstring / CACHE path / expected cache sha only).
  Run x3, all outputs byte-identical: closure `bdfd369c`, per-root
  `375f7f7a`, summary `f89f3591` (differs from the premeasure
  summary `0958b404` in exactly the one cache-path field), worklist
  `aec7ffed` (3,713,449 B, UNPUBLISHED per size policy, pinned by
  sha).  closure/per-root/worklist are byte-identical to the
  published premeasure SCEN outputs (commit `548d959f`).
- scripts/measurer-adoption-k13-415101.py (sha `68a0ebf2`):
  structural descendant of the k12 measurer (`8faa5433`); re-verifies
  every pin (graph, update8, policy, quarantine, board, BASE/SCEN
  cache shas, increment, manifest, the three published hand-merge
  audits under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/390
  identical; ladder 796 STAY with ZERO rank churn; serving class
  12264 rank 1 unknown_now 29 -> 28 via its OWN row; co-owners
  12275/12276/34702 drop 107 -> 106, 111 -> 110, 107 -> 106
  off-ladder; update8 resolved 306 -> 307 at index 122,
  remaining_now 31,321, win-hit groups 40, groups_free_now 131;
  worklist 64,234 -> 64,233 with new head s5 415102 key
  1152921504615236641:0 legal 92, second row s5 415103 legal 78;
  joint greedy 43,171 -> 43,170; exactly one per-root re-route
  root 5 2,861 -> 2,860; group_best_options_nonfree 2,076; inputs
  6,920 -> 6,921 rows, LOSS 6,686 -> 6,687, cache_rows_in_universe
  1,076 -> 1,077, known_universe_indices 1,099 -> 1,100) plus the
  internal LOSS-row tamper battery (flip-to-WIN counterfactual
  win-hits ALL FOUR owner classes to unknown 34,331 / excluded_now
  189 exactly; delete restores BASE; append reproduces SCEN;
  tampered caches break the sha gate).  Run x3, census outputs
  byte-identical: output/census-deltas-k13-415101-adoption.json
  (accepted pin `72e65bf9`).
- scripts/battery-external-k13-415101.py (sha `e7ef0a05`): external
  tamper battery MT1-MT4 (SCEN verdict flip, BASE closure tamper,
  manifest nodes tamper, SCEN worklist row deletion) 4/4
  fail-closed + clean control PASS (census byte-identical to the
  accepted pin); stdout in output/tamper-battery-stdout.log
  (`7cb9cd1b`).

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.  The
standard 11x11 empty board: UNKNOWN.  All 19 central-reply roots:
UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12275, 12276,
34702 included): UNKNOWN.  Nodes and wall_s are bookkeeping.  This
lane runs without access to the user's computer (scheduled task);
publication is via the GitHub API only.
