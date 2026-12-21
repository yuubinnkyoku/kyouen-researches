# n11 k17 415105 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `d8397d1e`, the
independent verification commit after the k17 adoption completion
log `5f534dad`; premeasure commit `52da97d2`, adoption declaration
`9e338e18`, adoption kit `3107e06d`, completion `5f534dad`,
independent verification `d8397d1e`). Single-owner
publish-then-execute; the published premeasure commit pre-registered
every measured delta and this reaudit CONFIRMED all of them
fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the NINTH worklist-head LOSS-row
adoption of the k01-k17 chain (k17 s5 415105, serving class 12264,
owner union [12264, 12304, 12337, 33514] graph-measured; only
12264 shared with the k16 row's union [12264, 12281, 12282,
30660]; the k16 co-owners are untouched by the k17 row):

- BASE `a0aeb868...` (6,924 rows WIN 234 / LOSS 6,690, k16 head
  of record; k16 adoption-reaudit kit parts `af9a15d7`..`5d4a3254`
  outputs as the BASE side, byte-reproduced on this host).
- SCEN `5d4106a5...` (6,925 rows WIN 234 / LOSS 6,691, k17 head
  of record; adoption kit `3107e06d`, declaration `9e338e18`,
  completion `5f534dad`, verification `d8397d1e`).

## Contents

- reaudit/scripts/refresh-adoption-k17-415105.py (sha `57229000`):
  byte-clone of the published k17 premeasure refresh (`a13eee20`;
  docstring / CACHE path only; the expected cache sha is
  byte-identical because the adopted head equals the premeasure
  SCEN cache byte-for-byte).  Run x3 pre-declaration, all outputs
  byte-identical: closure `784af18a`, per-root `58e86cc4`,
  summary `bb7597da` (differs from the premeasure summary
  `21a08eb0` in exactly the one cache-path field; the premeasure
  outputs were reproduced live on this host against the published
  adopted head, byte-exact, and the BASE-side k16 reaudit outputs
  were reproduced byte-exact before any SCEN run), worklist
  `d1a5c7b3` (3,713,234 B, UNPUBLISHED per size policy, pinned by
  sha). closure/per-root/worklist are byte-identical to the
  published premeasure SCEN outputs (commit `52da97d2`).
- scripts/measurer-adoption-k17-415105.py (sha `3511b505`):
  structural descendant of the k16 measurer (`ac82dafe`);
  re-verifies every pin (graph, update8, BASE/SCEN cache shas,
  increment, manifest, the three published hand-merge audits
  under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/
  390 identical; ladder 796 STAY with ZERO membership churn and
  ZERO rank churn - unlike the k15 adoption's rank-471 swap;
  serving class 12264 rank 1 unknown_now 25 -> 24 via its OWN row;
  DISCLOSED dual-frame owner arithmetic: the pre-registered full
  s4_cost counts 12304/12337/33514 = 106 -> 105, 112 -> 111,
  109 -> 108 via the SAME row, all off-ladder, no tie crossed,
  and the DIRECT superset-child counts measure 25 -> 24 (12264,
  both frames coincide), 90 -> 89 (12337), 88 -> 87 (33514) and
  58 -> 58 UNCHANGED (12304; the adopted row is a NON-IMMEDIATE
  descendant of 12304's mask) - both frames pinned fail-closed);
  update8 resolved 310 -> 311 at index 126, remaining_now 31,321,
  win-hit groups 40, groups_free_now 131; worklist 64,230 ->
  64,229 with new head s5 415106 key 1152921504606848033:268435456
  legal 88 (second row s5 415107 key 1152921504606848033:4 legal
  87, third row s5 415108 key 1152921513196782625:0 legal 87);
  joint greedy 43,163 -> 43,163 UNCHANGED, the SECOND zero-change
  step of the chain; exactly one per-root re-route root 5
  2,857 -> 2,856; group_best_options_nonfree 2,076; inputs 6,924
  -> 6,925 rows, LOSS 6,690 -> 6,691, cache_rows_in_universe
  1,080 -> 1,081, known_universe_indices 1,103 -> 1,104) plus the
  internal LOSS-row tamper battery (flip-to-WIN counterfactual
  win-hits ALL FOUR owner classes to unknown 34,331 / excluded_now
  189 exactly; delete restores BASE; append reproduces SCEN;
  tampered caches break the sha gate).  Run x3, census outputs
  byte-identical (accepted pin `d219cd09`).
- scripts/battery-external-k17-415105.py (sha `c8b2927c`):
  external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2
  (BASE closure byte-tamper), MT3 (adoption-manifest nodes
  tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed +
  clean control PASS (census byte-identical to the accepted pin);
  stdout log published as output/tamper-battery-stdout.log
  (`693fe5b0`).
- reaudit/output/{refresh-summary.json, closure-classes.csv,
  per-root-coverage.csv}: the SCEN-side refresh outputs (shas
  above); probe-worklist.csv UNPUBLISHED per size policy.
- output/census-deltas-k17-415105-adoption.json (sha `d219cd09`):
  the measured census deltas, written only after every fail-closed
  assertion passed.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12304, 12337,
33514 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
