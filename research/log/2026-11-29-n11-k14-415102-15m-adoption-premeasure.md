# n11 k14 415102 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k14 415102
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record a53b5863... (6,921 rows WIN 234 / LOSS
6,687, k13 415101 15M canonical adoption kit eee95d36+601f73f6+
0362ef27, completion log b6dfd24d, reaudit kit c21f2a67,
completion log 2aba4a10; k14 reescalation kit 926572e6,
completion log 7eebeff9).  Bookkeeping only; NO verdict consumed;
11x11 UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE a53b5863... plus the single
  published k14 415102 15M LOSS row
  (s5verdict,1152921504615236641,0,5,2,4440435) inserted at its
  (lo,hi)-sorted position: 6,922 rows WIN 234 / LOSS 6,688, sha256
  2aa66d044d71ac018d0a0afb0427e0cebbb9484d1caf0fc23fb61de5f5f1db28.
- Calibration: the SAME procedure applied to the published k11
  head dd36b1df... (6,918 rows) plus the published k12 increment
  row reproduces the published k12 head of record ad76f552...
  byte-identically, and the published k12 head ad76f552... (6,920
  rows) plus the published k13 increment row reproduces the
  published k13 head of record a53b5863... byte-identically (both
  verified live on this host BEFORE this log).  The adoption Part
  MUST still run the G6 expected-merged-sha gate against this
  premeasure value under the inherited hand-merge AMENDMENT (the
  pinned merger s5_union_merge.py 90711961 is NOT republished in
  main).

## Census side (published k13 premeasure refresh template, 3-region clone)

- Standing anchor: the published k13 premeasure refresh
  (refresh-premeasure-k13-415101.py, kit
  n11-k13-415101-15m-adoption-premeasure-20261129) re-run during
  the k13 adoption reaudit against the published pins (graph
  54f9c364, update8 b658290a, Board 954d3a10, policy 78655e94,
  quarantine 81d23160, CACHE a53b5863) reproduced the published
  premeasure outputs byte-identically (closure bdfd369c, per-root
  375f7f7a, worklist aec7ffed; summary differs only in the
  recorded cache path, the standing cache-path-difference
  precedent).  The BASE side of this premeasure IS that published
  k13 head-of-record refresh (summary 0958b404).
- SCEN refresh (refresh-premeasure-k14-415102.py, 3-region byte
  clone: docstring / CACHE path / CACHE sha 2aa66d04...,
  published in this premeasure kit; every computation byte
  identical) run THREE times, all outputs byte-identical:
  summary 2d55d7d0, closure e2629760, per-root 5b7eb1ab,
  worklist 9a33be7d (unpublished here per size policy).

## Measured k14 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 STAY with ZERO rank churn; the only
  changed ladder cell is the serving class 12264 (rank 1)
  unknown_now 28 -> 27 via its OWN row.**  (Sixth consecutive
  no-movement adoption of the chain: k09, k10, k11, k12, k13,
  k14.)
- Graph-level owner union of s5 415102 (MEASURED from the frozen
  graph, not inherited text): **[12264, 12277, 12278, 34336]**;
  only 12264 sits inside the current 796-row closure ladder.
  NOTE: this union shares ONLY the serving class 12264 with the
  k13 row's union [12264, 12275, 12276, 34702] - the three
  off-ladder co-owners 12277, 12278, 34336 drop 108 -> 107,
  111 -> 110 and 110 -> 109 via the SAME row (machine-extracted
  BASE/SCEN unknown counts; the k13 co-owners 12275/12276/34702
  are untouched by the k14 row).
- update8: resolved_count 307 -> 308, the k14 row's s5 index
  415102 inserted at resolved index 123 (between 415101 and
  423887), inside the baseline requirement (baseline position
  12021, neighbors 415101/415103); remaining_now 31,321 unchanged;
  win-hit groups 40 unchanged; groups_free_now 131 unchanged.
- Joint greedy 43,170 -> 43,169 (exactly 1 reroute: root 5 only,
  2,860 -> 2,859).  group_best_options_nonfree 2,076 unchanged.
- Worklist 64,233 -> 64,232 (k14 row consumed).  New worklist
  head: s5 415103, key 1152921504623625249:0, legal 78, serving
  class 12264 (ladder rank 1, unknown_now 27 after adoption);
  second row s5 415104, key 1152921504640402465:0, legal 85.
- Inputs: cache_rows 6,921 -> 6,922, verdicts 234/6,687 ->
  234/6,688, cache_rows_in_universe 1,077 -> 1,078,
  known_universe_indices 1,100 -> 1,101.

## Resume

Next Part = k14 415102 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k13_415101.py, BASE a53b5863
(6,921/234/6,687), increment = the k14 LOSS row
(s5verdict,1152921504615236641,0,5,2,4440435), G6
expected-merged-sha = 2aa66d04... (this premeasure), expected
shape 6,922/234/6,688, hand-merge G6 with merge-audit x3 under
the inherited AMENDMENT plus the k11->k12 / k12->k13 byte-exact
calibration lineage.  Then the k14 adoption reaudit (k13 reaudit
kit c21f2a67 template) with the flips/census values
pre-registered from this premeasure, INCLUDING the new owner
union [12264, 12277, 12278, 34336] (re-measure at the adoption
Part; never inherited as text).  The standard 11x11 empty board,
all 19 central-reply roots, the two-stone root {60,27}, the
third-move pair {100,108} and every closure class (12264
included) remain UNKNOWN.
