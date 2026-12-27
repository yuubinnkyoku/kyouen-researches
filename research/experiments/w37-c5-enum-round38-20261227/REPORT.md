# c5-enum-round38 — task-182 anchored induced-C5 residual enumerator

Scratch-only under `scratch/c5-enum-round38`; no commits and no tracked edits.
Timebox overrun: final bounded run ended ~05:04 JST; report ~05:08.

## Result (bounded, not exhaustive)

* Clean-room W(3,7) reconstructed from the tracked quadratic-form builder
  `geom30.build()`; tracked Y0 hex
  `308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181`
  is a valid 100-line 2-cover (all 400 point loads exactly 2).
* Y0 contains **1488 distinct induced C5 vertex sets** (matches the O1 per-cover C5
  invariant); one was chosen by clean-room search.
* Chosen anchor cyclic order **(0, 7, 301, 58, 8)**, sorted `(0,7,8,58,301)`.
  All five consecutive pairs intersect; all nonconsecutive pairs are disjoint.
* Anchor edge-intersection points (saturated, already load 2):
  `[0, 103, 260, 8, 1]` (five distinct). Anchor contributes load 1 on 30 other
  points and load 0 on 365 points. Checked programmatically, not assumed.
* Residual model: 365 candidate lines (not anchor and avoiding all five saturated
  points), each passing through 8 positive-demand points. Demands are
  `d[p]=2-anchor_load[p]`: 30 points demand 1, 365 points demand 2, 760 total
  incidences -> exactly 95 residual lines. Y0's own 95 residual lines satisfy
  every demand (verified all loads exactly 2).
* Independent C++ propagation backtracker `enum_c5.cpp`: selected-candidate
  bitset state; sound saturated-point banning + forced availability propagation
  (one forcing action per round then full recomputation); branch on unsatisfied
  point minimizing number of `r_p`-subsets of available candidates, enumerate
  all those subsets. Parallelized over independent root branches.

### Runs

| run | threads | wall | nodes | models | complete | models inside known six |
|---|---:|---:|---:|---:|---|---|
| `test8.tsv` | 1 | 8.026 s | 163,841 | 1 | 0 | Y0 = O1 |
| `full16.tsv` | 16 | 200.003 s | 68,739,073 | 14 | 0 | 14/14 |

`full16` was stopped by its own 200 s limit (`complete=0`); it is **not** an
exhaustive enumeration and gives no count for the expected 6260 total. The
observed rate was ~344k aggregate nodes/s; only 14 models appeared in 68.7M
nodes, so naive propagation explores a very large dead tree. No attempt is made
to claim these 14 are a prefix by orbit or that the remainder is small.

### Positive hint/control and model verification

* `y0_residual_indices.txt` contains the 95 residual candidate indices of Y0;
  the enumerator loaded **hint pop=95**. Hint only orders candidate branches,
  it does not prune. First returned search model (`full16.tsv` id0, depth18)
  is exactly the tracked Y0 hex above. This is a genuine search solution and
  a positive consistency control; a separate all-variables-fixed solve was not
  run because the bounded search ended at the timebox.
* `verify_results.py` independently re-parsed all 14 TSV models from scratch:
  14 distinct, each exactly 100 bits, included all five anchor lines, had all
  400 point loads exactly 2, and anchor pattern induced C5. `verify_results.json`
  records details.
* Induced-C5 counts inside the 14 covers: `{1488:4, 1712:1, 1704:9}`, exactly
  the three known orbit-pair invariants O1/O2, O3/O5, O4/O6.
* Tracked `classify_walk.c` (compiled from round37 c4 experiment, read-only)
  with tracked transvections and labeled literal known10080 targets classified
  **all 14/14 into known six orbits** (`classify14.tsv`):
  O1:3, O2:1, O3:0, O4:5, O5:1, O6:4 (hits 2,531..41,682 steps). No miss and
  no outside-six candidate. Membership in known literal10080 itself was 0/14,
  known1428 0/14, c47 sample 0/14; they are nonliteral known-orbit covers.
* **Any outside model/spwalk miss: none.** No seventh-orbit witness.

## Files

`prep.py`, `stats.json`, `residual_input.txt`, `y0_residual_indices.txt`,
`enum_c5.cpp`, `enum_c5.exe`, `test8.tsv(.summary.txt)`, `full16.tsv`,
`full16.tsv.summary.txt`, `full16.log`, `models14_hex.txt`,
`verify_results.py`, `verify_results.json`, `classify_walk.exe` (copied/compiled
tracked source), `classify14.tsv`, `classify14.err`, this report.
