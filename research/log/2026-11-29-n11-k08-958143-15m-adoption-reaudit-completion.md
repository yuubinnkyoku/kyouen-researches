# Completion log: n11 k08 958143 15M adoption reaudit flip-census (2026-11-29)

Kit: `research/experiments/n11-k08-958143-15m-adoption-reaudit-20261129/`
(declaration `67a242b2` at HEAD pin `2bd9e553`; kit commit `5762112e`,
fetch-back 10/10 byte-identical).

## Result: declaration prediction HOLDS with ZERO deviation

BASE `5a4234a1...` (k07 head of record, 6,915/233/6,682) vs SCEN
`420644be...` (k08 head of record, 6,916/234/6,682):

- **Status flips: ZERO** (both owner classes 34269 and 34912
  pre-excluded at BASE; census unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 identical both sides).
- **FIRST serving-class closure ladder EXIT**: 34269 leaves
  (rank 1, unknown_now 1 -> 0; k08 is its last cost-unknown);
  ladder 797 -> 796; no entries; new ladder top class 12264
  (unknown_now 33).
- Rank churn: 781 cells, 780 exactly -1, single exception 34912
  rank 46 -> 30, unknown_now 55 -> 54.
- update8: resolved 301 -> 302 (new_resolved [958143]), remaining
  31,321 / groups_free_now 131 / win-hit groups 40 all unchanged.
- Scheduling: joint greedy 43,175 unchanged; worklist 64,240 ->
  64,238 (both s5 958143 probe rows, serving 34269 and 34912,
  removed); per-root re-route root 24 only (2,765 -> 2,764);
  group_best_options_nonfree 2,080 -> 2,076.

## Verification chain

- Fresh refresh x3 (script sha `815573e5`, 3-region clone of the
  k07 refresh): all four outputs byte-identical across runs and
  to the declaration pins (closure `4a345d68`, per-root
  `d9668bab`, summary `b74df42d`, worklist `0fdb7d03` /
  3,713,714 B, unpublished per size policy).
- Measurer x3: census json byte-identical (`c140926f...`),
  all fail-closed pins and pre-registered assertions PASS.
- External tamper battery: 4/4 fail-closed + clean control PASS.
- Kit MANIFEST-sha256 lists all published kit file shas.

## Incident disclosure (host-side, does not affect the chain)

The sandbox execution environment was reset (timeout-kill) between
the scratch premeasure and the kit build, wiping the local working
tree. Everything of substance was already published (declaration
`67a242b2` pins every sha), so the kit was REBUILT from published
main: the repo tree was re-fetched, the refresh script was
re-derived as the same 3-region clone (sha re-verified against the
declaration pin BEFORE any run), and all outputs were regenerated
fresh. The pre-reset measurer/battery runs had produced census
sha `c140926f...` and the same battery PASS; the post-reset
rebuild reproduced the identical census sha byte-for-byte, which
confirms the reconstruction. No local-only state carries any
evidence weight.

## Standing status guard

Bookkeeping only: no root verdict consumed, no root freed, no
root excluded, no coverage claim. The 34269 EXIT is a
scheduling/census statement, NOT a class-completion claim (its
win_hit groups keep unknown_s5_children 54 at SCEN). The standard
11x11 empty board and all 19 central-reply roots remain UNKNOWN;
11x11 is unsolved. Next chain event: the 25th fresh
closure-ladder-top selection on the new 796-row ladder (top class
12264).
