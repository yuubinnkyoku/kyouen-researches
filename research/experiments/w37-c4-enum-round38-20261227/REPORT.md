# Round38 anchored-C4 completion enumeration — task-181 (honest bounded result)

Status: **INCOMPLETE / partial exact enumeration only.** No outside-orbit completion was
found among emitted models, but the exhaustive enumeration did not finish inside the
55-minute timebox. No commits, no tracked edits; all artifacts are new under
`scratch/c4-enum-round38/`.

## 1. Artifacts

- `enum_c4.cpp`, `enum_input.txt`, `anchor_stats.json`, `y0_cand_indices.txt`,
  `targets10080_labeled.txt`, `classify_walk.c`: verbatim copies of tracked
  `research/experiments/w37-c4-anchor-round37-20261227/` inputs.
- `enum_c4.exe` (`g++ -O3 -march=native -fopenmp -std=c++17`).
- `base_out.tsv`: all emitted solutions from the baseline run (`index<TAB>100-hex mask<TAB>depth`).
- `base_progress.log`, `base_stderr.log`: enumerator diagnostics.
- `validate_base.py` / `validate_base.json`, `base_covers.hex`: independent Python validation.
- `classify_walk.exe`, `classify_base.tsv`, `classify_stderr.log`: positive PSp orbit classification.
- `summarize_partial.py` / `summary_partial.json`: consolidated machine-readable summary.

## 2. Algorithm audit (tracked `enum_c4.cpp`)

Encoding: anchor induced C4 is `[0,7,329,16]` (Y0 anchor), with four saturated points
`[0,2,104,360]`; 372 residual candidate lines avoid those saturated points; residual point
demands are `d[p]=0` on 4 saturated points, `d[p]=1` on 24 other anchor-line points, and
`d[p]=2` on the remaining 372 points (`sum d=768=96*8`).
State is `sel` over 372 candidates. `propagate` computes remaining demand `r_p`; any point
with `r_p==0` forbids all candidates through it; any unsatisfied point with
`available==r_p` forces all available candidates. `findPivot` chooses an unsatisfied point
minimising `C(avail,r_p)` and branches over all `r_p`-subsets of available candidates.
`emit` adds anchor lines and checks popcount 100.

Review conclusion: **sound and complete modulo the correctness of the input model**:
- Saturated-point exclusion is necessary (additional line would make load >2).
- Available count < r_p is a valid contradiction; available==r_p forces all available.
- Every completion must choose exactly r_p of the available candidates through pivot p, and
  all r_p-subsets are explored, so branches partition the solution set.
- `d[p]==0` points are the four saturated anchor-intersection points; the input candidate
  list excludes all lines through them, so skipping them in `propagate`/`findPivot` is valid.
- Hex output builds 100 hex digits from bit399 down to bit0, matching Python `f'{m:0100x}'`.
- Threading is over the 7 root branches (point1, rem1, avail7); branches are disjoint.
  Shared output/counters are under `omp critical`; per-node `nNodes` and reporter's `nSols`
  reads are racy logging only and do not affect the enumerated set. No algorithmic pruning
  bug was found. Input header/C4/candidates/demands should be independently re-derived from
  tracked geometry as a further check (not completed here).

## 3. Run measurement (baseline, 16 threads)

- Command: `enum_c4.exe enum_input.txt base_out.tsv 16 y0_cand_indices.txt`.
- Started 2026-12-28 04:12:09 JST; stopped 2026-12-28 04:54:01 JST (2512 s = 41.9 min).
- Progress at stop: **520,560,653 nodes, 118 solutions** (final logged progress 520,560,653
  nodes; `base_out.tsv` has 118 complete flushed records).
- Aggregate rate ~207k nodes/s (~12-13k nodes/s per active root-branch thread).
  Only 7 root branches exist, so the OpenMP loop used only 7 of 16 threads (observed CPU
  time ~10590 s over ~1700 s at the 04:40 sample, ~6.2 cores).
- First solution = Y0 at **depth 19, nodes 207** (reproduces tracked round37 result).
- All 7 root residual branches (first residual line through point1 = 8..14) produced
  solutions: counts `{8:15, 9:7, 10:25, 11:12, 12:14, 13:20, 14:25}`.
- Expected total if all completions lie in known six orbits: **37,296**
  (O1/O2 3,708 each; O3/O5 2,628 each; O4/O6 12,312 each).
  Partial coverage: **118 / 37,296 = 0.316%** after 41.9 min.
- Empirical yield ~4.4M nodes per emitted solution; naive extrapolation to 37,296
  solutions is ~1.6e11 nodes, far beyond the timebox. The search is not a usable complete
  path without major algorithmic/symmetry changes.

## 4. Independent validation of every emitted model

`validate_base.py` reads `anchor_stats.json` lines/grammar independently:
for all **118/118** emitted records:
- 100 distinct lines (popcount 100, 100 hex digits);
- every one of 400 points has load exactly 2;
- all four anchor lines `[0,7,329,16]` are contained;
- anchor induced: 4-cycle edges present, both diagonals absent, each anchor vertex has
  exactly two neighbours inside anchor (no chords);
- sequential indices 0..117; zero invalid records; **zero duplicate masks**;
- Y0 is solution index 0 (overlap with Y0 =100); overlapY0 range 24..100.

## 5. Positive PSp orbit classification

`classify_walk.exe` (tracked `classify_walk.c`) performs random walks in the tracked 2400
symplectic transvection permutations against all 10,080 literal known covers labelled by
their exhaustive round36 PSp orbit O1..O6. A hit at step s proves positive membership
(the walk product is invertible). Parameters: `max_steps=3,000,000`, seed `20261228`,
16 threads, wall 0.765 s.
- **118/118 hit a known literal target; max hit step 70,089** (so all memberships are
  positively certified, not bounded misses).
- Label counts: **O1=15, O2=13, O3=10, O4=41, O5=5, O6=34**.
- **Outside-orbit candidates: 0. Spwalk misses: 0.**
- Cross-tab by root branch (first residual line through point1) is in `summary_partial.json`;
  every emitted solution is a known-six-orbit completion.

## 6. Honest limits and next steps

- This is **not** an exhaustive count and does **not** prove that all anchored-C4
  completions lie in the six known orbits. It only certifies that the 118 solutions found
  before the stop are valid, distinct, and positively in known six orbits; no seventh-orbit
  candidate appeared among them.
- Remaining ~37,178 expected completions are unenumerated. No claim about their existence
  outside the six orbits, nor about an overall exact total, is made.
- Why naive run fails: weak local pivoting plus only 7 root threads; millions of nodes per
  solution. Useful next optimizations (not finished here): (a) exploit the anchor-C4
  stabilizer of order 144 (known PSp orbit size 138,297,600/960,400) via canonical
  augmentation/symmetry breaking or root-branch orbit reduction; (b) binary include/exclude
  branching on candidate lines with explicit forbidden-set propagation and stronger
  exact-cover pruning (forced pairs/Hall/row dominance) instead of r_p-subset enumeration;
  (c) alternative pivoing/scoring and randomised variable-order piloting; (d) parallelise
  below the root so all 16 logical CPUs are used; (e) investigate structure/decomposition
  of anchored completions rather than raw DFS. Any resume must preserve soundness of the
  enumeration and classify every emitted mask as above.
