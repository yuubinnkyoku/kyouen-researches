# 2026-11-29 n11 k21 415109 15M adoption premeasure

Single-owner premeasure of the k21 415109 15M canonical LOSS-row
adoption (declared reescalation 02812027, kit ad0ec85e, completion
log bc2b757e: s5 index 415109, key 1152921538966586401:0, legal 85,
serving class 12264, C++ gate GATE-PASS 85,15000000,2,3618190
LOSS(2) nodes 3,618,190 = 24.1% of the 15M budget, third_impl
corroboration LOSS(2) nodes 4,189,312; THIRTEENTH consecutive
worklist-head LOSS).  This premeasure is the standing anchor for
the LATER adoption declaration; nothing is adopted yet and no
verdict is consumed.

## Kit

- Script: research/experiments/n11-k21-415109-15m-adoption-premeasure-20261129/reaudit/scripts/refresh-premeasure-k21-415109.py
  (sha256 b454c244e5e49dde9f90093304f5e2b9b709f02e96fd608390dc7ef7669e4fe4),
  a byte-clone of the published k20 415108 15M adoption-premeasure
  refresh (script sha256 22231609..., commit 9834c621 template)
  differing in EXACTLY the three regions (docstring, CACHE path,
  expected cache sha); every computation byte is identical.
- SCEN cache (unpublished scratch, size policy):
  research/experiments/n11-k21-415109-15m-adoption-premeasure-20261129/scen/merged-exact-s5-chain-plus-k21-415109-15m-20261129.cache,
  sha256 30db3ff380ad095f1b15272ad3eee460b6dd9defcff809e2415eecbe14c05001,
  6,929 rows WIN 234 / LOSS 6,695 (insert position 767 in (lo,hi)
  order among the data rows).
- Hand-merge calibration (5/5 byte-exact live on this host before
  the SCEN merge): k16 head + k17 increment row -> 5d4106a5...,
  k17 head + k18 increment row -> 0efa02ca..., k18 head + k19
  increment row -> eb147098..., AND k19 head eb147098... + k20
  increment row -> a6dfdd15... (the published BASE of this Part,
  reproduced byte-exactly from the published k19 head fetched from
  main and sha-verified first; the k15->k16 calibration was
  verified live at the k20 premeasure and is inherited).
- Pinned inputs sha-verified on this host: dependency graph
  54f9c364..., Board source independent.py 954d3a10..., evidence
  policy 78655e94..., quarantine 81d23160..., update8 plan (schema
  n11-night-repaired-joint-plan-update8-v1, union 31,859).
- 3 independent runs: ALL outputs byte-identical (refresh-summary
  934a4a8c..., closure-classes 2b0b65ea..., per-root-coverage
  804b1b30..., probe-worklist 5ed98a59... 3,713,014 B - the
  summary/closure/per-root are re-published by the LATER adoption
  reaudit per size policy; the worklist stays sha-pinned only).

## Standing-anchor check

Published k20 adoption-reaudit outputs (commit 30bdd8c9 lineage:
closure 2d27605c..., per-root 08da0fde...) fetched and diffed
against this premeasure's SCEN outputs:
- closure-classes.csv: EXACTLY ONE changed cell - rank 1 class
  12264 unknown_now 21 -> 20; all 796 ladder rows STAY, ZERO
  membership churn, ZERO rank churn (sixth consecutive
  completely-quiet ladder for this chain).
- per-root-coverage.csv: root5 individual greedy 2,853 -> 2,852
  (ONE per-root reroute this Part, versus k20's two; disclosed).

## Pre-registered adoption deltas (SSOT = the LATER reaudit's fresh
re-measurement at the then-current head; adopt-then-measure)

- SCEN candidate head of record: 30db3ff3... (6,929 rows WIN 234 /
  LOSS 6,695); increment = the single published k21 row
  s5verdict,1152921538966586401,0,5,2,3618190 (insert pos 767).
- Census: ZERO flips - unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 (identical in BASE and SCEN; a LOSS
  row never win-hits an owner class).
- Ladder: 796 STAY; single-cell churn 12264 rank 1 unknown_now
  21 -> 20 via its OWN row; ZERO rank churn elsewhere.
- MEASURED owner union of s5 415109 at the frozen graph 54f9c364:
  **[12264, 12288, 12289, 30683]** - a NEW union, sharing only
  12264 with the k20 union [12264, 12284, 12285, 33304].  Full
  s4_cost frames (the pre-registered frame, inherited from the
  k17-k20 premeasures): 12264 21 -> 20, 12288 103 -> 102,
  12289 105 -> 104, 30683 112 -> 111; cost boundaries
  21/103/105/112.  DUAL-FRAME DISCLOSURE (published measurer
  definition: direct-superset = class mask plus exactly one
  stone): 12264 21 -> 20 (both frames coincide), 12288 36 -> 35,
  12289 60 -> 59, 30683 71 -> 70; LIKE k20 (and unlike k19, where
  the adopted row was a non-immediate descendant of 12303), the
  k21 row is an IMMEDIATE direct-superset descendant of ALL FOUR
  owner classes, so all four direct frames drop.  All three
  co-owners 12288, 12289, 30683 are OFF-LADDER (absent from
  closure-classes.csv); no ladder tie is crossed.
- update8: resolved among baseline requirement 314 -> 315 (the
  adopted index sits inside the frozen baseline requirement);
  remaining_now 31,321 unchanged; win-hit group set unchanged
  (40); groups_free_now 131 unchanged.
- Joint greedy: 43,163 -> 43,163 UNCHANGED (SIXTH consecutive
  zero-change).
- Per-root greedy: root5 2,853 -> 2,852 (one reroute, via the
  adopted row).
- Worklist: 64,226 -> 64,225; NEW head s5 415110 (key
  1152921573326324769:0, legal 76, serving class 12264,
  class_unknown_now 20), second row s5 415111 (key
  1152939096792892449:0, legal 87), third row s5 415112 (key
  1153062242095203361:0, legal 88).
- Inputs: cache rows 6,928 -> 6,929 (LOSS 6,694 -> 6,695);
  cache_rows_in_universe 1,084 -> 1,085; known universe indices
  1,107 -> 1,108.

## Claim status

NO verdict claimed or consumed; the standard 11x11 empty board,
all 19 central-reply roots, two-stone root {60,27}, third-move
pair {100,108} and every closure class (12264, 12288, 12289,
30683 and all co-owners included) remain UNKNOWN.  Nodes, wall_s
and the greedy/worklist arithmetic above are bookkeeping and
pre-registrations for the LATER adoption Part, never verdicts.
The next escalation after a k21 adoption would be the new
worklist head s5 415110 (legal 76).
