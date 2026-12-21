# Completion log: n11 k04 941211 15M adoption reaudit flip-census COMPLETE

Single-owner completion by the long-term 11x11 lane. Declaration
`f6703e47` (publish-then-execute, HEAD pin `974cd780`), kit
`4b2dff1e` (fetch-back 11/11 byte-identical, incl. MANIFEST.txt).
Experiment dir:
`research/experiments/n11-k04-941211-15m-adoption-reaudit-20261128/`.

## Measured result (fail-closed; ZERO deviation from the declaration)

BASE `251b04c8...` (k03 900687 15M head of record, 6,911/229/6,682)
-> SCEN `d1d68c24...` (k04 941211 15M adoption head of record,
6,912/230/6,682).

- **Measured status flips: exactly the THREE non-serving owner
  classes [32720, 32748, 32861] unknown -> excluded_now** - the
  declaration's naive graph-derived THREE-flip prediction HOLDS
  EXACTLY (first THREE-flip adoption in this chain; the flip list is
  a STRICT SUBSET of the owner union [32720, 32748, 32861, 34269]).
  The serving class 34269 is ALREADY excluded_now at BASE (the
  standing shared-owner PRE-EXCLUSION caveat MATERIALIZES for the
  serving class); its BASE-side status plus the non-serving owners'
  statuses are MEASURED here (the adoption manifest inherited the
  owner union without host recomputation, as disclosed).
- Census: unknown 34,343 -> 34,340 / excluded_now 177 -> 180 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 5 -> 4, rank 1 -> 1, ZERO
  rank-churn cells, NO class exit.  32720/32748/32861 sit OUTSIDE
  the ladder on both sides.
- update8: resolved 297 -> 298 (the adopted s5 index 941211 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321,
  groups_free_now 131, win-hit group set IDENTICAL 40 -> 40.
- Scheduling: joint greedy 43,178 -> 43,177; worklist 64,245 ->
  64,244 (scen regen pin `866057fa`/3,713,562 B UNPUBLISHED per
  size policy; base pin `1a56c242`/3,713,626 B); per-root greedy
  re-routes root 24 2,769 -> 2,768 and root 12 2,925 -> 2,924
  (free_now/uncovered identical on all 20 roots).

## Gates

- BASE-side pin reproduction (BEFORE the declaration, disclosed
  standing anchor): published k03 900687 refresh (unchanged bytes,
  CACHE `251b04c8`) reproduced the published k03 reaudit outputs
  byte-for-byte (summary `ee213f44`, closure `5514de23`, per-root
  `8d3ea34c`, worklist `1a56c242`/3,713,626 B).
- Refresh (3-region byte-clone of the published k03 900687 refresh:
  docstring, CACHE path, expected cache sha): disclosed
  pre-declaration scratch run + 3 post-declaration sequential fresh
  runs, all byte-identical (summary `1d5ccb8b`, closure
  `89b6317d`, per-root `036cca1f`, worklist `866057fa`).
- Measurer (structural adaptation of the published k03 900687
  measurer, full pin battery incl. graph 54f9c364, update8
  b658290a, merger 90711961, manifest da9dbccd, increment
  5bcffe98, BASE/SCEN caches, BASE-side reaudit outputs, worklist
  regen pins): 3 runs byte-identical (census json `af1e8b36`).
  Resume-note correction (machine-fetched, fail-closed): the resume
  note's BASE worklist regen pin `51ef6c6c` was a stale carry-over
  from the k03 reaudit's own BASE; the correct BASE pin is the k03
  census json's machine-read scen pin `1a56c242`/3,713,626 B
  (the standing no-hand-transcription lesson applied).
- External tamper battery **4/4 fail-closed** (MT1 SCEN-cache
  verdict flip -> SCEN cache sha pin; MT2 BASE closure byte-tamper
  -> BASE closure sha pin; MT3 adoption-manifest nodes-tamper ->
  manifest sha pin; MT4 SCEN worklist row deletion -> scen worklist
  sha/size pin; all abort before the census json is written) +
  clean control re-PASS census json byte-identical
  (`output/tamper-battery-stdout.log`).

## Non-claims / status guard

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board, the 19 central-reply roots, the
two-stone root {60,27} and its remaining third moves 100/108 stay
UNKNOWN. Every closure class (34269, 32720, 32748, 32861 included):
UNKNOWN. Nodes are bookkeeping, never verdicts. This lane runs
without access to the user's computer (scheduled task); publication
is via the GitHub API only.

## Resume

- Next candidates (re-fetch latest main before starting; hourly
  parallel runs possible): (a) k05-k08 15M fresh reescalation
  (WIN-stop order k05 -> k08; k05-k08 are 2M UNKNOWN parked, the
  20th kit 44290797 standing record) or (b) a fresh closure-ladder
  top selection (24th-style) against the new head `d1d68c24`
  (6,912/230/6,682; serving class 34269 rank 1, unknown_now 4).
- Working tree `/home/user/lane31/` may vanish on environment
  reset: everything is reconstructable from the published pins
  (refresh ~60 s/run, measurer ~9 s/run, battery ~15 s).
