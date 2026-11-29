# 2026-11-29 n11 k22 415110 15M adoption premeasure

Single-owner premeasure of the k22 415110 15M canonical LOSS-row
adoption (declared reescalation fc8d7448, kit 97126024, completion
log 2cb6f9e0: s5 index 415110, key 1152921573326324769:0, legal 76,
serving class 12264, C++ gate GATE-PASS 76,15000000,2,2829839
LOSS(2) nodes 2,829,839 = 18.9% of the 15M budget, third_impl
corroboration LOSS(2) nodes 3,249,001; FOURTEENTH consecutive
worklist-head LOSS).  This premeasure is the standing anchor for
the LATER k22 adoption declaration; nothing is adopted yet and no
verdict is consumed.  The k21 adoption Part itself belongs to the
k21 premeasure owner per the single-owner rule and is NOT part of
this premeasure; this premeasure's BASE is the k21 SCEN candidate
head of record 30db3ff3... (6,929/234/6,695, pinned by the
published k21 premeasure 751f6449), which is byte-deterministic
from published bytes (see hand-merge calibration below).  If the
k21 adoption owner's published merged head differs from
30db3ff3... for any reason, this premeasure is void and must be
redone.

## Kit

- Script: research/experiments/n11-k22-415110-15m-adoption-premeasure-20261129/reaudit/scripts/refresh-premeasure-k22-415110.py
  (sha256 f306885e18dd15166d141c2189164a47c5910fc138df36c103ded95c4c8be652),
  a byte-clone of the published k21 415109 15M adoption-premeasure
  refresh (script sha256 b454c244..., commit 751f6449 template)
  differing in EXACTLY the three regions (docstring, CACHE path,
  expected cache sha); every computation byte is identical.
- SCEN cache (unpublished scratch, size policy):
  research/experiments/n11-k22-415110-15m-adoption-premeasure-20261129/scen/merged-exact-s5-chain-plus-k22-415110-15m-20261129.cache,
  sha256 f8691176660ec03c977009d18ad899dc17b8e0e0ac625f914271f86f0ad0c506,
  6,930 rows WIN 234 / LOSS 6,696 (insert position 795 in (lo,hi)
  order among the data rows, 0-based).
- Hand-merge calibration (5/5 byte-exact live on this host before
  the SCEN merge, on top of the published k21 premeasure's own
  5/5): k16 head a0aeb868... + k17 increment row -> 5d4106a5...,
  k17 head + k18 increment row -> 0efa02ca..., k18 head + k19
  increment row -> eb147098..., k19 head eb147098... + k20
  increment row -> a6dfdd15... (the published k20 head, fetched
  from main and sha-verified first), AND k20 head a6dfdd15... +
  k21 increment row -> 30db3ff380ad095f1b15272ad3eee460b6dd9defcff809e2415eecbe14c05001
  (the published k21 premeasure SCEN pin, reproduced
  byte-identically here; insert position 767 0-based).
- Pinned inputs sha-verified on this host: dependency graph
  54f9c364..., Board source independent.py 954d3a10..., evidence
  policy 78655e94..., quarantine 81d23160..., update8 plan (schema
  n11-night-repaired-joint-plan-update8-v1).
- Template calibration BEFORE the k22 SCEN runs: the published
  k21 premeasure script b454c244 (fetched from main, unmodified)
  was re-run fresh on this host against the reconstructed k21
  SCEN 30db3ff3... and ALL FOUR outputs reproduce the published
  k21 premeasure pins byte-identically (refresh-summary
  934a4a8c..., closure-classes 2b0b65ea..., per-root-coverage
  804b1b30..., probe-worklist 5ed98a59... 3,713,014 B; 3
  independent runs all byte-identical) - the standing-anchor BASE
  outputs of this premeasure are byte-identical to the published
  k21 premeasure outputs.
- 3 independent runs of the k22 byte-clone: ALL outputs
  byte-identical (refresh-summary d3f05554..., closure-classes
  647b790d..., per-root-coverage be1b75cf..., probe-worklist
  d2698a1f... 3,712,907 B - the summary/closure/per-root are
  re-published by the LATER adoption reaudit per size policy; the
  worklist stays sha-pinned only).

## Standing-anchor check

This premeasure's SCEN outputs diffed against the k21 premeasure
SCEN outputs (byte-identical to the published pins, see above):
- closure-classes.csv: TWO changed cells - rank 1 class 12264
  unknown_now 20 -> 19 (via its OWN row), AND class 12290
  (key 1152921573326323745:0, an OFF-SERVE co-owner, see below)
  unknown_now 96 -> 95, which crosses the 95-tie boundary upward
  (rank 443 -> 430); the 13 classes that sat between shift down
  by exactly one rank (rank churn, membership STAY).  All 796
  ladder rows STAY, ZERO membership churn.  This is the first
  ladder rank churn beyond the serving cell since the k15
  reaudit swap - a MEASURED fact about the 12290 tie-crossing,
  not a claim about any class verdict.
