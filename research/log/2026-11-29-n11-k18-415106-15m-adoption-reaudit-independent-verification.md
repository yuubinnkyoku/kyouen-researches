# n11 k18 415106 15M adoption reaudit: independent verification (2026-11-29)

Independent verification of the published k18 415106 15M canonical
LOSS-row adoption reaudit kit
(research/experiments/n11-k18-415106-15m-adoption-reaudit-20261129,
declaration/part 1 `c15f7e4d`, part 2 `97f2ce6b`, part 3 `8d07692c`,
completion log `de0d3cf2`) by a parallel long-term-lane session.
Single-owner rule: this session had INDEPENDENTLY constructed its own
k18 reaudit refresh script and completed three byte-identical refresh
runs when the latest-main re-fetch revealed the owner session's
publication; the divergent kit push was abandoned and this
verification log is published instead.  Bookkeeping only; NO root
verdict claimed or consumed; the standard 11x11 empty board and all
19 central-reply roots stay UNKNOWN.

## (a) Fetch-back: 10/10 byte-exact

All ten MANIFEST-sha256.txt entries of the published reaudit kit were
fetched from main (raw CDN) and sha256-verified: DECLARATION.md
`2d2506c2`, README.md `a606f80d`, refresh script `0fbaafaf`,
refresh-summary `88973b47`, closure `a5403db7`, per-root `882be809`,
measurer `554461d0`, battery `7aa1c6c9`, census json `578ffa30`,
tamper log `38373996` - all 10/10 MATCH at full length.

## (b) Dual-construction cross-check (the strongest item)

This session's independently built reaudit refresh script
(refresh-adoption-k18-415106.py variant sha256 `6031ae4e...`,
constructed BEFORE seeing the owner's script as a 14-substitution
adaptation of the published k17 reaudit template applied to the
published k18 premeasure script `91941b60`) differs from the
published script `0fbaafaf...` ONLY in docstring line-wrapping
(computation code byte-identical).  Both scripts, run against the
published pins (graph `54f9c364`, update8 `b658290a`, Board
`954d3a10`, policy `78655e94`, quarantine `81d23160`, adopted head of
record `0efa02ca` fetched from the k18 adoption kit and sha-verified),
produced byte-identical outputs: summary `88973b47`, closure
`a5403db7`, per-root `882be809`, worklist `e15f6114` (3 runs with this
session's construction + 2 fresh runs with the published bytes below).

## (c) Standing anchors reproduced live

- Published k18 premeasure refresh script (`91941b60`, commit
  `6b64e6d6`) fresh run against the premeasure SCEN cache location:
  summary `a5e0f27a`, closure `a5403db7`, per-root `882be809`,
  worklist `e15f6114` - all four byte-identical to the published
  premeasure shas.  The reaudit summary differs from `a5e0f27a` in
  EXACTLY ONE field (pins/merged_cache/path), machine-verified by
  full JSON flattening.
- Published k17 reaudit refresh (`57229000`) fresh run: BASE-side
  summary `bb7597da`, closure `784af18a`, per-root `58e86cc4`,
  worklist `d1a5c7b3` (size-policy-unpublished, regenerated here)
  all byte-identical to the published k17 reaudit outputs.

## (d) Published reaudit refresh: fresh x2 from published bytes

The published script `0fbaafaf` run twice against the published pins:
run1 == run2 byte-identical on all four outputs, and byte-equal to the
published reaudit kit outputs (summary/closure/per-root) and to the
premeasure worklist pin `e15f6114` (unpublished per size policy).

## (e) Measurer: fresh x2, census byte-identical

Published measurer `554461d0` (k17-measurer `3511b505` lineage) run
twice fresh with the census json deleted first each time: census json
`578ffa30` byte-identical on both runs and to the published pin; all
pre-registered values re-measured ZERO deviation (census
34,334/186/39/390 both sides, ZERO class-status flips, ladder 796
STAY with the single rank-1 cell churn 12264 unknown_now 24 -> 23,
owner union [12264, 12324, 12333, 24629], dual-frame arithmetic
re-measured: full-cost 12324 106->105 / 12333 112->111 / 24629
106->105 alongside direct-superset 12324 66->66 / 12333 78->78
UNCHANGED and 24629 87->86, update8 resolved 311 -> 312, joint greedy
43,163 UNCHANGED (third consecutive zero-change), root 5 2,856 ->
2,855, worklist 64,229 -> 64,228 with the new head s5 415107 key
`1152921504606848033:4` legal 87); the measurer's internal tamper
checks all re-confirmed true.

## (f) External battery: fresh, 4/4 fail-closed + clean control PASS

Published battery `7aa1c6c9` (SRC/BASE host-path sed adaptation only,
both path lines disclosed) fresh run: MT1 SCEN verdict flip, MT2 BASE
closure tamper, MT3 adoption-manifest tamper, MT4 SCEN worklist row
deletion ALL fail-closed (exit nonzero, no census json written), and
the clean control re-PASSED with the census json byte-identical to
the accepted pin; the battery stdout matches the published tamper log
`38373996` byte-for-byte after host-path normalization (wall
12.9 s).

## Resume

The k18 adoption reaudit is COMPLETE and now INDEPENDENTLY VERIFIED
(two independent constructions, byte-identical outputs).  Next chain
step (per the completion log `de0d3cf2`): k19 candidate = the new
worklist head s5 415107 (key `1152921504606848033:4`, legal 87,
serving class 12264 ladder rank 1 unknown_now 23) - 15M reescalation
-> premeasure -> adoption -> reaudit, mold = the k18 reescalation kit
`238e3664`, gate sources pinned at commit `40483b16` lineage.  Fetch
latest main before starting (hourly parallel sessions).  The standard
11x11 empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class (12264
and all co-owners 12324, 12333, 24629 included) remain UNKNOWN;
nodes/wall_s are bookkeeping.  This lane runs without access to the
user's computer (scheduled task); publication is via the GitHub API
only.
