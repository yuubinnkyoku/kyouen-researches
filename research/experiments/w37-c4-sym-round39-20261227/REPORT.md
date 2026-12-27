# Round39 anchored-C4 symmetry acceleration — task-187 (honest bounded status)

Status: **INCOMPLETE / bounded.** No exhaustive count, no outside-orbit witness, and no
freeness/completeness claim. The decisive new artifact is an explicit, verified
stabilizer `H = Stab_{PSp(4,7)}(anchor C4)` of order 144 as permutations of points,
all 400 lines and all 372 residual candidate lines, plus an exact H-orbit analysis of
the 118 baseline solutions and several accelerated solver prototypes with measured
bounded behaviour. All files are new under `scratch/c4-sym-round39/`; no commits or
tracked edits.

## 1. Explicit stabilizer H (order 144)

Inputs copied verbatim from tracked experiments:
`generators_5x400.u16` (five PSp(4,7) line-permutation generators, verified bijections),
`anchor_stats.json`, `enum_input.txt` (anchor `[0,7,329,16]`, 372 candidates, demands
`{0:4,1:24,2:372}`), `base_out.tsv` (118 baseline solutions).

`derive_H.cpp`:
1. BFS on the sorted anchor 4-tuple under the five generators visits exactly
   **960,400** distinct states, matching the tracked anchor-orbit size. This proves the
   setwise stabilizer has index 960,400 in PSp(4,7); with |PSp(4,7)|=138,297,600 its
   order is **144**.
2. Parent pointers reconstruct a group word `w_T` mapping the root anchor to each state
   `T`. For random states `T` and generators `s`, the Schreier element
   `h = w_{T*s}^{-1} o s o w_T` fixes the root anchor. Each sampled `h` was checked to be
   a permutation and to setwise stabilize the anchor.
3. Two sampled Schreier elements generated a closure of **exactly 144** distinct
   permutations; all 144 were checked to stabilize the anchor setwise. Since the true
   stabilizer has order 144, the closure is the full stabilizer (no missing elements).

Exports and SHA-256:
- `H_144x400.u16` (action on all 400 lines): SHA-256 `03198E79…647A3B46`.
- `Hpoint_144x400.u16` (action on points, derived as intersection of the images of two
  distinct lines through p): SHA-256 `52297FFA…B27C0`.
- `Hcand_144x372.u16` (action on residual candidate indices): SHA-256 `7007E12D…12FB02`.

Consistency checks: all H elements preserve the demand vector `d` (`d[h(p)]=d[p]`), map
candidate lines to candidate lines, and satisfy point-line incidence compatibility.

## 2. H orbit structure

All 400 lines split under H into orbits of sizes
`4 (the anchor lines {0,7,329,16}), 24, 72, 72, 12, 36, 72, 36, 72`.

Residual candidate lines split into **7 orbits**:

| rep line | 8 | 9 | 11 | 58 | 59 | 60 | 66 |
|---|---:|---:|---:|---:|---:|---:|---:|
| orbit size | 72 | 72 | 12 | 36 | 72 | 36 | 72 |

The 24 load-1 points form one H-orbit of size 24; `Stab_H(point 1)` has order 6.
The seven root residual branches (first selected line through point 1 = lines 8..14)
split under H into three branch orbits: `{8,12,13}` (size 3), `{9,10,14}` (size 3),
`{11}` (size 1).

## 3. H action on the 118 baseline solutions (new exact evidence)

`analyze_base_H.py` (output `base_H_orbits.txt`) computed full H-stabilizers of the 118
valid baseline masks (`base_out.tsv`):

- per-emitted-solution orbit-size distribution: **144:113, 72:4, 36:1**;
- per-emitted-solution stabilizer orders: **1:113, 2:4, 4:1**;
- these 118 raw solutions belong to **87 distinct H-orbits** (63 orbits occur once,
  17 twice, 7 three times among the 118); their per-distinct-orbit size distribution is
  **144:82, 72:4, 36:1**;
- the union of those 87 H-orbits contains **12,132** raw anchored completions
  (82·144 + 4·72 + 1·36 = 12,132). The emitted 118 solutions alone carry per-emitted
  weights summing to 113·144+4·72+36 = 16,596, which double-counts orbits already hit
  more than once and is not a count of distinct raw solutions. The script value 12,132
  is the exact union size of the seen H-orbits.

Consequences:
- `37296 / 144 = 259` is exact arithmetic **only under a free H-action**. The action is
  **not free** (at least 5 of the 118 emitted solutions have stabilizers of order 2 or
  4). Therefore 259 is not the number of H-orbits; the actual number is >259.
- Already 87 H-orbits are hit by the 0.316% baseline sample, so a "~259 orbits" search
  target is not justified by this data.

