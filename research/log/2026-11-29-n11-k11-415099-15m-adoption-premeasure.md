# n11 k11 415099 15M LOSS-row canonical adoption premeasure (2026-11-29)

Scratch premeasure by the long-term lane for the LATER k11 415099
15M canonical LOSS-row adoption Part.  Measured fresh at the
current head of record 4dced109... (6,918 rows WIN 234 / LOSS 6,684,
k10 415098 15M canonical adoption kit 57b1a7fa, reaudit kit
fef94632, completion log a166d087).  Bookkeeping only; NO verdict
consumed; 11x11 UNKNOWN.

## Cache side (hand-merge, calibrated byte-exact)

- The candidate SCEN cache = BASE 4dced109... plus the single
  published k11 415099 15M LOSS row
  (s5verdict,1152921504606856225,0,5,2,3288564) inserted at its
  (lo,hi)-sorted position (between 1152921504606855460:0 and
  1152921504606863652:0): 6,919 rows WIN 234 / LOSS 6,685, sha256
  dd36b1dff81429c02659b29866e850e026e18edd99eb937e1c30a2d6408cfeba.
- Calibration: the SAME procedure applied to the published k09 head
  f532e6ed... (6,917 rows) plus the published k10 increment row
  reproduces the published k10 merged cache byte-identically
  (sha256 4dced109... verified).  The adoption Part MUST still run
  the pinned merger s5_union_merge.py (90711961) with the G6
  expected-merged-sha gate against this premeasure value.

## Census side (published k10 reaudit refresh template, 3-region clone)

- Standing anchor: the published k10 reaudit refresh
  (refresh-adoption-k10-415098.py, kit fef94632) re-run on this
  host against the published pins (graph 54f9c364, update8
  b658290a, Board 954d3a10, policy 78655e94, quarantine 81d23160,
  CACHE 4dced109) reproduces all four published outputs
  byte-identically (summary d8b4c688, closure 09ded2c5, per-root
  a8f0397e, worklist bb8d274c).
- SCEN refresh (refresh-premeasure-k11-415099.py, 3-region byte
  clone: docstring / CACHE path / CACHE sha dd36b1df..., published
  in this premeasure kit; every computation byte identical) run
  THREE times, all outputs byte-identical:
  summary 63da3e9e, closure a8f0b238, per-root cc61435f, worklist
  7d4a2333 (3,713,585 B, unpublished here per size policy).

## Measured k11 adoption effects (BASE -> SCEN, machine-extracted)

- **ZERO class-status flips**: census 34,334 / 186 / 39 / 390
  identical on both sides (LOSS row, no owner-class exclusion).
- **Closure ladder 796 -> 796 STAY with ZERO rank churn; the only
  changed ladder cell is the serving class 12264 (rank 1)
  unknown_now 31 -> 30 via its OWN row.**  (Third consecutive
  no-movement adoption of the chain: k09, k10, k11.)
- update8: resolved_count 304 -> 305, the k11 row's s5 index 415099
  inserted at index 120 (between 415098 and 423887), inside the
  baseline requirement; remaining_now 31,321 unchanged.
- Joint greedy 43,173 -> 43,172 (exactly 1 reroute: root 5 only,
  2,863 -> 2,862).  group_best_options_nonfree 2,076 unchanged.
- Win-hit groups 40 unchanged (LOSS row, no win-hit).
- Worklist 64,236 -> 64,235 (k11 row consumed).  New worklist
  head: s5 415100, key 1152921504606852129:0, legal 78, serving
  class 12264 (ladder rank 1, unknown_now 30 after adoption);
  second row s5 415101, key 1152921504611042337:0, legal 87.
- Inputs: cache_rows 6,918 -> 6,919, verdicts 234/6,684 ->
  234/6,685, cache_rows_in_universe 1,074 -> 1,075.

## Resume

Next Part = k11 415099 15M canonical LOSS-row adoption (single
owner): maker template make_adoption_k10_415098.py, BASE 4dced109
(6,918/234/6,684), increment = the k11 LOSS row, G6
expected-merged-sha = dd36b1df... (this premeasure), expected
shape 6,919/234/6,685.  Then the k11 adoption reaudit (k10 reaudit
kit fef94632 template) with the flips/census values pre-registered
from this premeasure.  The graph-level owner union of s5 415099
(co-owner classes off the ladder) must be recomputed at the
adoption Part.  The standard 11x11 empty board, all 19
central-reply roots, the two-stone root {60,27}, the third-move
pair {100,108} and every closure class (12264 and 34269 included)
remain UNKNOWN.
