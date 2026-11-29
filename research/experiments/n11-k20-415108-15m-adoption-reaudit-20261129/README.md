# n11 k20 415108 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `6eab67e0`, the
k20 adoption kit commit; premeasure commit `9834c621`, adoption
declaration log `a56dca8b`, adoption kit/completion log
`2026-11-29-n11-k20-415108-15m-adoption-kit.md`; reescalation
chain `7104b6be`/`ab996b8f`/`047c906f`).  Single-owner
publish-then-execute; the published premeasure commit
pre-registered every measured delta and this reaudit CONFIRMED all
of them fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the TWELFTH worklist-head LOSS-row
adoption of the k01-k20 chain (k20 s5 415108, serving class 12264,
owner union [12264, 12284, 12285, 33304] graph-measured - a NEW
union sharing only 12264 with the k19 row's union [12264, 12303,
12328, 28007]; the k19 co-owners are untouched by the k20 row):

- BASE `eb147098...` (6,927 rows WIN 234 / LOSS 6,693, k19 head
  of record; k19 adoption-reaudit kit parts `5d8e9c47`..`4dd4da88`
  outputs as the BASE side, byte-reproduced on this host, worklist
  regen pin `afa452d2` included).
- SCEN `a6dfdd15...` (290,436 B, 6,928 rows WIN 234 / LOSS 6,694,
  k20 head of record; adoption kit `6eab67e0`, declaration log
  `a56dca8b`, kit log `2026-11-29-n11-k20-415108-15m-adoption-kit.md`,
  premeasure `9834c621`).

## Contents

- reaudit/scripts/refresh-adoption-k20-415108.py (sha `e34952e2`):
  byte-clone of the published k20 premeasure refresh (`22231609`;
  docstring / CACHE path only; the expected cache sha is
  byte-identical because the adopted head equals the premeasure
  SCEN cache byte-for-byte).  Run x3 pre-publication, all outputs
  byte-identical: closure `2d27605c`, per-root `08da0fde`,
  summary `d7026bda` (differs from the premeasure summary
  `119324a9` in exactly the one cache-path field; the premeasure
  outputs were reproduced live on this host against the published
  adopted head, byte-exact, and the BASE-side k19 reaudit outputs
  were reproduced byte-exact before any SCEN run - including the
  unpublished BASE worklist regen pin `afa452d2` 3,713,120 B),
  worklist `75f5358e` (3,713,067 B, UNPUBLISHED per size policy,
  pinned by sha).  closure/per-root/worklist are byte-identical to
  the published premeasure SCEN outputs (commit `9834c621`).
- scripts/measurer-adoption-k20-415108.py (sha `e4a38925`):
  structural descendant of the k19 measurer (`37a69c60`);
  re-verifies every pin (graph, update8, BASE/SCEN cache shas,
  increment, manifest, the three published hand-merge audits
  `409d358f`/`252575db`/`da95588c` under the G6 AMENDMENT,
  BASE-side reaudit output shas) fail-closed, then CONFIRMS all
  pre-registered delta items of the declaration (ZERO
  class-status flips; census 34,334/186/39/390 identical; ladder
  796 STAY with ZERO membership churn and ZERO rank churn;
  serving class 12264 rank 1 unknown_now 22 -> 21 via its OWN row;
  DISCLOSED dual-frame owner arithmetic: the pre-registered full
  s4_cost unknown-count drops 12284/12285/33304 = 105 -> 104,
  111 -> 110, 109 -> 108 via the SAME row, all off-ladder, no tie
  crossed, and the DIRECT superset-child counts - UNLIKE k19
  (where the row was a NON-IMMEDIATE descendant of 12303 only) -
  ALL FOUR direct frames drop: 22 -> 21 (12264, both frames
  coincide), 39 -> 38 (12284), 73 -> 72 (12285), 69 -> 68
  (33304); both frames pinned fail-closed); update8 resolved
  313 -> 314 ({415108}), remaining_now 31,321, win-hit groups 40,
  groups_free_now 131; worklist 64,227 -> 64,226 with new head
  s5 415109 key 1152921538966586401:0 legal 85 serving class
  12264 class_unknown_now 21 (second row s5 415110 key
  1152921573326324769:0 legal 76, third row s5 415111 key
  1152939096792892449:0 legal 87); joint greedy 43,163 -> 43,163
  UNCHANGED, the FIFTH zero-change step of the chain; exactly
  TWO per-root re-routes root 5 2,854 -> 2,853 and root 3
  5,432 -> 5,431 (versus k19's single root-5 reroute);
  group_best_options_nonfree 2,076; inputs 6,927 -> 6,928 rows,
  LOSS 6,693 -> 6,694, WIN 234 unchanged) plus the internal
  LOSS-row tamper battery (flip-to-WIN counterfactual win-hits
  ALL FOUR owner classes to unknown 34,331 / excluded_now 189
  exactly; delete restores BASE; append reproduces SCEN; tampered
  caches break the sha gate).  Run x3, census outputs
  byte-identical (accepted pin `cfb15cd6`).
- scripts/battery-external-k20-415108.py (sha `f524aff7`):
  external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2
  (BASE closure byte-tamper), MT3 (adoption-manifest nodes
  tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed +
  clean control PASS (census byte-identical to the accepted pin);
  stdout log published as output/tamper-battery-stdout.log
  (`ae6c9076`).
- reaudit/output/{refresh-summary.json, closure-classes.csv,
  per-root-coverage.csv}: the SCEN-side refresh outputs (shas
  above); probe-worklist.csv UNPUBLISHED per size policy.
- output/census-deltas-k20-415108-adoption.json (sha `cfb15cd6`):
  the measured census deltas, written only after every fail-closed
  assertion passed.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12284, 12285,
33304 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
