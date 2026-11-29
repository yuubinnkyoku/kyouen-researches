# n11 k19 415107 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k19 415107
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record 0efa02ca... (6,926 rows WIN 234 / LOSS
6,692, k18 415106 15M canonical adoption kit
n11-k18-415106-15m-adoption-20261129; reaudit kit
n11-k18-415106-15m-adoption-reaudit-20261129 with independent
verification log at commit `3df5a9f2`; k19 415107 15M reescalation
declaration `a3c53165`, kit `c7329b1a`, completion log `0939fb5d`,
independent verification log commit `05d1f800`; third_impl.js
canonical `08ea958f`).  Bookkeeping only; NO verdict consumed;
11x11 UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE 0efa02ca... plus the single
  published k19 415107 15M LOSS row
  (s5verdict,1152921504606848033,4,5,2,2543598) inserted at its
  (lo,hi)-sorted position (between (1152921504606848000,
  637534208) and (1152921504606848033, 128)): 6,927 rows WIN 234 /
  LOSS 6,693, sha256
  eb147098cd7a18a06889d630119e2caa4be5c565bd444db406728853a7f2d966.
- Calibration (all verified live on this host BEFORE this log):
  the SAME procedure applied to the published k15 head of record
  54aaa796... (6,924 rows) plus the published k16 increment row
  reproduces the published k16 head of record a0aeb868...
  byte-identically; the k16 head plus the published k17 increment
  row reproduces the published k17 head of record 5d4106a5...
  byte-identically; AND the k17 head plus the published k18
  increment row reproduces the published k18 head of record
  0efa02ca... byte-identically (THREE consecutive chain steps,
  extending the k18 premeasure's lineage by one).  The adoption
  Part MUST still run the G6 expected-merged-sha gate against
  this premeasure value under the inherited hand-merge AMENDMENT
  (the pinned merger s5_union_merge.py 90711961 is NOT republished
  in main).

## Census side (published k18 reaudit refresh template, 3-region clone)

- Standing anchor: the published k18 adoption reaudit refresh
  (refresh-adoption-k18-415106.py, sha 0fbaafaf, kit
  n11-k18-415106-15m-adoption-reaudit-20261129) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE 0efa02ca) reproduced the published reaudit outputs
  byte-identically: summary 88973b47, closure a5403db7, per-root
  882be809, worklist e15f6114.  The BASE side of this premeasure
  IS that published k18 head-of-record refresh.
- SCEN refresh (refresh-premeasure-k19-415107.py, sha256
  ede10c1dde84f4ea3c3f6be0f23637ce0ef284d736c3ddaf990521ea083203e8,
  3-region byte clone of the published k18 premeasure refresh
  91941b60: docstring / CACHE path / CACHE sha eb147098...,
  published in this premeasure kit; every computation byte
  identical) run THREE times, all outputs byte-identical: summary
  4a1052ba, closure d7ca2904, per-root 66c87df4, worklist
  afa452d2 (3713120 B, unpublished here per size policy).

## Measured k19 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 with ZERO membership churn and
  exactly ONE cell churn** (fourth consecutive completely-quiet
  ladder after k16/k17/k18): the ONLY changed ladder cell is the
  serving class 12264 (rank 1) unknown_now 23 -> 22 via its OWN
  row.
- Graph-level owner union of s5 415107 (MEASURED from the frozen
  graph, method calibrated: it reproduces the published k16 union
  [12264, 12281, 12282, 30660] for s5 415104 exactly (cost-frame
  sizes 52/106/104/112) AND the published k18 union [12264, 12324,
  12333, 24629] for s5 415106 exactly (52/106/112/106)):
  **[12264, 12303, 12328, 28007]** with full s4_cost-frame sizes
  52/108/111/106; only 12264 sits inside the current 796-row
  closure ladder.  The three off-ladder co-owners 12303, 12328,
  28007 each drop EXACTLY ONE unknown child via the k19 row in the
  full s4_cost frame (108 -> 107, 111 -> 110, 106 -> 105,
  machine-extracted), all off-ladder and none crossing a ladder
  tie, hence the single-cell churn above.  The k18 co-owners 12324
  / 12333 / 24629 are untouched by the k19 row.  DUAL-FRAME
  DISCLOSURE (inherited from the k17/k18 reaudits): these are full
  s4_cost-frame counts; the direct-superset frame may differ and
  MUST be re-measured by the dual-frame reaudit measurer at the
  adoption Part (k18 precedent: 12324/12333 direct frames 66->66
  and 78->78 invariant while the cost frames dropped).
- update8: resolved_count 312 -> 313, the k19 row's s5 index
  415107 inserted among the resolved baseline (machine-extracted
  delta: {415107}); remaining_now 31,321 unchanged; win-hit groups
  40 unchanged; groups_free_now 131 unchanged.
- **Joint greedy 43,163 -> 43,163 UNCHANGED (the FOURTH
  consecutive zero-change joint-greedy step of the chain after
  k16/k17/k18)**; unique_groups 2,115 unchanged; per-root reroute
  root 5 only, 2,855 -> 2,854 (the only per-root greedy change);
  group_best_options_nonfree 2,076 unchanged.  Recorded as a
  MEASUREMENT of the joint-greedy mechanism at this head, not an
  interpretation.
- Worklist 64,228 -> 64,227 (k19 row consumed).  New worklist
  head: s5 415108, key 1152921513196782625:0, legal 87, serving
  class 12264 (ladder rank 1, class unknown_now 22 after
  adoption); second row s5 415109, key 1152921538966586401:0,
  legal 85; third row s5 415110, key 1152921573326324769:0,
  legal 76.
- Inputs: cache_rows 6,926 -> 6,927, verdicts 234/6,692 ->
  234/6,693, cache_rows_in_universe 1,082 -> 1,083,
  known_universe_indices 1,105 -> 1,106.

## Resume

Next Part = k19 415107 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k18_415106.py (published in
the k18 adoption kit), BASE 0efa02ca (6,926/234/6,692), increment =
the k19 LOSS row
(s5verdict,1152921504606848033,4,5,2,2543598), G6
expected-merged-sha = eb147098... (this premeasure), expected
shape 6,927/234/6,693, hand-merge G6 with merge-audit x3 under the
inherited AMENDMENT plus the k16->k17 / k17->k18 / (k15->k16)
byte-exact calibration lineage.  Then the k19 adoption reaudit
(k18 reaudit kit template, refresh-adoption script 2-region
clone) with the flips/census values pre-registered from this
premeasure, INCLUDING the new owner union [12264, 12303, 12328,
28007] and the single-cell ladder churn with the rank-1 cell
23 -> 22 (re-measure at the adoption Part; never inherited as
text) and the dual-frame (full s4_cost vs direct-superset) owner
arithmetic disclosed per the k17/k18 reaudit precedent.  Fetch
latest main before starting (hourly parallel sessions; the k19
reescalation owner session may take the adoption Part - if a
parallel adoption declaration exists, fall back to independent
verification).  The standard 11x11 empty board, all 19
central-reply roots, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (12264 included) remain
UNKNOWN.  This lane runs without access to the user's computer
(scheduled task); publication is via the GitHub API only.
