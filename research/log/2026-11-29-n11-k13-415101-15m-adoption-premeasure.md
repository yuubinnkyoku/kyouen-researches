# n11 k13 415101 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k13 415101
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record ad76f552... (6,920 rows WIN 234 / LOSS
6,686, k12 415100 15M canonical adoption kit 4dce7a04+2d9356a2,
reaudit kit 5b6307d9, completion log c0180efd; k13 reescalation
kit ed1ac668, completion log a5bf3743).  Bookkeeping only; NO
verdict consumed; 11x11 UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE ad76f552... plus the single
  published k13 415101 15M LOSS row
  (s5verdict,1152921504611042337,0,5,2,3565863) inserted at its
  (lo,hi)-sorted position (between 1152921504611042304:536871040
  and 1152921504611107840:536870912): 6,921 rows WIN 234 / LOSS
  6,687, sha256
  a53b5863975bca1a0704d0f02852ba8fd3ab14fa0839ea3732534b4308fbd939.
- Calibration: the SAME procedure applied to the published k10
  head 4dced109... (6,918 rows) plus the published k11 increment
  row reproduces the published k11 head of record dd36b1df...
  byte-identically, and the published k11 head dd36b1df... plus
  the published k12 increment row reproduces the published k12
  head of record ad76f552... byte-identically (both verified live
  on this host BEFORE this log).  The adoption Part MUST still run
  the G6 expected-merged-sha gate against this premeasure value
  under the inherited hand-merge AMENDMENT (the pinned merger
  s5_union_merge.py 90711961 is NOT republished in main).

## Census side (published k12 reaudit refresh template, 3-region clone)

- Standing anchor: the published k12 premeasure refresh
  (refresh-premeasure-k12-415100.py, kit
  n11-k12-415100-15m-adoption-premeasure-20261129) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE ad76f552) reproduces the published k12 adoption-reaudit
  outputs byte-identically (closure f09bedb8, per-root aab5113f;
  summary differs only in the recorded cache path, the standing
  cache-path-difference precedent).
- SCEN refresh (refresh-premeasure-k13-415101.py, 3-region byte
  clone: docstring / CACHE path / CACHE sha a53b5863...,
  published in this premeasure kit; every computation byte
  identical) run THREE times, all outputs byte-identical:
  summary 0958b404, closure bdfd369c, per-root 375f7f7a,
  worklist aec7ffed (3,713,449 B, unpublished here per size
  policy).

## Measured k13 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 STAY with ZERO rank churn; the only
  changed ladder cell is the serving class 12264 (rank 1)
  unknown_now 29 -> 28 via its OWN row.**  (Fifth consecutive
  no-movement adoption of the chain: k09, k10, k11, k12, k13.)
- Graph-level owner union of s5 415101 (MEASURED from the frozen
  graph, not inherited text): **[12264, 12275, 12276, 34702]**;
  only 12264 sits inside the current 796-row closure ladder.  The
  three off-ladder co-owners drop 12275: 107 -> 106, 12276:
  111 -> 110, 34702: 107 -> 106 via the SAME row
  (machine-extracted BASE/SCEN unknown counts).
- update8: resolved_count 306 -> 307, the k13 row's s5 index
  415101 inserted at resolved index 122 (between 415100 and
  415102), inside the baseline requirement (baseline position
  12020, neighbors 415100/415102); remaining_now 31,321 unchanged;
  win-hit groups 40 unchanged; groups_free_now 131 unchanged.
- Joint greedy 43,171 -> 43,170 (exactly 1 reroute: root 5 only,
  2,861 -> 2,860).  group_best_options_nonfree 2,076 unchanged.
- Worklist 64,234 -> 64,233 (k13 row consumed).  New worklist
  head: s5 415102, key 1152921504615236641:0, legal 92, serving
  class 12264 (ladder rank 1, unknown_now 28 after adoption);
  second row s5 415103, key 1152921504623625249:0, legal 78.
- Inputs: cache_rows 6,920 -> 6,921, verdicts 234/6,686 ->
  234/6,687, cache_rows_in_universe 1,076 -> 1,077,
  known_universe_indices 1,099 -> 1,100.

## Resume

Next Part = k13 415101 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k12_415100.py, BASE ad76f552
(6,920/234/6,686), increment = the k13 LOSS row
(s5verdict,1152921504611042337,0,5,2,3565863), G6
expected-merged-sha = a53b5863... (this premeasure), expected
shape 6,921/234/6,687, hand-merge G6 with merge-audit x3 under
the inherited AMENDMENT plus the k10->k11 / k11->k12 byte-exact
calibration lineage.  Then the k13 adoption reaudit (k12 reaudit
kit 5b6307d9 template) with the flips/census values
pre-registered from this premeasure.  The graph-level owner union
must be re-measured at the adoption Part (never inherited as
text).  The standard 11x11 empty board, all 19 central-reply
roots, the two-stone root {60,27}, the third-move pair
{100,108} and every closure class (12264 included) remain
UNKNOWN.
