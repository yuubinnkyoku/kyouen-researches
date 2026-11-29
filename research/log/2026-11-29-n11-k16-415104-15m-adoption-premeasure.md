# n11 k16 415104 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k16 415104
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record 54aaa796... (6,923 rows WIN 234 / LOSS
6,689, k15 415103 15M canonical adoption, reaudit kit
n11-k15-415103-15m-adoption-reaudit-20261129; k16 415104 15M
reescalation declaration sha256 0091970d, kit 200dca81, completion
log sha256 ab968ec1, third_impl.js corroboration 08ea958f, gate
host sha 78d56d0f).  Bookkeeping only; NO verdict consumed; 11x11
UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE 54aaa796... plus the single
  published k16 415104 15M LOSS row
  (s5verdict,1152921504640402465,0,5,2,3816042) inserted at its
  (lo,hi)-sorted position: 6,924 rows WIN 234 / LOSS 6,690,
  sha256 a0aeb868bc69809095ea4c66843fe9c6b1b4b42c906b72a015bda4b9e5fecca4.
- Calibration (both verified live on this host BEFORE this
  log): the SAME procedure applied to the published k13 head of
  record a53b5863... (6,921 rows) plus the published k14 increment
  row reproduces the published k14 head of record 2aa66d04...
  byte-identically, and the published k14 head 2aa66d04... (6,922
  rows) plus the published k15 increment row reproduces the
  published k15 head of record 54aaa796... byte-identically.  The
  adoption Part MUST still run the G6 expected-merged-sha gate
  against this premeasure value under the inherited hand-merge
  AMENDMENT (the pinned merger s5_union_merge.py 90711961 is NOT
  republished in main).

## Census side (published k15 reaudit refresh template, 3-region clone)

- Standing anchor: the published k15 adoption reaudit refresh
  (refresh-adoption-k15-415103.py, sha 37e164e1, kit
  n11-k15-415103-15m-adoption-reaudit-20261129) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE 54aaa796) reproduced the published reaudit outputs
  byte-identically: closure d64b8b1a, per-root b1f34723, worklist
  403bbc82, summary 039f62ad.  The BASE side of this premeasure
  IS that published k15 head-of-record refresh.
- SCEN refresh (refresh-premeasure-k16-415104.py, 3-region byte
  clone of the published k15 premeasure refresh 1c1644e7:
  docstring / CACHE path / CACHE sha a0aeb868..., published in
  this premeasure kit; every computation byte identical) run THREE
  times, all outputs byte-identical: summary a0a16771, closure
  1817ab5a, per-root df75f1df, worklist c4d91103 (3,713,290 B,
  unpublished here per size policy).

## Measured k16 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 with ZERO membership churn and ZERO
  rank churn** (unlike the k15 premeasure, which had the rank-471
  membership swap): the ONLY changed ladder cell is the serving
  class 12264 (rank 1) unknown_now 26 -> 25 via its OWN row.
- Graph-level owner union of s5 415104 (MEASURED from the frozen
  graph, method calibrated: it reproduces the published k15
  union [12264, 12279, 12280, 34055] for s5 415103 exactly):
  **[12264, 12281, 12282, 30660]**; only 12264 sits inside the
  current 796-row closure ladder.  The three off-ladder co-owners
  12281, 12282, 30660 each drop EXACTLY ONE unknown child via the
  k16 row (raw superset-child unknown counts 35 -> 34, 54 -> 53,
  66 -> 65, machine-extracted BASE/SCEN), all off-ladder and none
  crossing a ladder tie, hence the zero churn above.  The k15
  co-owners 12279 / 12280 / 34055 are untouched by the k16 row
  (31 / 53 / 62 on both sides).
- update8: resolved_count 309 -> 310, the k16 row's s5 index
  415104 inserted at resolved index 125 (between 415103 and
  423887); remaining_now 31,321 unchanged; win-hit groups 40
  unchanged; groups_free_now 131 unchanged.
- **Joint greedy 43,163 -> 43,163 UNCHANGED (the FIRST
  zero-change joint-greedy step of the chain; k09-k14 were -1
  each, k15 was -6)**; unique_groups 2,115 unchanged; per-root
  reroute root 5 only, 2,858 -> 2,857 (the only per-root greedy
  change); group_best_options_nonfree 2,076 unchanged.  Recorded
  as a MEASUREMENT of the joint-greedy mechanism at this head,
  not an interpretation.
- Worklist 64,231 -> 64,230 (k16 row consumed).  New worklist
  head: s5 415105, key 1152921504606848033:8192, legal 88, serving
  class 12264 (ladder rank 1, unknown_now 25 after adoption);
  second row s5 415106, key 1152921504606848033:268435456, legal
  88; third row s5 415107, key 1152921504606848033:4, legal 87.
- Inputs: cache_rows 6,923 -> 6,924, verdicts 234/6,689 ->
  234/6,690, cache_rows_in_universe 1,079 -> 1,080,
  known_universe_indices 1,102 -> 1,103.

## Resume

Next Part = k16 415104 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k15_415103.py, BASE 54aaa796
(6,923/234/6,689), increment = the k16 LOSS row
(s5verdict,1152921504640402465,0,5,2,3816042), G6
expected-merged-sha = a0aeb868... (this premeasure), expected
shape 6,924/234/6,690, hand-merge G6 with merge-audit x3 under
the inherited AMENDMENT plus the k13->k14 / k14->k15 byte-exact
calibration lineage.  DISCLOSED maker adaptation: the k16
scratch pair raw p2 sha 38029b31 differs from p1 63b0b011 (the
k15 pair was byte-identical), so the G2c-style pair check MUST
verify node/expansion fields rather than raw byte equality
(legitimate adaptation, no weakening of the verdict gate).
Then the k16 adoption reaudit (k15 reaudit kit template,
refresh-adoption script 2-region clone) with the flips/census
values pre-registered from this premeasure, INCLUDING the new
owner union [12264, 12281, 12282, 30660] and the ZERO ladder
churn with the single rank-1 cell 26 -> 25 (re-measure at the
adoption Part; never inherited as text).  The standard 11x11
empty board, all 19 central-reply roots, the two-stone root
{60,27}, the third-move pair {100,108} and every closure class
(12264 included) remain UNKNOWN.
