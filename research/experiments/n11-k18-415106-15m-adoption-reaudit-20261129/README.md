# n11 k18 415106 15M canonical LOSS-row adoption reaudit kit (2026-11-29)

Declaration: DECLARATION.md in this kit (head pin `54fdd6d4`, the
fast-lane commit directly after the k18 adoption completion log
`7c059dd2`; premeasure commit `6b64e6d6`, adoption declaration
`1516021f`, adoption kit `b31a0a3e`, completion `7c059dd2`).
Single-owner publish-then-execute; the published premeasure commit
pre-registered every measured delta and this reaudit CONFIRMED all
of them fail-closed with ZERO deviation.

## What this kit is

The flip-census reaudit of the TENTH worklist-head LOSS-row
adoption of the k01-k18 chain (k18 s5 415106, serving class 12264,
owner union [12264, 12324, 12333, 24629] graph-measured; only
12264 shared with the k17 row's union [12264, 12304, 12337,
33514]; the k17 co-owners are untouched by the k18 row):

- BASE `5d4106a5...` (6,925 rows WIN 234 / LOSS 6,691, k17 head
  of record; k17 adoption-reaudit kit parts `1ad90396`..`426cb884`
  outputs as the BASE side, byte-reproduced on this host).
- SCEN `0efa02ca...` (6,926 rows WIN 234 / LOSS 6,692, k18 head
  of record; adoption kit `b31a0a3e`, declaration `1516021f`,
  completion `7c059dd2`, premeasure `6b64e6d6`).

## Contents

- reaudit/scripts/refresh-adoption-k18-415106.py (sha `0fbaafaf`):
  byte-clone of the published k18 premeasure refresh (`91941b60`;
  docstring / CACHE path only; the expected cache sha is
  byte-identical because the adopted head equals the premeasure
  SCEN cache byte-for-byte).  Run x3 pre-declaration, all outputs
  byte-identical: closure `a5403db7`, per-root `882be809`,
  summary `88973b47` (differs from the premeasure summary in
  exactly the one cache-path field; the premeasure outputs were
  reproduced live on this host against the published adopted head,
  byte-exact, and the BASE-side k17 reaudit outputs were
  reproduced byte-exact before any SCEN run), worklist
  `e15f6114` (3,713,173 B, UNPUBLISHED per size policy, pinned by
  sha). closure/per-root/worklist are byte-identical to the
  published premeasure SCEN outputs (commit `6b64e6d6`).
- scripts/measurer-adoption-k18-415106.py (sha `554461d0`):
  structural descendant of the k17 measurer (`3511b505`);
  re-verifies every pin (graph, update8, BASE/SCEN cache shas,
  increment, manifest, the three published hand-merge audits
  under the G6 AMENDMENT, BASE-side reaudit output shas)
  fail-closed, then CONFIRMS all ten pre-registered delta items of
  the declaration (ZERO class-status flips; census 34,334/186/39/
  390 identical; ladder 796 STAY with ZERO membership churn and
  ZERO rank churn - unlike the k15 adoption's rank-471 swap;
  serving class 12264 rank 1 unknown_now 24 -> 23 via its OWN row;
  DISCLOSED dual-frame owner arithmetic: the pre-registered full
  s4_cost counts 12324/12333/24629 = 106 -> 105, 112 -> 111,
  106 -> 105 via the SAME row, all off-ladder, no tie crossed,
  and the DIRECT superset-child counts measure 24 -> 23 (12264,
  both frames coincide), 87 -> 86 (24629) and 66 -> 66 UNCHANGED
  (12324) and 78 -> 78 UNCHANGED (12333; the adopted row is a
  NON-IMMEDIATE descendant of 12324's and 12333's masks) - both
  frames pinned fail-closed); update8 resolved 311 -> 312
  ({415106}), remaining_now 31,321, win-hit groups 40,
  groups_free_now 131; worklist 64,229 -> 64,228 with new head
  s5 415107 key 1152921504606848033:4 legal 87 (second row
  s5 415108 key 1152921513196782625:0 legal 87, third row
  s5 415109 key 1152921538966586401:0 legal 85); joint greedy
  43,163 -> 43,163 UNCHANGED, the THIRD zero-change step of the
  chain; exactly one per-root re-route root 5 2,856 -> 2,855;
  group_best_options_nonfree 2,076; inputs 6,925 -> 6,926 rows,
  LOSS 6,691 -> 6,692, WIN 234 unchanged) plus the internal
  LOSS-row tamper battery (flip-to-WIN counterfactual win-hits
  ALL FOUR owner classes to unknown 34,331 / excluded_now 189
  exactly; delete restores BASE; append reproduces SCEN; tampered
  caches break the sha gate).  Run x3, census outputs
  byte-identical (accepted pin `578ffa30`).
- scripts/battery-external-k18-415106.py (sha `7aa1c6c9`):
  external tamper battery MT1 (SCEN verdict flip LOSS -> WIN), MT2
  (BASE closure byte-tamper), MT3 (adoption-manifest nodes
  tamper), MT4 (SCEN worklist row deletion) 4/4 fail-closed +
  clean control PASS (census byte-identical to the accepted pin);
  stdout log published as output/tamper-battery-stdout.log
  (`38373996`).
- reaudit/output/{refresh-summary.json, closure-classes.csv,
  per-root-coverage.csv}: the SCEN-side refresh outputs (shas
  above); probe-worklist.csv UNPUBLISHED per size policy.
- output/census-deltas-k18-415106-adoption.json (sha `578ffa30`):
  the measured census deltas, written only after every fail-closed
  assertion passed.

## Status guard

Reaudit bookkeeping only; NO root verdict claimed or consumed.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move pair
{100,108}: UNKNOWN.  Every closure class (12264, 12324, 12333,
24629 included): UNKNOWN.  Nodes and wall_s are bookkeeping.
This lane runs without access to the user's computer (scheduled
task); publication is via the GitHub API only.