- per-root-coverage.csv: root5 individual greedy 2,852 -> 2,851
  (ONE per-root reroute this Part, via the adopted row; disclosed).

## Pre-registered adoption deltas (SSOT = the LATER reaudit's fresh
re-measurement at the then-current head; adopt-then-measure)

- SCEN candidate head of record: f8691176... (6,930 rows WIN 234 /
  LOSS 6,696); increment = the single published k22 row
  s5verdict,1152921573326324769,0,5,2,2829839 (insert pos 795
  0-based).
- Census: ZERO flips - unknown 34,334 / excluded_now 186 /
  free_now 39 / excluded 390 (identical in BASE and SCEN; a LOSS
  row never win-hits an owner class).
- Ladder: 796 STAY membership; churn = 12264 rank 1 unknown_now
  20 -> 19 via its OWN row, plus the 12290 tie-crossing rank shift
  443 -> 430 (96 -> 95) with the 13 intermediate rows rank+1
  (membership STAY, disclosed above).
- MEASURED owner union of s5 415110 at the frozen graph 54f9c364:
  **[12264, 12290, 12291, 29734]** - a NEW union, sharing only
  12264 with the k21 union [12264, 12288, 12289, 30683].  Method
  calibration: the same measurement reproduces the published k21
  owner union exactly (k21 row, BASE a6dfdd15 -> SCEN 30db3ff3:
  [12264, 12288, 12289, 30683] with cost frames 21 -> 20 /
  103 -> 102 / 105 -> 104 / 112 -> 111 and direct frames 21 -> 20 /
  36 -> 35 / 60 -> 59 / 71 -> 70, all four published values
  byte-matched).  Full s4_cost frames (the pre-registered frame,
  inherited from the k17-k21 premeasures): 12264 20 -> 19,
  12290 96 -> 95, 12291 104 -> 103, 29734 101 -> 100; cost
  boundaries 20/96/104/101.  DUAL-FRAME DISCLOSURE (published
  measurer definition: direct-superset = class mask plus exactly
  one stone): 12264 20 -> 19 (both frames coincide), 12290 33 -> 32,
  12291 58 -> 57, 29734 67 -> 66; LIKE k20/k21, the k22 row is an
  IMMEDIATE direct-superset descendant of ALL FOUR owner classes,
  so all four direct frames drop.  Co-owner 12290 is ON the
  closure ladder (rank 443 in BASE); co-owners 12291 and 29734 are
  OFF-LADDER (absent from closure-classes.csv); no ladder tie is
  crossed except the disclosed 12290 95-tie.
- update8: resolved among baseline requirement 315 -> 316 (the
  adopted index 415110 sits inside the frozen baseline
  requirement); remaining_now 31,321 unchanged; win-hit group set
  unchanged (40); groups_free_now 131 unchanged.
- Joint greedy: 43,163 -> 43,163 UNCHANGED (SEVENTH consecutive
  zero-change).
- Per-root greedy: root5 2,852 -> 2,851 (one reroute, via the
  adopted row).
- Worklist: 64,225 -> 64,223 (MEASURED: the adopted row 415110 was
  listed under BOTH of its serving classes - the 12264 head entry
  AND a 12290-serving entry - and both entries leave; no row is
  added, disclosed); NEW
  head s5 415111 (key 1152939096792892449:0, legal 87, serving
  class 12264, class_unknown_now 19), second row s5 415112 (key
  1153062242095203361:0, legal 88), third row s5 415113 (key
  1153202979583558689:0, legal 76).
- Inputs: cache rows 6,929 -> 6,930 (LOSS 6,695 -> 6,696);
  cache_rows_in_universe 1,085 -> 1,086; known universe indices
  1,108 -> 1,109.

## Claim status

NO verdict claimed or consumed; the standard 11x11 empty board,
all 19 central-reply roots, two-stone root {60,27}, third-move
pair {100,108} and every closure class (12264, 12290, 12291,
29734 and all co-owners included) remain UNKNOWN.  Nodes, wall_s
and the greedy/worklist arithmetic above are bookkeeping and
pre-registrations for the LATER k22 adoption Part, never
verdicts.  The next escalation after a k22 adoption would be the
new worklist head s5 415111 (legal 87).  The k21 adoption Part
(declaration, kit, completion log) and its reaudit belong to the
k21 premeasure owner and must be published before any k22
adoption declaration.
