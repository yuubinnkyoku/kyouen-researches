# 2026-11-28 n11 twenty-third ladder-top k02 adoption reaudit - completion log

Completion of the single-owner publish-then-execute Part declared in
commit `45bffb1f`
(`research/log/2026-11-28-n11-twentythird-ladder-top-k02-adoption-reaudit-declaration.md`).
The WIN-side flip-census of the twenty-third ladder-top k02 canonical
adoption (declaration `9e5ca1dd`, kit `4201aaf3`; new head of record
`56586289...` 6,909 rows WIN 227 / LOSS 6,682, adopted row k02
`1152921573344149504:68719476736`, serving class 34269, s5 index
900276, WIN(1) nodes 3,036,572 @15M) is measured against BASE
`de640809...` (6,908 rows WIN 226 / LOSS 6,682).  Census bookkeeping
only: NO root verdict is consumed; the standard 11x11 empty board,
every central-reply root, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (including 34269) stay UNKNOWN.

## Published kit

`research/experiments/n11-twentythird-ladder-top-k02-adoption-reaudit-20261128/`
(DECLARATION.md, README.md, MANIFEST.txt,
output/census-deltas-twentythird-k02-adoption.json,
output/tamper-battery-stdout.log, reaudit/output/refresh-summary.json,
reaudit/output/closure-classes.csv, reaudit/output/per-root-coverage.csv,
reaudit/scripts/refresh-adoption-twentythird-k02.py,
scripts/measurer-adoption-twentythird-k02.py), plus this log, in a
single push_files commit.

## Measured result (declaration's naive prediction HOLDS EXACTLY)

- **Status flips: exactly ONE owner class, 30322, flips
  unknown -> excluded_now** (owner union [30322, 34269]; the serving
  class 34269 is ALREADY excluded_now at BASE - the standing
  shared-owner PRE-EXCLUSION caveat MATERIALIZES for the serving
  class; the measured flip list is a STRICT SUBSET of the owner
  union).  Census: unknown 34,347 -> 34,346 / excluded_now 173 ->
  174 / free_now 39 / excluded 390.
- Serving class 34269 STAYS in the closure ladder: 797 -> 797 rows,
  entered [], left [], unknown_now 8 -> 7, rank 1 -> 1 kept, ZERO
  rank-churn cells; NO class exit.  30322 sits OUTSIDE the ladder on
  both sides.
- update8: resolved 294 -> 295 (the adopted s5 index 900276 sits
  INSIDE the frozen baseline requirement), remaining_now 31,321
  unchanged, groups_free_now 131 unchanged, win-hit group set
  IDENTICAL 40 -> 40.
- Scheduling quantities: joint greedy 43,181 -> 43,180; probing
  worklist 64,248 -> 64,247 (regen content sha differs from the BASE
  pin; worklist UNPUBLISHED per size policy, pinned in the census
  json: base 29a81538/3,713,818 B, scen 73b5fb09/3,713,754 B);
  per-root greedy re-routes: root 24 2,772 -> 2,771, root 12
  2,928 -> 2,927 (free_now/uncovered identical on all 20 roots).

## Gates (all fail-closed)

- Refresh `refresh-adoption-twentythird-k02.py`: 3-region byte-clone
  of the published twenty-second k02 refresh (docstring, CACHE path,
  expected cache sha `56586289...`); **3 sequential runs
  byte-identical** (summary `4911a25f`, closure `a50ee4a1`, per-root
  `993bac6b`, worklist `73b5fb09`; ~59-60 s per run).
- BASE-side pin reproduction (disclosed standing anchor, executed
  BEFORE the declaration): 1 run of the published twenty-second k02
  refresh (unchanged bytes, CACHE `de640809...`) reproduced the
  published twenty-second reaudit outputs byte-for-byte on this host
  (summary `32dc2595`, closure `b5a0675b`, per-root `196d3b65`,
  worklist regen `29a81538` / 3,713,818 B).
- Pre-declaration precheck (published BASE bytes + frozen graph
  only): owner union [30322, 34269]; 30322 unknown at BASE; the
  serving class 34269 pre-excluded; s5 index 900276 inside the
  update8 baseline requirement; 30322 not an update8 plan group
  class - disclosed in the declaration as the naive prediction
  basis, replaced by the measurements above.
- Measurer `measurer-adoption-twentythird-k02.py`: structural
  adaptation of the twenty-second k02 measurer with expected values
  pinned from the first measured run; full pin battery (graph,
  update8, merger `90711961`, adoption manifest `5fb5dfa3`,
  increment `bc525128`, BASE/SCEN cache shas, BASE-side reaudit
  outputs, worklist regen pins) + independent census recount +
  internal tamper battery; **3 runs byte-identical** (census json
  `0c32e33b`).
- External tamper battery **4/4 fail-closed** (T1 SCEN-cache verdict
  flip -> scen-cache sha pin; T2 BASE closure byte-tamper ->
  base_closure pin; T3 adoption-manifest byte-tamper -> manifest sha
  pin; T4 SCEN worklist row deletion -> worklist sha/size pin; all
  abort BEFORE the census json is written, every restore
  byte-verified) + clean control re-PASS byte-identical
  (`output/tamper-battery-stdout.log`).  First-attempt battery run
  completed 4/4 + clean control on the first try (no driver
  retries needed this Part).

## Session disclosures

1. The k03 WIN pillars Part `2ed19169` (parallel lane) was declared
   before this Part and is path-independent of this reaudit; the
   latest main was re-fetched immediately before the declaration
   push and again before this kit push.
2. The SCEN refresh's first local run aborted on a missing
   reaudit/output directory (kit dir not yet created in the fresh
   work tree); created and re-run from scratch - the three
   published-pin runs all executed after the declaration.
3. All pinned inputs were fetched from main and sha-verified
   byte-for-byte before any computation (BASE/SCEN caches, increment,
   both adoption manifests, BASE-side reaudit outputs, Board,
   policy, quarantine, merger, graph, update8).

## Resume pointer (next lane)

- The 23rd k02 adoption chain is now fully audited (adoption +
   flip-census reaudit).  Standing next tasks on the current head of
   record `56586289...` (6,909/227/6,682): the k03 WIN canonical
   adoption (3 pillars owned by the parallel lane `2ed19169`),
   then its flip-census reaudit; thereafter k04-k08 fifteen-million
   escalations remain parked at the 2M standing record (kit
   `84006a12`), and the k01 355050 L50M WIN row (3 pillars complete,
   kit `993c547b`) awaits its own head-serial canonical adoption.
- Closure ladder: serving class 34269 rank 1, unknown_now 7,
   797 rows.

## Claim status

11x11 remains UNKNOWN.  WIN/LOSS rows, node counts, ladder stay and
unknown_now movements are cache bookkeeping, never verdicts.
