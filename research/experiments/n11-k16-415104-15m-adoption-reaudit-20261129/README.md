# n11 k16 415104 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `cbff0ba4`, the
independent verification commit after the k16 adoption completion
log `2317c929`; premeasure commits `9990afa6` + `528a851e`,
adoption declaration `8e1a7e1e`, adoption kit `4373d013`,
completion `2317c929`, independent verification `cbff0ba4`).
Single-owner publish-then-execute; the published premeasure
commits pre-registered every measured delta and this reaudit
CONFIRMED all of them fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the EIGHTH worklist-head LOSS-row
adoption of the k01-k16 chain (k16 s5 415104, serving class 12264,
owner union [12264, 12281, 12282, 30660] graph-measured; only
12264 shared with the k15 row's union [12264, 12279, 12280,
34055]; the k15 co-owners are untouched by the k16 row):

- BASE `54aaa796...` (6,923 rows WIN 234 / LOSS 6,689, k15 head
  of record; k15 adoption-reaudit kit `4a5ebc40` outputs as the
  BASE side, byte-reproduced on this host).
- SCEN `a0aeb868...` (6,924 rows WIN 234 / LOSS 6,690, k16 head
  of record; adoption kit `4373d013`, declaration `8e1a7e1e`,
  completion `2317c929`).

## Contents

- reaudit/scripts/refresh-adoption-k16-415104.py (sha `c7ce71d3`):
  byte-clone of the published k16 premeasure refresh (`8534f6a4`;
  docstring / CACHE path only; the expected cache sha is
  byte-identical because the adopted head equals the premeasure
  SCEN cache byte-for-byte).  Run x3 pre-declaration, all outputs
  byte-identical: closure `1817ab5a`, per-root `df75f1df`,
  summary `2808548c` (differs from the premeasure summary
  `a0a16771` in exactly the one cache-path field; the premeasure
  outputs were reproduced live on this host against the published
  adopted head, byte-exact), worklist `c4d91103`
  (3,713,290 B, UNPUBLISHED per size policy, pinned by sha).
  closure/per-root/worklist are byte-identical to the published
  premeasure SCEN outputs (commits `9990afa6` + `528a851e`).
- scripts/measurer-adoption-k16-415104.py (sha `ac82dafe`):
  structural descendant of the k15 measurer (`04e540e8`); re-verifies
  every pin (graph, update8, policy, quarantine, board, BASE/SCEN
  cache shas, increment, manifest, the three published hand-merge
  audits under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/390
  identical; ladder 796 STAY with ZERO membership churn and ZERO
  rank churn - unlike the k15 adoption's rank-471 swap; serving
  class 12264 rank 1 unknown_now 26 -> 25 via its OWN row;
  co-owners 12281/12282/30660 drop their unknown DIRECT superset
  children 35 -> 34, 54 -> 53, 66 -> 65 via the SAME row, all
  off-ladder, no tie crossed (DISCLOSED adaptation: the
  pre-registered direct superset-child quantity is measured, and
  the full s4_cost counts 106 -> 105, 104 -> 103, 112 -> 111 are
  ALSO measured and pinned; both coincide at 26 -> 25 for 12264);
  update8 resolved 309 -> 310 at index 125, remaining_now 31,321,
  win-hit groups 40, groups_free_now 131; worklist 64,231 ->
  64,230 with new head s5 415105 key 1152921504606848033:8192
  legal 88 (second row s5 415106 key 1152921504606848033:268435456
  legal 88, third row s5 415107 key 1152921504606848033:4 legal
  87); joint greedy 43,163 -> 43,163 UNCHANGED, the FIRST
  zero-change step of the chain; exactly one per-root re-route
  root 5 2,858 -> 2,857; group_best_options_nonfree 2,076;
  inputs 6,923 -> 6,924 rows, LOSS 6,689 -> 6,690,
  cache_rows_in_universe 1,079 -> 1,080, known_universe_indices
  1,102 -> 1,103) plus the internal LOSS-row tamper battery
  (flip-to-WIN counterfactual win-hits ALL FOUR owner classes to
  unknown 34,331 / excluded_now 189 exactly; delete restores BASE;
  append reproduces SCEN; tampered caches break the sha gate).
  Run x3, census outputs byte-identical (accepted pin `5b2a0632`).
- scripts/battery-external-k16-415104.py (sha `ddb42420`):
  external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2
  (BASE closure byte-tamper), MT3 (adoption-manifest nodes
  tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed +
  clean control PASS (census byte-identical to the accepted pin);
  stdout log published as output/tamper-battery-stdout.log
  (`fee54e56`).
- reaudit/output/{refresh-summary.json, closure-classes.csv,
  per-root-coverage.csv}: the SCEN-side refresh outputs (shas
  above); probe-worklist.csv UNPUBLISHED per size policy.
- output/census-deltas-k16-415104-adoption.json (sha `5b2a0632`):
  the measured census deltas, written only after every fail-closed
  assertion passed.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12281, 12282,
30660 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
