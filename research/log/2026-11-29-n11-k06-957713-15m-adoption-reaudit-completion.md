# Completion: n11 k06 957713 15M adoption reaudit flip-census COMPLETE

Declared single-owner publish-then-execute at `f960a448`
(kit DECLARATION
research/experiments/n11-k06-957713-15m-adoption-reaudit-20261129/DECLARATION.md,
HEAD pin `a6ad56ce`; a copy is published as
research/log/2026-11-29-n11-k06-957713-15m-adoption-reaudit-declaration.md).
Kit published at `a6730f67`
(research/experiments/n11-k06-957713-15m-adoption-reaudit-20261129/,
11 kit files + the declaration log mirror) and fetch-back verified
12/12 byte-identical (cmp vs the local kit tree).  No parallel-lane
commit landed between the declaration push and the kit push (HEAD
moved only by this lane's own declaration commit).

## Result

- **Measured status flips: exactly [34207] unknown ->
  excluded_now** (1 flip, the declaration's naive ONE-flip
  prediction HOLDS EXACTLY, ZERO deviation).  Owner union
  [34207, 34269, 34912]: the serving class 34269 AND the
  non-serving owner 34912 are pre-excluded at BASE; the
  shared-owner PRE-EXCLUSION caveat materialises for the serving
  class AND, for the first time in the adoption chain, for a
  non-serving owner.
- Census: unknown 34,337 -> 34,336 / excluded_now 183 -> 184 /
  free_now 39 / excluded 390.
- Serving class 34269: STAY, rank 1 -> 1, unknown_now 3 -> 2,
  ladder rows 797 -> 797.
- **Ladder entry/exit churn, the FIRST in the adoption chain
  (k01-k05 reaudits all measured zero churn), measured EXACTLY as
  pre-registered cell-by-cell**: pre-excluded owner 34912 owns
  the adopted k06 row, its cost-unknown drops 56 -> 55, it ENTERS
  the ladder at rank 46; class 721 (rank 68, unknown_now 56
  unchanged) EXITS; exactly 22 rank-churn cells below rank 46,
  all 22 matching the declaration list.
- update8: resolved_among_baseline_requirement 299 -> 300
  (new_resolved [957713] inside the frozen baseline), remaining_now
  31,321 unchanged, groups_free_now 131 unchanged, win-hit group
  set IDENTICAL 40 -> 40.
- Scheduling: joint greedy 43,176 -> 43,176 (NO re-route);
  probing worklist 64,243 -> 64,241 (-2); per-root greedy
  re-routes in OPPOSITE directions (root 12 rises 2,923 -> 2,924,
  root 24 drops 2,767 -> 2,766); free_now/uncovered identical on
  all 20 roots.

## Verification (all fresh post-declaration)

- BASE-side standing anchor (pre-declaration): the published k05
  956329 refresh re-run unchanged against BASE `dadd3d4d`
  reproduces the published k05 reaudit outputs byte-identically
  (closure `f090a663`, per-root `eff8148b`, summary `1a6168bf`,
  worklist pin `e194a424` 3,713,498 B).
- SCEN refresh `refresh-adoption-k06-957713.py` x3 fresh runs
  byte-identical (closure `296cfe0e`, per-root `90ee8a28`, summary
  `68137197`, worklist pin `40cc11ca` 3,713,907 B, UNPUBLISHED
  per size policy), each byte-identical to the disclosed scratch
  run.
- Measurer `measurer-adoption-k06-957713.py` x3 fresh runs
  byte-identical (census json `93e2e83b`), each byte-identical to
  the disclosed pre-declaration scratch measurer run; full pin
  battery PASS (graph `54f9c364`, update8 `b658290a`, merger
  `90711961`, adoption manifest `61b3a25b`, increment `d11cbfdd`,
  BASE cache `dadd3d4d`, SCEN cache `30c2e418`, BASE-side k05
  reaudit output pins, worklist regen pins).
- External tamper battery `battery-external-k06-957713.py`:
  4/4 fail-closed (SCEN-cache verdict flip / BASE closure
  byte-tamper / adoption-manifest byte-tamper / SCEN worklist row
  deletion, each on a fresh ROOT copy, all abort at the measurer's
  sha/size pins with NO census json written) + clean control
  re-PASS byte-identical (`output/tamper-battery-stdout.log`).

## Claim status

NO verdict consumed.  Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts.
The standard 11x11 empty board: UNKNOWN.  All 19 central-reply
roots: UNKNOWN.  Two-stone root {60,27}: UNKNOWN.  Third-move
pair {100,108}: UNKNOWN.  Every closure class (34269, 34207,
34912, 721 included): UNKNOWN.  Nodes are bookkeeping.
