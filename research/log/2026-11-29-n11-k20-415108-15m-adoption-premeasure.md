# 2026-11-29 n11 k20 415108 15M adoption premeasure

Single-owner premeasure of the k20 415108 15M canonical LOSS-row
adoption (declared reescalation 7104b6be, kit ab996b8f, completion
log 047c906f: s5 index 415108, key 1152921513196782625:0, legal 87,
serving class 12264, C++ gate GATE-PASS 87,15000000,2,4024566
LOSS(2) nodes 4,024,566 = 26.8% of the 15M budget, third_impl
corroboration LOSS(2) nodes 4,680,570; TWELFTH consecutive
worklist-head LOSS).  This premeasure is the standing anchor for
the LATER adoption declaration; nothing is adopted yet and no
verdict is consumed.

## Kit

- Script: research/experiments/n11-k20-415108-15m-adoption-premeasure-20261129/reaudit/scripts/refresh-premeasure-k20-415108.py
  (sha256 222316095b3d52e7c680de511da484453c1904329c2d43d27ae7a24e4ae9019c),
  a byte-clone of the published k19 415107 15M adoption-premeasure
  refresh (script sha256 ede10c1d..., commit 2efe38c6 template)
  differing in EXACTLY the three regions (docstring, CACHE path,
  expected cache sha); every computation byte is identical.
- SCEN cache (unpublished scratch, size policy):
  research/experiments/n11-k20-415108-15m-adoption-premeasure-20261129/scen/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache,
  sha256 a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5,
  6,928 rows WIN 234 / LOSS 6,694 (insert position 647 in (lo,hi)
  order among the data rows).
- Hand-merge calibration (4/4 byte-exact live on this host before
  the SCEN merge): k15 head 54aaa796... + k16 increment row ->
  a0aeb868..., k16 head + k17 increment row -> 5d4106a5..., k17
  head + k18 increment row -> 0efa02ca..., k18 head + k19 increment
  row -> eb147098... (all four published head caches fetched from
  main and sha-verified first).
- Pinned inputs sha-verified on this host: dependency graph
  54f9c364..., Board source independent.py 954d3a10..., evidence
  policy 78655e94..., quarantine 81d23160..., update8 plan (schema
  n11-night-repaired-joint-plan-update8-v1, union 31,859).
- 3 independent runs: ALL outputs byte-identical (refresh-summary
  119324a9..., closure-classes 2d27605c..., per-root-coverage
  08da0fde..., probe-worklist 75f5358e... 3,713,067 B - the
  summary/closure/per-root are re-published by the LATER adoption
  reaudit per size policy; the worklist stays sha-pinned only).

## Standing-anchor check

Published k19 adoption-reaudit outputs (commit 6162b3a5: closure
d7ca2904..., per-root 66c87df4...) fetched and diffed against this
premeasure's SCEN outputs:
- closure-classes.csv: EXACTLY ONE changed cell - rank 1 class
  12264 unknown_now 22 -> 21; all 796 ladder rows STAY, ZERO
  membership churn, ZERO rank churn (fifth consecutive
  completely-quiet ladder for this chain).
- per-root-coverage.csv: root5 individual greedy 2,854 -> 2,853
  AND root3 5,432 -> 5,431 (TWO per-root reroutes this Part,
  versus k19's single root5 reroute; both disclosed).

## Pre-registered adoption deltas (SSOT = the LATER reaudit's fresh
re-measurement at the then-current head; adopt-then-measure)

- SCEN candidate head of record: a6dfdd15... (6,928 rows WIN 234 /
  LOSS 6,694); increment = the single published k20 row
  s5verdict,1152921513196782625,0,5,2,4024566 (insert pos 647).
- Census: ZERO flips - unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 (identical in BASE and SCEN; a LOSS
  row never win-hits an owner class).
- Ladder: 796 STAY; single-cell churn 12264 rank 1 unknown_now
  22 -> 21 via its OWN row; ZERO rank churn elsewhere.
- MEASURED owner union of s5 415108 at the frozen graph 54f9c364:
  **[12264, 12284, 12285, 33304]** - a NEW union, sharing only
  12264 with the k19 union [12264, 12303, 12328, 28007].  Full
  s4_cost frames (the pre-registered frame, inherited from the
  k17/k18/k19 premeasures): 12264 22 -> 21, 12284 105 -> 104,
  12285 111 -> 110, 33304 109 -> 108; cost boundaries
  52/105/111/109.  DUAL-FRAME DISCLOSURE (published measurer
  definition: direct-superset = class mask plus exactly one
  stone): 12264 22 -> 21 (both frames coincide), 12284 39 -> 38,
  12285 73 -> 72, 33304 69 -> 68; UNLIKE k19 (where the adopted
  row was a non-immediate descendant of 12303), the k20 row is an
  IMMEDIATE direct-superset descendant of ALL FOUR owner classes,
  so all four direct frames drop.  All three co-owners 12284,
  12285, 33304 are OFF-LADDER (absent from closure-classes.csv);
  no ladder tie is crossed.
- update8: resolved among baseline requirement 313 -> 314 (the
  adopted index sits inside the frozen baseline requirement);
  remaining_now 31,321 unchanged; win-hit group set unchanged
  (40); groups_free_now 131 unchanged.
- Joint greedy: 43,163 -> 43,163 UNCHANGED (FIFTH consecutive
  zero-change).
- Per-root greedy: root5 2,854 -> 2,853; root3 5,432 -> 5,431
  (two reroutes, both via the same adopted row).
- Worklist: 64,227 -> 64,226; NEW head s5 415109 (key
  1152921538966586401:0, legal 85, serving class 12264,
  class_unknown_now 21), second row s5 415110 (key
  1152921573326324769:0, legal 76), third row s5 415111 (key
  1152939096792892449:0, legal 87).
- Inputs: cache rows 6,927 -> 6,928 (LOSS 6,693 -> 6,694);
  cache_rows_in_universe 1,083 -> 1,084; known universe indices
  1,106 -> 1,107.

## Claim status

NO verdict claimed or consumed; the standard 11x11 empty board,
all 19 central-reply roots, two-stone root {60,27}, third-move
pair {100,108} and every closure class (12264, 12284, 12285,
33304 and all co-owners included) remain UNKNOWN.  Nodes, wall_s
and the greedy/worklist arithmetic above are bookkeeping and
pre-registrations for the LATER adoption Part, never verdicts.
The next escalation after a k20 adoption would be the new
worklist head s5 415109 (legal 85).