## 4. Solver prototypes and bounded measurements (`solver.cpp`)

All use exact incremental propagation: per-point selected load and available count;
selecting/forbidding a line updates its 8 points; points with remaining demand 0 forbid
all available lines, points with available==remaining force all. All arithmetic exact.

Implemented modes:
- **mode 1**: raw point-subset DFS (as tracked enumerator, but incremental state).
  Bounded single-thread under heavy machine contention: 385,083 nodes/5.1 s (~75k/s)
  and 405,995 nodes/5.0 s (~81k/s), 0 solutions in those short windows. The new prototype
  intentionally has no Y0-hint value ordering, so zero short-window solutions is not a
  discrepancy with the baseline (first baseline solution at node 207 was hint-ordered).
- **mode 2**: binary include/exclude branching on a line through the pivot point.
- **mode 3**: orbit-stabilizer weighted subset DFS. Correctness point: at a node whose
  propagated state is stabilized by K, the chosen pivot point p is fixed only by
  `K_b = Stab_K(p)`; restricting to K_b makes the child subsets a K_b-set and weighting
  each explored child by its K_b-orbit size is exact. **However this loses
  |K|/|K_b| at every pivot.** At the root |H|=144, |Stab_H(point1)|=6, and the pair
  (point1,line8) stabilizer has order 2; after the first branch a generic leaf weight
  is at most 3·2=6 rather than 144. So pivot-point symmetry breaking is far weaker than
  full lex-leader/canonical augmentation and was not expected to close the ~1.6e11-node
  raw search; not run to completion.
- **mode 4**: raw subset DFS + full H lex-leader pruning (`S <=_lex hS` for all h∈H)
  with naive per-node scan of all 144 comparisons, plus orbit-size leaf weights.
  Bounded: 341,099 nodes in ~5.2 s, only **2,375 pruned (0.70%)**, 0 solutions in window.
- **mode 5/6**: fixed variable-order include/exclude DFS, optional lex-leader.
  Mode 6 bounded: 1,206,207 nodes in ~10.1 s, **26,347 pruned (2.18%)**, 0 solutions in
  window. The lex pruning ratio is too low to claim decisive acceleration; large parts
  of the search run under heavy CPU contention from other round39 workers.

A queue-capacity bug in our first prototype (`q[1024]` overflowed on long forced
cascades, crashing modes 5/6) was found and fixed to `q[4096]`; all quoted bounded
numbers are after the fix. No completion run was launched to finish.

## 5. Residual exact-cover CNF (small independent encoding)

`sat_explore.py --write` generated `residual.cnf`: 372 variables, **20,712 clauses**
(24 load-1 points: pairwise at-most-1 + at-least-1; 372 load-2 points: ternary
at-most-2 triples + 8 length-m−1 at-least-2 clauses; 216/144/12 points with 8/7/6
available lines). This is the pure residual exact-cover CNF, without the 960,400
C4-free clauses. Single bounded PySAT test: CaDiCaL195 returned no model in 12 s
(killed), so no SAT/UNSAT claim. A multi-solver exploratory job was killed after >90 s
without usable output; it is not evidence. residual.cnf SHA-256 `CF599B0D…0EDCF0DD`.

## 6. Honest conclusion and reusable next steps

- **No exact count was obtained. No outside-orbit completion was found.** The 118/37296
  baseline classification and all prior bounds stand unchanged.
- The H tables, Schreier construction and H-orbit facts are sound reusable artifacts.
  H is explicit on lines, points and candidates, and the action on baseline solutions
  proves non-freeness, invalidating naive `259 orbits` assumptions.
- Needed for a decisive run: full-H canonical augmentation (unique lex-min or
  canonical-parent per orbit with incremental comparison/pruning) combined with a much
  faster exact-cover engine (component-cached #DPLL or CDCL with symmetry breaking), or
  an exact model counter; pivot-point orbit-stabilizer weighting alone cannot recover
  the missing factor ~24–144.

## 7. Files

`derive_H.cpp`, `derive_H.exe`, `derive_H.log`, `derive_H.out`,
`H_144x400.u16`, `Hpoint_144x400.u16`, `Hcand_144x372.u16`, `Hcand.npy`,
`solver.cpp`, `solver.exe`, `sat_explore.py`, `residual.cnf`, `analyze_base_H.py`,
`base_H_orbits.txt`, copied inputs `anchor_stats.json`, `enum_input.txt`,
`y0_cand_indices.txt`, `base_out.tsv`, `generators_5x400.u16`,
`classify_walk.c`, `targets10080_labeled.txt`, plus bounded logs/outputs
`raw1*.log/tsv`, `raw2*.log/tsv`, `lex.log/tsv`, `fixed*.log/tsv`, `sat1.*`.
