# n11 twenty-first ladder-top k02 adoption reaudit (flip-census/refresh)

Execution kit of the Part declared in
`research/log/2026-11-28-n11-twenty-first-ladder-top-k02-adoption-reaudit-declaration.md`
(commit `54b54739`, single owner, publish-then-execute): the WIN-side
flip-census review of the twenty-first ladder-top k02 canonical
adoption (declaration `827fc07d`, completion `e3eba074`; BASE =
twentieth k01 head of record `1f1430f3...` 6,906 rows WIN 224 /
LOSS 6,682, SCEN = twenty-first k02 head of record `b6defe10...`
6,907 rows WIN 225 / LOSS 6,682).

## Measured (3 refresh runs + 3 measurer runs byte-identical)

- **Status flips: exactly ONE owner class [4715] flips unknown ->
  excluded_now** (the declaration's naive ONE-flip prediction holds
  with zero deviation). The measured flip list is a STRICT SUBSET
  of the owner union [4715, 34269]: the serving class 34269 is
  ALREADY excluded_now at BASE (win-hit by its OWN twentieth k01
  child in the previous reaudit - the standing shared-owner
  PRE-EXCLUSION caveat materialises, the class20421 k05 precedent).
  Census: unknown 34,350 -> 34,349 / excluded_now 170 -> 171 /
  free_now 39 (Board-verified both sides) / excluded 390.
- **Serving class 34269 (1152921504624672768:68719476736) STAYS in
  the closure ladder: 797 -> 797 rows, entered [], left [], ZERO
  rank-churn cells** (unknown_now 10 -> 9, rank 1 -> 1). The only
  flipping class 4715 sits OUTSIDE the ladder on both sides. The
  ladder STAY is a scheduling/census statement, NOT a class
  closure claim and NOT a root verdict.
- Per-root coverage: free_now/uncovered identical on all 20 roots;
  two individual greedy re-routes measured (root 24 drops
  2,774 -> 2,773 and root 12 drops 2,930 -> 2,929, scheduling
  re-route churns of those roots' greedy orderings, NOT coverage
  claims); joint greedy MEASURES 43,183 -> 43,182; probing worklist
  64,250 -> 64,249 (SCEN regen pin `dfc6fec4...` / 3,713,882 B,
  unpublished per size policy; BASE pin `55778a3f...` /
  3,713,956 B reproduced).
- update8: the adopted s5 index 178184 sits INSIDE the frozen
  baseline requirement (resolved 292 -> 293, remaining_now
  31,321 unchanged, groups_free_now 131 unchanged). The win-hit
  group set stays IDENTICAL 40 -> 40 (the declaration's naive
  prediction holds: 4715 is NOT an update8 plan group class and
  the serving class 34269's 5 plan groups are ALREADY win-hit at
  BASE by its twentieth k01 child; no group added or removed).

## Gates (fail-closed)

Refresh: 3-region byte-clone of the published twentieth k01
adoption-reaudit refresh (docstring, CACHE path to the twenty-first
k02 adoption kit head cache, expected cache sha `b6defe10...`); 3
sequential runs byte-identical (~70s/run): summary `98ed6ef3`,
closure `6f185058`, per-root `faf8e1f2`. BASE-side pin
reproduction: 1 run of the published twentieth k01 refresh
(unchanged bytes, CACHE `1f1430f3...`) reproduces the published
twentieth reaudit outputs (summary `7e69da46`, closure `1a96311e`,
per-root `f83a73c5`) byte-for-byte plus the BASE worklist regen pin
`55778a3f` / 3,713,956 B (executed BEFORE the declaration as the
standing disclosed anchor; reads BASE bytes only). Measurer:
structural adaptation of the twentieth k01 measurer with expected
values pinned from the first measured run; 3 runs byte-identical
(census json `8d2ab0df...`); external tamper battery 4/4
fail-closed (MT1 SCEN-cache verdict flip caught by the SCEN cache
sha pin, MT2 BASE closure csv byte-tamper caught by the BASE
closure pin, MT3 adoption-manifest byte-tamper caught by the
manifest pin `de3ffb84...`, MT4 SCEN worklist row deletion caught
by the SCEN worklist pin - each aborted at its own pin BEFORE the
census json was written; every restore byte-identical to its pin)
+ clean control re-PASS byte-identical.

## Honest disclosures

- The measurer is a structural adaptation of the published
  twentieth k01 measurer (`d2d3c398` kit, byte-verified raw fetch
  this session): kit paths, pins, adopted-row constants, expected
  flip/ladder/greedy/update8 values, the flip-block semantics
  (measured flip list is a STRICT SUBSET of the owner union here
  vs equal at twentieth k01, because the serving class 34269 is
  pre-excluded at BASE), the win-hit-group block (identical
  40 -> 40 here vs growth 35 -> 40 at twentieth k01) and the
  verdict block were rewritten; the census recount logic, tamper
  battery and assertion chain are otherwise byte-identical
  computation.
- The first external tamper-battery attempt had an ordering bug in
  the driver (the tamper was applied before the pin precondition
  snapshot, so the "restore" restored the tampered bytes and the
  clean control failed); the four pinned inputs were re-fetched
  from their published commits and re-verified byte-identical to
  the pins (b6defe10 / de3ffb84 / 1a96311e / dfc6fec4), and the
  battery was re-run with the corrected order. The published
  tamper-battery-stdout.log is the corrected second run; the
  first attempt is disclosed here and in the completion log.
- Everything in the pre-registered prediction (1 flip [4715],
  census counts, ladder stay 797 with no exit, worklist -1,
  resolved +1, win-hit groups 40 -> 40, remaining unchanged)
  holds exactly; NO deviation this time.
- The standard 11x11 empty board, the 19 central-reply roots, the
  two-stone root {60,27} and third moves 100/108 stay UNKNOWN.
  This lane runs without access to the user's computer
  (scheduled task); publication is via the GitHub API only.

## Files

- `DECLARATION.md` - the published declaration (copy).
- `README.md` - this file.
- `MANIFEST.txt` - sha256 of every published kit file.
- `output/census-deltas-twenty-first-k02-adoption.json` - the census
  deltas (3 byte-identical measurer runs).
- `output/tamper-battery-stdout.log` - the external tamper battery
  outcome log (4/4 fail-closed + clean control).
- `reaudit/output/refresh-summary.json` - the SCEN refresh summary.
- `reaudit/output/closure-classes.csv` - the SCEN closure ladder
  (797 rows).
- `reaudit/output/per-root-coverage.csv` - the SCEN per-root
  coverage.
- `reaudit/scripts/refresh-adoption-twentyfirst-k02.py` - the
  3-region byte-clone refresh.
- `scripts/measurer-adoption-twentyfirst-k02.py` - the fail-closed
  measurer.
- `reaudit/output/probe-worklist.csv` - UNPUBLISHED per size
  policy, pinned by sha256 only in MANIFEST.txt.

## Status guard

Adoption reaudit bookkeeping only: NO verdict consumed. Even with
the flip and the ladder stay measured, class-status flips are
census bookkeeping, NOT class closures and NOT root verdicts. The
standard 11x11 empty board, the 19 central-reply roots, the
two-stone root {60,27} and third moves 100/108 stay UNKNOWN.
Nodes/expansions are bookkeeping, never verdicts.
