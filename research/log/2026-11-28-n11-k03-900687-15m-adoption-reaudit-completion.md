# Completion log: n11 k03 900687 15M adoption reaudit flip-census COMPLETE

Declared `67d7b596` (published BEFORE the SCEN fresh runs; HEAD pin
`95275d55` re-fetched immediately before publication). Kit published
at commit `1d6e95b9` under
`research/experiments/n11-k03-900687-15m-adoption-reaudit-20261128/`
(10 files, fetch-back 10/10 byte-identical). BASE `3b83d82a...` (k01
355050 L50M head of record, 6,910/228/6,682) -> SCEN `251b04c8...`
(k03 900687 15M head of record, 6,911/229/6,682).

## Measured result (all MEASURED, fail-closed)

- The declaration's naive graph-derived ONE-flip prediction **HOLDS
  EXACTLY**: exactly ONE owner class, **30341**, flips unknown ->
  excluded_now. Owner union [30341, 34269]; the serving class 34269
  is PRE-EXCLUDED at BASE (the standing shared-owner pre-exclusion
  caveat MATERIALIZES for the serving class).
- Census: unknown 34,344 -> 34,343 / excluded_now 176 -> 177 /
  free_now 39 / excluded 390 (Board-verified both sides).
- Serving class 34269 STAYS in the closure ladder (797 -> 797 rows,
  entered [], left [], unknown_now 6 -> 5, rank 1 -> 1, ZERO
  rank-churn cells, NO class exit). Per-root greedy re-routes
  measured: root 24 2,770 -> 2,769, root 12 2,926 -> 2,925;
  free_now/uncovered identical on all 20 roots.
- update8 resolved 296 -> 297 (s5 900687 inside the frozen baseline
  requirement), remaining 31,321 and groups_free_now 131 unchanged,
  win-hit group set identical 40 -> 40. Joint greedy 43,179 ->
  43,178. Probing worklist 64,246 -> 64,245 (worklist UNPUBLISHED
  per size policy; pins in the census json: base
  51ef6c6c/3,713,690 B, scen 1a56c242/3,713,626 B).
- Reproducibility: SCEN refresh fresh x3 byte-identical (summary
  `ee213f44`, closure `5514de23`, per-root `8d3ea34c`, worklist
  `1a56c242`), each byte-identical to the disclosed pre-declaration
  scratch run; measurer x3 byte-identical (census json `0c73c501`);
  BASE-side pin reproduction byte-for-byte (summary `f8c1dbe4`,
  closure `d2a838dd`, per-root `c23ec9eb`, worklist `51ef6c6c`).
- External tamper battery **4/4 fail-closed** (SCEN-cache verdict
  flip, BASE closure byte-tamper, adoption-manifest byte-tamper,
  SCEN worklist row deletion; all abort at sha/size pins before the
  census json is written) + clean control re-PASS byte-identical
  (`output/tamper-battery-stdout.log`).
- Disclosed process facts: one pre-declaration scratch SCEN run
  confirmed the pre-registered naive prediction (ordering disclosed
  in the declaration); two transcription slips in pinned BASE sha
  constants and two mis-adapted measurer expectations (serving-class
  mask, owner-count hist) were caught by the measurer's own
  fail-closed asserts and fixed BEFORE any census json was
  accepted.

## Claim status

NO verdict consumed. Class-status flips and ladder membership are
census bookkeeping, not class closures and not root verdicts. The
standard 11x11 empty board: UNKNOWN. All 19 central-reply roots:
UNKNOWN. Two-stone root {60,27}: UNKNOWN. Third-move pair {100,108}:
UNKNOWN. Every closure class (34269, 30341 included): UNKNOWN.
Nodes are bookkeeping, never verdicts.
