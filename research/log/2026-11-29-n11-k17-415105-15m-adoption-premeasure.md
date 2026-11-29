# n11 k17 415105 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k17 415105
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record a0aeb868... (6,924 rows WIN 234 / LOSS
6,690, k16 415104 15M canonical adoption, reaudit kit
n11-k16-415104-15m-adoption-reaudit-20261129; k17 415105 15M
reescalation declaration 98663118, kit a86f6c64, completion log
8d3cea4a, third_impl.js corroboration 08ea958f, gate host sha
63bc69a4).  Bookkeeping only; NO verdict consumed; 11x11
UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE a0aeb868... plus the single
  published k17 415105 15M LOSS row
  (s5verdict,1152921504606848033,8192,5,2,3052694) inserted at its
  (lo,hi)-sorted position: 6,925 rows WIN 234 / LOSS 6,691,
  sha256 5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509.
- Calibration (all verified live on this host BEFORE this log):
  the SAME procedure applied to the published k13 head of record
  a53b5863... (6,921 rows) plus the published k14 increment row
  reproduces the published k14 head of record 2aa66d04...
  byte-identically; the k14 head plus the published k15 increment
  row reproduces the published k15 head of record 54aaa796...
  byte-identically; AND the k15 head plus the published k16
  increment row reproduces the published k16 head of record
  a0aeb868... byte-identically (THREE consecutive chain steps,
  extending the k16 premeasure's two-step lineage by one).  The
  adoption Part MUST still run the G6 expected-merged-sha gate
  against this premeasure value under the inherited hand-merge
  AMENDMENT (the pinned merger s5_union_merge.py 90711961 is NOT
  republished in main).

## Census side (published k16 reaudit refresh template, 3-region clone)

- Standing anchor: the published k16 adoption reaudit refresh
  (refresh-adoption-k16-415104.py, sha c7ce71d3, kit
  n11-k16-415104-15m-adoption-reaudit-20261129) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE a0aeb868) reproduced the published reaudit outputs
  byte-identically: summary 2808548c, closure 1817ab5a, per-root
  df75f1df, worklist c4d91103.  The BASE side of this premeasure
  IS that published k16 head-of-record refresh.
- SCEN refresh (refresh-premeasure-k17-415105.py, 3-region byte
  clone of the published k16 premeasure refresh 8534f6a4:
  docstring / CACHE path / CACHE sha 5d4106a5..., published in
  this premeasure kit; every computation byte identical) run THREE
  times, all outputs byte-identical: summary 21a08eb0, closure
  784af18a, per-root 58e86cc4, worklist d1a5c7b3 (3,7xx,xxx B,
  unpublished here per size policy).

## Measured k17 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 with ZERO membership churn and
  exactly ONE cell churn** (second consecutive completely-quiet
  ladder after k16): the ONLY changed ladder cell is the serving
  class 12264 (rank 1) unknown_now 25 -> 24 via its OWN row.
- Graph-level owner union of s5 415105 (MEASURED from the frozen
  graph, method calibrated: it reproduces the published k16 union
  [12264, 12281, 12282, 30660] for s5 415104 exactly, including
  the cost-frame drops 106->105 / 104->103 / 112->111):
  **[12264, 12304, 12337, 33514]**; only 12264 sits inside the
  current 796-row closure ladder.  The three off-ladder co-owners
  12304, 12337, 33514 each drop EXACTLY ONE unknown child via the
  k17 row (cost-frame AND direct-superset counts coincide for
  these classes: 106 -> 105, 112 -> 111, 109 -> 108,
  machine-extracted BASE/SCEN), all off-ladder and none crossing
  a ladder tie, hence the single-cell churn above.  The k16
  co-owners 12281 / 12282 / 30660 are untouched by the k17 row.
- update8: resolved_count 310 -> 311, the k17 row's s5 index
  415105 inserted among the resolved baseline requirement
  (machine-extracted: {415105}); remaining_now 31,321 unchanged;
  win-hit groups 40 unchanged; groups_free_now 131 unchanged.
- **Joint greedy 43,163 -> 43,163 UNCHANGED (the SECOND
  consecutive zero-change joint-greedy step of the chain after
  k16)**; unique_groups 2,115 unchanged; per-root reroute root 5
  only, 2,857 -> 2,856 (the only per-root greedy change);
  group_best_options_nonfree 2,076 unchanged.  Recorded as a
  MEASUREMENT of the joint-greedy mechanism at this head, not an
  interpretation.
- Worklist 64,230 -> 64,229 (k17 row consumed).  New worklist
  head: s5 415106, key 1152921504606848033:268435456, legal 88,
  serving class 12264 (ladder rank 1, class unknown_now 24 after
  adoption); second row s5 415107, key 1152921504606848033:4,
  legal 87; third row s5 415108, key 1152921513196782625:0,
  legal 87.
- Inputs: cache_rows 6,924 -> 6,925, verdicts 234/6,690 ->
  234/6,691, cache_rows_in_universe 1,080 -> 1,081,
  known_universe_indices 1,103 -> 1,104.

## Resume

Next Part = k17 415105 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k16_415104.py (b4dd0c30),
BASE a0aeb868 (6,924/234/6,690), increment = the k17 LOSS row
(s5verdict,1152921504606848033,8192,5,2,3052694), G6
expected-merged-sha = 5d4106a5... (this premeasure), expected
shape 6,925/234/6,691, hand-merge G6 with merge-audit x3 under
the inherited AMENDMENT plus the k13->k14 / k14->k15 / k15->k16
byte-exact calibration lineage.  Then the k17 adoption reaudit
(k16 reaudit kit template, refresh-adoption script 2-region
clone) with the flips/census values pre-registered from this
premeasure, INCLUDING the new owner union [12264, 12304, 12337,
33514] and the single-cell ladder churn with the rank-1 cell
25 -> 24 (re-measure at the adoption Part; never inherited as
text).  The standard 11x11 empty board, all 19 central-reply
roots, the two-stone root {60,27}, the third-move pair
{100,108} and every closure class (12264 included) remain
UNKNOWN.
