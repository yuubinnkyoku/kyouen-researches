# n11 k18 415106 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k18 415106
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record 5d4106a5... (6,925 rows WIN 234 / LOSS
6,691, k17 415105 15M canonical adoption, reaudit kit
n11-k17-415105-15m-adoption-reaudit-20261129; k18 415106 15M
reescalation declaration 0dfd47f9, kit 238e3664, completion log
40483b16, third_impl.js corroboration 08ea958f, gate host sha
facd5eb8).  Bookkeeping only; NO verdict consumed; 11x11
UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE 5d4106a5... plus the single
  published k18 415106 15M LOSS row
  (s5verdict,1152921504606848033,268435456,5,2,2794769) inserted
  at its (lo,hi)-sorted position (between
  1152921504606848033:134217728 and
  1152921504606848033:536870912): 6,926 rows WIN 234 / LOSS
  6,692, sha256
  0efa02cab39d27101043291692bed265d22fdf5fecacd4fb999cc017ebfc2d56.
- Calibration (all verified live on this host BEFORE this log):
  the SAME procedure applied to the published k14 head of record
  2aa66d04... (6,922 rows) plus the published k15 increment row
  reproduces the published k15 head of record 54aaa796...
  byte-identically; the k15 head plus the published k16 increment
  row reproduces the published k16 head of record a0aeb868...
  byte-identically; AND the k16 head plus the published k17
  increment row reproduces the published k17 head of record
  5d4106a5... byte-identically (THREE consecutive chain steps,
  extending the k17 premeasure's lineage by one).  The adoption
  Part MUST still run the G6 expected-merged-sha gate against
  this premeasure value under the inherited hand-merge AMENDMENT
  (the pinned merger s5_union_merge.py 90711961 is NOT republished
  in main).

## Census side (published k17 reaudit refresh template, 3-region clone)

- Standing anchor: the published k17 adoption reaudit refresh
  (refresh-adoption-k17-415105.py, sha 57229000, kit
  n11-k17-415105-15m-adoption-reaudit-20261129) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE 5d4106a5) reproduced the published reaudit outputs
  byte-identically: summary bb7597da, closure 784af18a, per-root
  58e86cc4, worklist d1a5c7b3.  The BASE side of this premeasure
  IS that published k17 head-of-record refresh.
- SCEN refresh (refresh-premeasure-k18-415106.py, 3-region byte
  clone of the published k17 premeasure refresh a13eee20:
  docstring / CACHE path / CACHE sha 0efa02ca..., published in
  this premeasure kit; every computation byte identical) run
  THREE times, all outputs byte-identical: summary a5e0f27a,
  closure a5403db7, per-root 882be809, worklist e15f6114
  (3,713,173 B, unpublished here per size policy).

## Measured k18 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 with ZERO membership churn and
  exactly ONE cell churn** (third consecutive completely-quiet
  ladder after k16/k17): the ONLY changed ladder cell is the
  serving class 12264 (rank 1) unknown_now 24 -> 23 via its OWN
  row.
- Graph-level owner union of s5 415106 (MEASURED from the frozen
  graph, method calibrated: it reproduces the published k16
  union [12264, 12281, 12282, 30660] for s5 415104 exactly,
  including the cost-frame sizes 52/106/104/112):
  **[12264, 12324, 12333, 24629]**; only 12264 sits inside the
  current 796-row closure ladder.  The three off-ladder co-owners
  12324, 12333, 24629 each drop EXACTLY ONE unknown child via the
  k18 row in the full s4_cost frame (106 -> 105, 112 -> 111,
  106 -> 105, machine-extracted), all off-ladder and none
  crossing a ladder tie, hence the single-cell churn above.  The
  k17 co-owners 12304 / 12337 / 33514 are untouched by the k18
  row.  DUAL-FRAME DISCLOSURE (inherited from the k17 reaudit):
  these are full s4_cost-frame counts; the direct-superset frame
  may differ and MUST be re-measured by the dual-frame reaudit
  measurer at the adoption Part (k17 precedent: 12304's
  direct-superset frame was 58 -> 58 invariant while its
  full-cost frame dropped 106 -> 105).
- update8: resolved_count 311 -> 312, the k18 row's s5 index
  415106 inserted among the resolved baseline requirement
  (machine-extracted delta: {415106}); remaining_now 31,321
  unchanged; win-hit groups 40 unchanged; groups_free_now 131
  unchanged.
- **Joint greedy 43,163 -> 43,163 UNCHANGED (the THIRD
  consecutive zero-change joint-greedy step of the chain after
  k16/k17)**; unique_groups 2,115 unchanged; per-root reroute
  root 5 only, 2,856 -> 2,855 (the only per-root greedy change);
  group_best_options_nonfree 2,076 unchanged.  Recorded as a
  MEASUREMENT of the joint-greedy mechanism at this head, not an
  interpretation.
- Worklist 64,229 -> 64,228 (k18 row consumed).  New worklist
  head: s5 415107, key 1152921504606848033:4, legal 87, serving
  class 12264 (ladder rank 1, class unknown_now 23 after
  adoption); second row s5 415108, key 1152921513196782625:0,
  legal 87; third row s5 415109, key 1152921538966586401:0,
  legal 85.
- Inputs: cache_rows 6,925 -> 6,926, verdicts 234/6,691 ->
  234/6,692, cache_rows_in_universe 1,081 -> 1,082,
  known_universe_indices 1,104 -> 1,105.

## Resume

Next Part = k18 415106 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k17_415105.py (408c3778,
adapted lineage 3075c705), BASE 5d4106a5 (6,925/234/6,691),
increment = the k18 LOSS row
(s5verdict,1152921504606848033,268435456,5,2,2794769), G6
expected-merged-sha = 0efa02ca... (this premeasure), expected
shape 6,926/234/6,692, hand-merge G6 with merge-audit x3 under
the inherited AMENDMENT plus the k14->k15 / k15->k16 / k16->k17
byte-exact calibration lineage.  Then the k18 adoption reaudit
(k17 reaudit kit template, refresh-adoption script 2-region
clone) with the flips/census values pre-registered from this
premeasure, INCLUDING the new owner union [12264, 12324, 12333,
24629] and the single-cell ladder churn with the rank-1 cell
24 -> 23 (re-measure at the adoption Part; never inherited as
text) and the dual-frame (full s4_cost vs direct-superset)
owner arithmetic disclosed per the k17 reaudit precedent.  The
standard 11x11 empty board, all 19 central-reply roots, the
two-stone root {60,27}, the third-move pair {100,108} and every
closure class (12264 included) remain UNKNOWN.
