# n11 k19 415107 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `cbb205d5`, the
fast-lane K1427 AG(2,7) commit directly after the k19 adoption kit
`aa2de722` + full-length fix `e0d8805e`; premeasure commit
`2efe38c6`, adoption declaration log `0c19e288`, adoption kit/
completion log `4e209f9b`; reescalation chain `a3c53165`/
`c7329b1a`/`0939fb5d`/`05d1f800`).  Single-owner
publish-then-execute; the published premeasure commit
pre-registered every measured delta and this reaudit CONFIRMED all
of them fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the ELEVENTH worklist-head LOSS-row
adoption of the k01-k19 chain (k19 s5 415107, serving class 12264,
owner union [12264, 12303, 12328, 28007] graph-measured; only
12264 shared with the k18 row's union [12264, 12324, 12333,
24629]; the k18 co-owners are untouched by the k19 row):

- BASE `0efa02ca...` (6,926 rows WIN 234 / LOSS 6,692, k18 head
  of record; k18 adoption-reaudit kit parts `c15f7e4d`..`8d07692c`
  outputs as the BASE side, byte-reproduced on this host).
- SCEN `eb147098...` (290,392 B, 6,927 rows WIN 234 / LOSS 6,693,
  k19 head of record; adoption kit `aa2de722`, full-length fix
  `e0d8805e`, declaration log `0c19e288`, completion log
  `4e209f9b`, premeasure `2efe38c6`).

## Contents

- reaudit/scripts/refresh-adoption-k19-415107.py (sha `fd8e1503`):
  byte-clone of the published k19 premeasure refresh (`ede10c1d`;
  docstring / CACHE path only; the expected cache sha is
  byte-identical because the adopted head equals the premeasure
  SCEN cache byte-for-byte).  Run x3 pre-declaration, all outputs
  byte-identical: closure `d7ca2904`, per-root `66c87df4`,
  summary `1fb95dc9` (differs from the premeasure summary
  `4a1052ba` in exactly the one cache-path field; the premeasure
  outputs were reproduced live on this host against the published
  adopted head, byte-exact, and the BASE-side k18 reaudit outputs
  were reproduced byte-exact before any SCEN run), worklist
  `afa452d2` (3,713,120 B, UNPUBLISHED per size policy, pinned by
  sha).  closure/per-root/worklist are byte-identical to the
  published premeasure SCEN outputs (commit `2efe38c6`).
- scripts/measurer-adoption-k19-415107.py (sha `37a69c60`):
  structural descendant of the k18 measurer (`554461d0`);
  re-verifies every pin (graph, update8, BASE/SCEN cache shas,
  increment, manifest, the three published hand-merge audits
  `64bf2afb`/`307eddf6`/`a4b097c1` under the G6 AMENDMENT,
  BASE-side reaudit output shas) fail-closed, then CONFIRMS all
  ten pre-registered delta items of the declaration (ZERO
  class-status flips; census 34,334/186/39/390 identical; ladder
  796 STAY with ZERO membership churn and ZERO rank churn;
  serving class 12264 rank 1 unknown_now 23 -> 22 via its OWN row;
  DISCLOSED dual-frame owner arithmetic: the pre-registered full
  s4_cost unknown-count drops 12303/12328/28007 = 108 -> 107,
  111 -> 110, 106 -> 105 via the SAME row (the premeasure's
  "52/108/111/106" label named the total s4_cost boundary sizes,
  52 being 12264's boundary size - clarified here), all
  off-ladder, no tie crossed, and the DIRECT superset-child counts
  measure 23 -> 22 (12264, both frames coincide), 84 -> 83
  (12328), 81 -> 80 (28007) and 55 -> 55 UNCHANGED (12303; the
  adopted row is a NON-IMMEDIATE descendant of 12303's mask) -
  both frames pinned fail-closed); update8 resolved 312 -> 313
  ({415107}), remaining_now 31,321, win-hit groups 40,
  groups_free_now 131; worklist 64,228 -> 64,227 with new head
  s5 415108 key 1152921513196782625:0 legal 87 serving class
  12264 class_unknown_now 22 (second row s5 415109 key
  1152921538966586401:0 legal 85, third row s5 415110 key
  1152921573326324769:0 legal 76); joint greedy 43,163 -> 43,163
  UNCHANGED, the FOURTH zero-change step of the chain; exactly
  one per-root re-route root 5 2,855 -> 2,854;
  group_best_options_nonfree 2,076; inputs 6,926 -> 6,927 rows,
  LOSS 6,692 -> 6,693, WIN 234 unchanged) plus the internal
  LOSS-row tamper battery (flip-to-WIN counterfactual win-hits
  ALL FOUR owner classes to unknown 34,331 / excluded_now 189
  exactly; delete restores BASE; append reproduces SCEN; tampered
  caches break the sha gate).  Run x3, census outputs
  byte-identical (accepted pin `a957e434`).
- scripts/battery-external-k19-415107.py (sha `7a58bf96`):
  external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2
  (BASE closure byte-tamper), MT3 (adoption-manifest nodes
  tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed +
  clean control PASS (census byte-identical to the accepted pin);
  stdout log published as output/tamper-battery-stdout.log
  (`d9c19adb`).
- reaudit/output/{refresh-summary.json, closure-classes.csv,
  per-root-coverage.csv}: the SCEN-side refresh outputs (shas
  above); probe-worklist.csv UNPUBLISHED per size policy.
- output/census-deltas-k19-415107-adoption.json (sha `a957e434`):
  the measured census deltas, written only after every fail-closed
  assertion passed.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12303, 12328,
28007 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
