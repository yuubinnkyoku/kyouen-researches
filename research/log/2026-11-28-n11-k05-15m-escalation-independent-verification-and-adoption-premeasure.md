# Independent verification: n11 k05 15M re-escalation re-execution + k04 reaudit SCEN refresh reproduction + k05 adoption owner-status pre-measurement

Read-only independent verification lane (NOT the k05 WIN 3-pillars /
adoption / reaudit Part, which is single-owner declared at `a4ac3b2d`).
All work here re-executes or measures PUBLISHED bytes only; no chain
file is written.  11x11 verdict status: **UNKNOWN everywhere**.

## V1: k05 15M re-escalation independent second-environment re-execution

Published artifact verified: kit `065bc595`
(research/experiments/n11-twentyfourth-remainder-k05-15m-reescalation-20261128/),
completion log `a7bba4a1`.

- Runner: jsreplay replica fetched fresh from main
  (research/experiments/n11-reply27-s5-jsreplica-probe-10376293541461622788-20261121/scripts/jsreplay.js),
  sha256 `845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df`
  (pin-exact).  Fresh cold solver per run, budget-pinned
  `--only=5 --memo=22`.
- Inputs: kit k05 `cda90fe6b8b4c3365a9c2a0729bb6679ace62a38c45c0e62e4ac9e5b5045f1e1`,
  calibration `52d79efc91f4b12935e9fcf6529e3b53a896d30060e8ef5af5503fc7e6fca21e`
  (both byte-identical to the kit MANIFEST pins).
- **Fresh cold pair at budget 15,000,000: BOTH runs
  `replay,0,5,84,0,15000000,1,10959413,...,1152921504624672770,68719476736`
  - node-identical WIN(1) at nodes 10,959,413** (73.1% of budget),
  wall_s 59/60 on this host vs the published 61/61 (wall_s is the only
  difference; raws `1540fef8...` p1/p2 value-identical).
- Calibration u01 `1153485622925590528:0` @2M: raw sha256
  `05ce209039e0c2e572ef871e1c1bd18ce5e7b2836b66133380c8f050102ab997`
  **byte-identical to the published calibration raw, including wall_s 9**
  (result 0, nodes 2,000,000, forbidden quadruples 95,670).
- Conclusion: the published k05 WIN(1) row reproduces node-exactly in a
  second environment from published bytes alone.  Still
  single-implementation bookkeeping: the C++ gate plus third_impl
  corroboration (in flight, `a4ac3b2d`) remain the adoption
  requirement.  No verdict consumed.

## V2: k04 941211 reaudit SCEN refresh reproduction (head of record d1d68c24)

Published artifact verified: reaudit kit `4b2dff1e`
(research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/).

- Unmodified published refresh
  `reaudit/scripts/refresh-adoption-k04-941211.py`
  (sha256 `26db9b6a52c2b0cab3202dfdf667d9baac0c92d9970d591c30b94db45572ec07`)
  on a repo-style tree with all pins fetched and sha-verified:
  graph `54f9c364...`, CACHE
  `d1d68c24d8ab90606e7f14ad05cf840c0cd8c7baddb7bf49d2c25b52ab4fa876`
  (adoption kit `7112f647` merged cache, 6,912 rows WIN 230 / LOSS
  6,682), update8 `b658290a...`, Board `954d3a10...`, policy
  `78655e94...`, quarantine `81d23160...`.
- **Outputs byte-identical to the published kit**: refresh-summary
  `1d5ccb8b...`, closure-classes `89b6317d...`, per-root-coverage
  `036cca1f...`, AND the unpublished-by-size-policy SCEN worklist
  regen pin `866057fa...` / 3,713,562 B reproduced exactly
  (census unknown 34,340 / excluded_now 180 / free_now 39 / excluded
  390; joint greedy 43,177; worklist 64,244 all reproduced).

## V3: k05 adoption owner-status pre-measurement at BASE d1d68c24

The published k05 escalation kit requires: "the non-serving owners'
BASE-side census statuses must be measured before the naive flip
prediction is registered".  Measured here (disclosed single local
modification: a copy of the V2 refresh dumping the `classes` entries
of the k05 owner union AFTER the Board-verification stage, i.e. the
final status computation; every computation byte otherwise identical):

- Owner union k05 [34080, 34081, 34269, 34903] at BASE `d1d68c24`:
  - 34080: base UNKNOWN, win_hit false, status **unknown**
    (cost 110, unknown_now 110 children),
  - 34081: base UNKNOWN, win_hit false, status **unknown**
    (cost 107),
  - 34903: base UNKNOWN, win_hit false, status **unknown**
    (cost 97),
  - serving 34269: base UNKNOWN, win_hit true, status
    **excluded_now** (pre-exclusion as in the k04 reaudit),
    unknown_now = [956329 (k05), 957713 (k06), 958080 (k07),
    958143 (k08)].
- **Naive graph-derived prediction for the k05-only canonical
  adoption (IF the 3 pillars accept and the adoption Part lands):
  exactly THREE status flips [34080, 34081, 34903] unknown ->
  excluded_now; the serving class 34269 is pre-excluded on both sides
  (flip list = strict subset of the owner union, k04 precedent
  pattern); serving-class ladder unknown_now 4 -> 3.**  This is a
  pre-registered naive prediction only: the adoption-side flip census
  of the owning lane's reaudit Part is the measurement of record.

## Non-claims / status guard

NO verdict consumed. The standard 11x11 empty board, the 19
central-reply roots, the two-stone root {60,27}, the third-move pair
{100,108} and every closure class (34269, 34080, 34081, 34903
included) stay UNKNOWN.  Nodes and wall_s are bookkeeping, never
verdicts.  This lane runs without access to the user's computer
(scheduled task); publication is via the GitHub API only.

## Reproducibility

Worktree is ephemeral; everything reconstructs from the published pins
above (k05 15M cold pair ~60 s/run on this host, refresh ~60 s/run).
HEAD at publication time: `7cc4e8ab` (re-fetched immediately before
push; the k05 pillars lane `a4ac3b2d` and the REMO cap18 lane are
concurrently owned and untouched by this push - path-independent new
log file only).
