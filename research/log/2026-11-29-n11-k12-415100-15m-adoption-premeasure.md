# n11 k12 415100 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k12 415100
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record dd36b1df... (6,919 rows WIN 234 / LOSS
6,685, k11 415099 15M canonical adoption kit c5d75b85+ec643fc6,
reaudit kit 2c261504, completion log 9c43ae03).  Bookkeeping
only; NO verdict consumed; 11x11 UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE dd36b1df... plus the single
  published k12 415100 15M LOSS row
  (s5verdict,1152921504606852129,0,5,2,2367729) inserted at its
  (lo,hi)-sorted position (between 1152921504606852097:536870912
  and 1152921504606853120:33554434): 6,920 rows WIN 234 / LOSS
  6,686, sha256
  ad76f55218f8556f56f972fa568e983cd51dc35543295d6e9f467d51e1a27864.
- Calibration: the SAME procedure applied to the published k09
  head f532e6ed... (6,917 rows) plus the published k10 increment
  row reproduces the published k10 merged cache byte-identically
  (sha256 4dced109... verified), and the published k10 head
  4dced109... plus the published k11 increment row reproduces the
  published k11 head of record dd36b1df... byte-identically
  (both verified live on this host BEFORE this log).  The adoption
  Part MUST still run the G6 expected-merged-sha gate against this
  premeasure value under the k11 kit's hand-merge AMENDMENT (the
  pinned merger s5_union_merge.py 90711961 is NOT republished in
  main).

## Census side (published k11 reaudit refresh template, 3-region clone)

- Standing anchor: the published k11 reaudit refresh
  (refresh-adoption-k11-415099.py, kit 2c261504, sha 0db5f2ad)
  re-run on this host against the published pins (graph 54f9c364,
  update8 b658290a, Board 954d3a10, policy 78655e94, quarantine
  81d23160, CACHE dd36b1df) reproduces all four published outputs
  byte-identically (summary 3bf2f189, closure a8f0b238, per-root
  cc61435f, worklist 7d4a2333).
- SCEN refresh (refresh-premeasure-k12-415100.py, 3-region byte
  clone: docstring / CACHE path / CACHE sha ad76f552...,
  published in this premeasure kit; every computation byte
  identical) run THREE times, all outputs byte-identical:
  summary 4b6c9b06, closure f09bedb8, per-root aab5113f,
  worklist ac11dc55 (3,713,502 B, unpublished here per size
  policy).

## Measured k12 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 STAY with ZERO rank churn; the only
  changed ladder cell is the serving class 12264 (rank 1)
  unknown_now 30 -> 29 via its OWN row.**  (Fourth consecutive
  no-movement adoption of the chain: k09, k10, k11, k12.)
- Graph-level owner union of s5 415100 (MEASURED from the frozen
  graph, not inherited text): **[12264, 12267, 12268, 34880]**;
  only 12264 sits inside the current 796-row closure ladder.  The
  three off-ladder co-owners drop 12267: 96 -> 95, 12268:
  103 -> 102, 34880: 99 -> 98 via the SAME row (machine-extracted
  BASE/SCEN unknown counts).
- update8: resolved_count 305 -> 306, the k12 row's s5 index
  415100 inserted at resolved index 121 (between 415099 and
  423887), inside the baseline requirement (baseline position
  12019, neighbors 415099/415101); remaining_now 31,321
  unchanged; win-hit groups 40 unchanged; groups_free_now 131
  unchanged.
- Joint greedy 43,172 -> 43,171 (exactly 1 reroute: root 5 only,
  2,862 -> 2,861).  group_best_options_nonfree 2,076 unchanged.
- Worklist 64,235 -> 64,234 (k12 row consumed).  New worklist
  head: s5 415101, key 1152921504611042337:0, legal 87, serving
  class 12264 (ladder rank 1, unknown_now 29 after adoption);
  second row s5 415102, key 1152921504615236641:0, legal 92.
- Inputs: cache_rows 6,919 -> 6,920, verdicts 234/6,685 ->
  234/6,686, cache_rows_in_universe 1,075 -> 1,076.

## Resume

Next Part = k12 415100 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k11_415099.py, BASE dd36b1df
(6,919/234/6,685), increment = the k12 LOSS row
(s5verdict,1152921504606852129,0,5,2,2367729), G6
expected-merged-sha = ad76f552... (this premeasure), expected
shape 6,920/234/6,686, hand-merge G6 with merge-audit x3 under
the k11 AMENDMENT plus the k09->k10 / k10->k11 byte-exact
calibration lineage.  Then the k12 adoption reaudit (k11 reaudit
kit 2c261504 template) with the flips/census values
pre-registered from this premeasure.  The graph-level owner union
must be re-measured at the adoption Part (never inherited as
text).  The standard 11x11 empty board, all 19 central-reply
roots, the two-stone root {60,27}, the third-move pair
{100,108} and every closure class (12264 included) remain
UNKNOWN.
