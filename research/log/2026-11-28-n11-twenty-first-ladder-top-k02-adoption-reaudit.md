# n11 twenty-first ladder-top k02 adoption reaudit (flip-census/refresh) - completion log

Status: **COMPLETE** (long-term 11x11 lane, this execution, 2026-11-28).
Declared `54b54739` (publish-then-execute, single owner, HEAD pin
`e3eba074`). Kit `9a62770d` (11 files, experiment dir
`research/experiments/n11-twenty-first-ladder-top-k02-adoption-reaudit-20261128`).

## What was done

WIN-side flip-census review of the twenty-first ladder-top k02
canonical adoption (new head of record `b6defe10...` 6,907 rows
WIN 225 / LOSS 6,682) against BASE = the twentieth k01 head of
record `1f1430f3...` (6,906 rows WIN 224 / LOSS 6,682).

1. **Pinned-input reconstruction** (all sha-verified before use):
   frozen graph `54f9c364`, update8 `b658290a`, Board source
   `954d3a10`, evidence policy `78655e94`, quarantine
   `81d23160`, merger `90711961`, BASE cache `1f1430f3` (raw CDN
   fetch, 289,354 B), SCEN cache `b6defe10` (289,408 B),
   increment `a9bef92d`, adoption manifest `de3ffb84`, and the
   published twentieth reaudit outputs (summary `7e69da46`,
   closure `1a96311e`, per-root `f83a73c5`, census json
   `b7a70814`).
2. **Pre-declaration precheck** (published BASE bytes only,
   replicating the refresh's own status logic): k02 s5 index
   178184, owner union [4715, 34269]; at BASE class 4715 is
   unknown (unknown_now 104) and the serving class 34269 is
   ALREADY excluded_now (unknown_now 10, rank 1) - the standing
   shared-owner PRE-EXCLUSION caveat materialises. Naive
   prediction registered in the declaration: exactly ONE flip
   [4715].
3. **BASE-side pin reproduction (pre-declaration anchor)**: 1 run
   of the published twentieth k01 refresh (unchanged bytes) with
   CACHE `1f1430f3` reproduced the published twentieth reaudit
   outputs byte-for-byte (summary `7e69da46`, closure `1a96311e`,
   per-root `f83a73c5`, worklist `55778a3f` / 3,713,956 B,
   unpublished per size policy).
4. **SCEN refresh**: 3-region byte-clone of the twentieth refresh
   (docstring, CACHE path, expected sha `b6defe10`); 3 sequential
   runs byte-identical (~70 s/run): summary `98ed6ef3`, closure
   `6f185058` (797 rows), per-root `faf8e1f2`, SCEN worklist
   regen pin `dfc6fec4` / 3,713,882 B.
5. **Measurer**: structural adaptation of the twentieth k01
   measurer (flip-block semantics: measured flip list is a STRICT
   SUBSET of the owner union; win-hit-group block: identical
   40 -> 40); 3 runs byte-identical (census json `8d2ab0df`,
   ~8 s/run).
6. **External tamper battery 4/4 fail-closed + clean control
   re-PASS** (published in output/tamper-battery-stdout.log).

## Measured (all pre-registered predictions hold; NO deviation)

- **Exactly ONE flip: [4715] unknown -> excluded_now**; census
  unknown 34,350 -> 34,349 / excluded_now 170 -> 171 / free_now
  39 (Board-verified both sides) / excluded 390. The measured flip
  list is a strict subset of the owner union [4715, 34269]: the
  serving class 34269 is pre-excluded at BASE (win-hit by its own
  twentieth k01 child in the previous reaudit).
- **Serving class 34269 STAYS in the closure ladder**: 797 -> 797
  rows, entered [], left [], ZERO rank-churn cells, unknown_now
  10 -> 9, rank 1 -> 1. 4715 sits outside the ladder on both
  sides.
- update8: resolved 292 -> 293 (the adopted s5 index 178184 sits
  inside the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131, win-hit group set IDENTICAL
  40 -> 40 (4715 is not a plan group class; 34269's 5 plan groups
  are already win-hit at BASE).
- Per-root: two individual greedy re-routes (root 24
  2,774 -> 2,773, root 12 2,930 -> 2,929; free_now/uncovered
  identical on all 20 roots); joint greedy 43,183 -> 43,182;
  probing worklist 64,250 -> 64,249.

## Honest disclosures

- The first external tamper-battery driver had an ordering bug
  (the tamper was applied before the pin precondition snapshot,
  so the "restore" restored the tampered bytes and the clean
  control failed). The four pinned inputs were re-fetched from
  their published commits and re-verified byte-identical to the
  pins (`b6defe10` / `de3ffb84` / `1a96311e` / `dfc6fec4`), and
  the battery was re-run with the corrected order; the published
  stdout log is the corrected second run. No measurement in the
  census json predates the corrected battery (the measurer's
  internal battery is input-independent of the driver).
- The measurer is a structural adaptation of the published
  twentieth k01 measurer (`d2d3c398` kit); the census recount
  logic, tamper battery and assertion chain are otherwise
  byte-identical computation.
- This lane ran without access to the user's computer (scheduled
  task); publication is via the GitHub API only.

## Resume (next execution: re-fetch latest main first, hourly lanes may interleave)

(a) The twenty-first ladder-top escalation left k03-k11 parked at
2M UNKNOWN; the next candidates are either the re-escalation of
those parked keys or a fresh closure-ladder-top selection against
the new head `b6defe10` (the re-audited closure ladder `6f185058`
keeps the serving class 34269 at rank 1 with unknown_now 9).
(b) The new head of record is `b6defe10...` (6,907 rows WIN 225 /
LOSS 6,682); the next adoption must declare against it.
(c) Status guard: the standard 11x11 empty board, the 19
central-reply roots, the two-stone root {60,27} and third moves
100/108 stay UNKNOWN; NO verdict consumed; the ladder stay and
class-status flips are census bookkeeping, NOT class closures and
NOT root verdicts; nodes are bookkeeping.
