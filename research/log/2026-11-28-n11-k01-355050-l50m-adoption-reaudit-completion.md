# Completion log: n11 k01 355050 L50M adoption reaudit flip-census/refresh COMPLETE

Declared `17252ed3` (publish-then-execute, single owner, declaration
HEAD pin `56edd09f`; kit published at `1c08dd9e`, fetch-back 10/10
byte-identical).  A parallel fast-lane commit (`2635cd93`, AG(2,q)
methodology wave) landed between the declaration and the kit
publish; it is path-independent of this Part.

## Measured results (all fail-closed; the declaration's naive
prediction HOLDS EXACTLY, zero deviation)

- Adopted row: k01 `1152921504624738304:68719476736` (s5 index
  355050, serving class 34269, WIN(1) nodes 18,182,847 @50M;
  increment `a5f89d6b`).  Owner class union from the frozen graph:
  [10153, 10691, 34269] (matches the adoption kit precheck).
- **Status flips: exactly TWO owner classes, 10153 and 10691,
  flip unknown -> excluded_now** (strict subset of the owner
  union).  The serving class 34269 is ALREADY excluded_now at BASE
  (shared-owner PRE-EXCLUSION caveat materializes for the serving
  class).
- Census: unknown 34,346 -> 34,344 / excluded_now 174 -> 176 /
  free_now 39 (Board-verified both sides) / excluded 390.
- Serving class 34269 ladder STAY: 797 -> 797 rows, entered [],
  left [], unknown_now 7 -> 6, rank 1 -> 1, ZERO rank-churn cells,
  NO class exit.  10153 and 10691 sit outside the ladder on both
  sides.
- update8: resolved 295 -> 296 (s5 355050 inside the frozen
  baseline requirement), remaining_now 31,321 unchanged,
  groups_free_now 131 unchanged, win-hit group set IDENTICAL
  40 -> 40 (10153/10691 are NOT update8 plan group classes; the
  serving class 34269's plan groups already win-hit at BASE).
- Scheduling: joint greedy 43,180 -> 43,179; probing worklist
  64,247 -> 64,246 (regen pins: base 73b5fb09/3,713,754 B, scen
  51ef6c6c/3,713,690 B, UNPUBLISHED per size policy); two per-root
  greedy re-routes (root 24: 2,771 -> 2,770, root 12: 2,927 ->
  2,926; free_now/uncovered identical on all 20 roots).

## Method and gates

- Refresh `reaudit/scripts/refresh-adoption-k01-355050.py`: 3-region
  byte-clone of the published twenty-third k02 refresh (docstring,
  CACHE path, expected sha `3b83d82a`); 3 sequential runs
  byte-identical (summary `f8c1dbe4`, closure `d2a838dd`, per-root
  `c23ec9eb`, worklist `51ef6c6c`), ~62 s/run.
- BASE-side pin reproduction (disclosed standing anchor, executed
  BEFORE the declaration): 1 run of the published twenty-third k02
  refresh (unchanged bytes, CACHE `56586289`) reproduced the
  published twenty-third reaudit outputs byte-for-byte (summary
  `4911a25f`, closure `a50ee4a1`, per-root `993bac6b`, worklist
  regen `73b5fb09`/3,713,754 B).
- Measurer `scripts/measurer-adoption-k01-355050.py`: structural
  adaptation of the twenty-third k02 measurer; full pin battery
  (graph, update8, merger `90711961`, adoption manifest `16927ddc`,
  increment `a5f89d6b`, BASE/SCEN cache shas `56586289`/`3b83d82a`,
  BASE-side reaudit outputs, worklist regen pins), independent
  census recount, churn/greedy/update8/worklist measurement,
  internal tamper battery; 3 runs byte-identical (census json
  `b63e86d2`).
- External tamper battery 4/4 FAIL-CLOSED (MT1 SCEN-cache verdict
  flip -> sha pin abort; MT2 BASE closure byte-tamper -> sha pin
  abort; MT3 adoption-manifest byte-tamper -> sha pin abort; MT4
  SCEN worklist row deletion -> sha/size pin abort; each census
  json NOT written) + clean control re-PASS byte-identical
  (`output/tamper-battery-stdout.log`).  Disclosure: the first
  battery draft had a driver-side bug (wrong kit dir copied into
  the sandboxes, so MT1/MT3 never executed the measurer and the
  "census json written" check saw a pre-existing file); the
  driver was fixed and the full battery re-run from scratch - all
  outputs in the published log are from the fixed second run.
- Fetch-back: 10/10 kit files byte-identical from the raw CDN at
  the kit commit.

## Resume pointers

- Next: the k03 adoption lane must re-base its canonical adoption
  Part on the current head of record `3b83d82a` (6,910/228/6,682);
  k04-k08 remain 15M-under-fresh-declaration parked (k03 WIN-stop
  already fired at 15M).  A fresh closure-ladder-top selection on
  the re-audited ladder (serving class 34269 rank 1, unknown_now 6)
  is also open.
- 11x11 status unchanged: UNKNOWN.  No verdict consumed; all flips
  and ladder quantities above are census bookkeeping only.  The
  standard 11x11 empty board, all 19 central-reply roots, the
  two-stone root {60,27}, the third-move pair {100,108} and every
  closure class (34269, 10153, 10691 included) stay UNKNOWN.
