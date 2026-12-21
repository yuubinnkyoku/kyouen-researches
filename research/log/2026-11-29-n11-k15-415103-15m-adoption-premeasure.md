# n11 k15 415103 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k15 415103
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record 2aa66d04... (6,922 rows WIN 234 / LOSS
6,688, k14 415102 15M canonical adoption kit commits 5785b832 +
6778fc57, completion log 1c3ecf6e, reaudit kit 4d58ff6c,
completion log 2c57dcdf; k15 reescalation kit f3309e02, completion
log fe06d467).  Bookkeeping only; NO verdict consumed; 11x11
UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE 2aa66d04... plus the single
  published k15 415103 15M LOSS row
  (s5verdict,1152921504623625249,0,5,2,2042919) inserted at its
  (lo,hi)-sorted position (between 1152921504623624484:0 and
  1152921504624672768:536903680): 6,923 rows WIN 234 / LOSS 6,689,
  sha256 54aaa7968c1855d7c3be1908dca7aa6262d1f4e79834c94ec7ddbe09a4f03df0.
- Calibration (all three verified live on this host BEFORE this
  log): the SAME procedure applied to the published k10 head
  4dced109... (6,918 rows) plus the published k11 increment row
  reproduces the published k11 head of record dd36b1df...
  byte-identically; the published k12 head ad76f552... (6,920
  rows) plus the published k13 increment row reproduces the
  published k13 head of record a53b5863... byte-identically; and
  the published k13 head a53b5863... (6,921 rows) plus the
  published k14 increment row reproduces the published k14 head of
  record 2aa66d04... byte-identically.  The adoption Part MUST
  still run the G6 expected-merged-sha gate against this
  premeasure value under the inherited hand-merge AMENDMENT (the
  pinned merger s5_union_merge.py 90711961 is NOT republished in
  main).

## Census side (published k14 reaudit refresh template, 3-region clone)

- Standing anchor: the published k14 adoption reaudit refresh
  (refresh-adoption-k14-415102.py, sha 87c3da9f, kit
  n11-k14-415102-15m-adoption-reaudit-20261129) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE 2aa66d04) reproduced the published reaudit outputs
  byte-identically: closure e2629760, per-root 5b7eb1ab, worklist
  9a33be7d, summary 39a9e6b0 (summary byte-identical too, same
  cache path as the published kit).  The BASE side of this
  premeasure IS that published k14 head-of-record refresh.
- SCEN refresh (refresh-premeasure-k15-415103.py, 3-region byte
  clone of the published k14 premeasure refresh 8dd6d9f6: docstring
  / CACHE path / CACHE sha 54aaa796..., published in this
  premeasure kit; every computation byte identical) run THREE
  times, all outputs byte-identical: summary 52e720ca, closure
  d64b8b1a, per-root b1f34723, worklist 403bbc82 (3,713,343 B,
  unpublished here per size policy).

## Measured k15 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 with exactly ONE membership swap at
  rank 471 (FIRST ladder membership churn since the k06 reaudit):
  class 32191 (unknown 97) EXITS, class 12279 (unknown 97 after
  the k15 row drops it 98 -> 97) ENTERS at the same rank 471.**
  ZERO rank churn at every other ladder cell; the only other
  changed ladder cell is the serving class 12264 (rank 1)
  unknown_now 27 -> 26 via its OWN row.
- Graph-level owner union of s5 415103 (MEASURED from the frozen
  graph, not inherited text): **[12264, 12279, 12280, 34055]**;
  only 12264 sits inside the current 796-row closure ladder.
  NOTE: this union shares ONLY the serving class 12264 with the
  k14 row's union [12264, 12277, 12278, 34336] - the three
  off-ladder co-owners 12279, 12280, 34055 drop 98 -> 97,
  103 -> 102 and 101 -> 100 via the SAME row (machine-extracted
  BASE/SCEN unknown counts; the k14 co-owners 12277/12278/34336
  are untouched by the k15 row).  The 12279 drop crosses the
  unknown-97 tie at ladder rank 471 and drives the membership
  swap above.
- update8: resolved_count 308 -> 309, the k15 row's s5 index
  415103 inserted at resolved index 124 (between 415102 and
  423887), inside the baseline requirement (baseline position
  12022, neighbors 415102/415104); remaining_now 31,321
  unchanged; win-hit groups 40 unchanged; groups_free_now 131
  unchanged.
- **Joint greedy 43,169 -> 43,163 (drop of SIX, the FIRST
  multi-item joint-greedy drop of the chain; k09-k14 adoptions
  were all -1)**; unique_groups 2,115 unchanged; per-root reroute
  root 5 only, 2,859 -> 2,858 (the only per-root greedy change).
  group_best_options_nonfree 2,076 unchanged.  Recorded as a
  MEASUREMENT of the joint-greedy mechanism at this head, not an
  interpretation.
- Worklist 64,232 -> 64,231 (k15 row consumed).  New worklist
  head: s5 415104, key 1152921504640402465:0, legal 85, serving
  class 12264 (ladder rank 1, unknown_now 26 after adoption);
  second row s5 415105, key 1152921504606848033:8192, legal 88.
- Inputs: cache_rows 6,922 -> 6,923, verdicts 234/6,688 ->
  234/6,689, cache_rows_in_universe 1,078 -> 1,079,
  known_universe_indices 1,101 -> 1,102.

## Resume

Next Part = k15 415103 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k14_415102.py (kit commit
1c3ecf6e, maker sha bb0f930e), BASE 2aa66d04 (6,922/234/6,688),
increment = the k15 LOSS row
(s5verdict,1152921504623625249,0,5,2,2042919), G6
expected-merged-sha = 54aaa796... (this premeasure), expected
shape 6,923/234/6,689, hand-merge G6 with merge-audit x3 under
the inherited AMENDMENT plus the k10->k11 / k12->k13 / k13->k14
byte-exact calibration lineage.  Then the k15 adoption reaudit
(k14 reaudit kit 4d58ff6c template) with the flips/census values
pre-registered from this premeasure, INCLUDING the new owner
union [12264, 12279, 12280, 34055] and the rank-471 membership
swap 32191-out / 12279-in (re-measure at the adoption Part; never
inherited as text).  The standard 11x11 empty board, all 19
central-reply roots, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (12264 included) remain
UNKNOWN.
