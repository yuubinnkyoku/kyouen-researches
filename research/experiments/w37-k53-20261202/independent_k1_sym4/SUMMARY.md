# K(1)(W(3,7)): symmetry reduction of the 294-vertex problem

2026-12-03. Independent sub-experiment `independent_k1_sym4`.
Target: settle `alpha(H') <= 31` for

    H' = { (t,u) : t in F_7^*, u in F_7^2 },   (t,u) ~ (s,v) <=> s - t + w(u,v) = 0,
    w(u,v) = u1 v2 - u2 v1,

equivalently `K(1)(W(3,7)) = 1 + alpha(H) = 2 + alpha(H') = 33`.

**Outcome in one line: the automorphism group is fully verified
(|Aut(H')| >= 2016, two vertex orbits), the search is reduced 294 -> 252 -> 66
forced branches, calibration on q = 3, 5 is exact, a 31-point witness is
verified against the reference board, but `alpha(H') <= 31` is NOT closed
(no 32-point set found in ~2.6 x 10^9 branch-and-bound nodes; the colouring
bound is structurally unable to prune at the root — see §6).**

## 1. Graph and conventions (verified, not assumed)

`build_aut.py` rebuilds W(3,q) from `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`
(collinear <=> B = 0), the chart `x = (u1,u2,1,t)` and H' on `t != 0`.
Board-exact adjacency is

    (t,u) ~ (s,v)  <=>  B = s - t + w(u,v) = 0.

(The task statement writes `t - s + w(u,v) = 0`; that is the same graph after
the isomorphism `(t,u) -> (-t,u)`, and the quoted embedding
`(t,u2,u3) -> (1,t,u3,u2)` was checked explicitly to give this same graph:
`quoted_embedding_isomorphism_violations = 0` in `witness_q7.json`.)

| q | \|H'\| | edges | degrees | omega(H') |
|---:|---:|---:|---|---:|
| 3 | 18 | 48 | 5, 8 | 3 |
| 5 | 100 | 960 | 19, 24 | 5 |
| 7 | 294 | 6048 | **41 (288 vertices), 48 (6 vertices)** | **7** |

The q = 7 row reproduces `../independent_k1_294/info_q7.json` exactly
(294 / 6048 / [41,48]), from an independently written builder.

## 2. Automorphism group (exact verification)

Every candidate permutation was checked exhaustively by
`A[perm][:,perm] == A` (numpy, all 294^2 entries), never by sampling.

| family | order | automorphisms of H (q^3 = 343 vertices) | automorphisms of H' (294) | failures |
|---|---:|---|---|---:|
| left translations of the Heisenberg group, `(t,u) -> (t + c + w(u,a), u + a)` | q^3 = **343** | yes | only the identity preserves `t != 0` | **0** |
| `(t,u) -> (sigma t, A u)` with `det A = sigma` | \|GL(2,7)\| = **2016** | yes | **yes** | **0** |

* `w(Au,Av) = det(A) w(u,v)` was verified for all 2016 matrices (as `A^T J A = det(A) J`),
  which is the whole proof that the second family is an automorphism family.
* The group `G = { (t,u) -> (sigma t, A u) : det A = sigma } ~= GL(2,7)` has order
  2016 and acts on H' with **exactly two orbits**: the 6 vertices with `u = 0`
  (degree 48) and the 288 vertices with `u != 0` (degree 41). It is transitive on
  each and therefore also transitive on the 6 levels `t in F_7^*`.
* `|Aut(H')| >= 2016`. The full group was not computed (no nauty available);
  what is proved above is the containment and the orbit partition.
* Stabiliser of a vertex: `K = Stab_G(v0)` for `v0 = (1,(1,0))` has order **7**
  (2016/288), verified to be a closed subgroup. Its orbits on the remaining 252
  vertices are **31 orbits of size 7 and 35 fixed points** (`aut_q7.json`).

## 3. Orbital branching (sound reductions)

1. **Level 0 — orbit branching at the root.**
   Every independent set of H' with more than 6 points uses a vertex of the
   288-orbit, and G is transitive there, so we may force `v0 = (1,(1,0))`:

       alpha(H') = max( 6 , 1 + alpha(M) ),      M = H' - N[v0],  |M| = 252.

   (the `6` is the independent set `{(t,0)}`; it is far below 31, so only the
   second term matters).
2. **Level 1 — orbital branching on the stabiliser.** `K = Stab(v0)` preserves M
   setwise, so every maximum independent set of M is K-equivalent to one
   containing a chosen representative of one of the K-orbits:

       alpha(M) = max over K-orbit reps x of ( 1 + alpha(M[N_M(x)]) ),

   66 branches for q = 7 (was 252 single-vertex branches). This is canonical
   augmentation restricted to one level; no further use of K is available
   because the point stabiliser of a representative is trivial.

The reduction was validated on q = 3, 5 (§4) and it reproduces the unreduced
alpha exactly, so it does not change the answer.

## 4. Calibration (exact)

| q | alpha(H') exact, full graph | nodes | alpha(M) | 1 + alpha(M) | max(q-1, ...) | agree |
|---:|---:|---:|---:|---:|---:|:--:|
| 3 | **5** | 29 | 4 | 5 | 5 | yes |
| 5 | **16** | 351 425 | 15 | 16 | 16 | yes |
| 7 | >= 31 (witness) | — | >= 30 | — | — | — |

Both values agree with the stated `alpha(H'(3)) = 5`, `alpha(H'(5)) = 16`, and the
symmetry reduction (fix `v0`, then 66 / 16 orbit branches) gives the same numbers
as the full search. Files: `results.json["calibration"]`, `Hp_q3.txt`, `Hp_q5.txt`.

## 5. q = 7 — what was achieved and what was not

Certified: **alpha(H') >= 31** (verified 31-point witness, §7), so
`K(1)(W(3,7)) >= 33`. Together with the previous `<= 43`:
`33 <= K(1) <= 43`. The target `alpha(H') <= 31` was **not** closed; nothing
below refutes `alpha(H') = 31`, it simply does not prove the upper half.

Search effort (all runs with `mis.c`, ~0.6–0.8 M nodes/s/process):

| run | graph | nodes | wall | closed |
|---|---|---:|---:|---|
| full, 1 process | 294 vertices (complement) | 138.9 M (prior work, 780 s cap) | — | no |
| 252 graph, 1 process | M's complement, 27181 edges | **184.8 M** | 300 s | no |
| 252 graph, 66 orbital branches, **8 processes** | forced `x` per K-orbit | **2 381 316 096** aggregate | 361.6 s | no (66/66 hit the 40 s cap) |

Best value any branch reached: **30** (`max_branch_best = 30`), i.e. a 31-point
independent set of M — the expected `alpha(M) = 30` — but no branch *closed*, so
`alpha(M) <= 30` is unproven. Certified upper bounds from this experiment:
level bound `alpha(H') <= 48`, greedy clique cover `<= 63`; neither improves on
the known pinned 48.

Observed node reduction: the first-level symmetry collapses 294 -> 1 forced
vertex (plus the trivial 6-vertex branch) and the second level 252 -> 66; with 8
processes the aggregate throughput goes from 0.62 M nodes/s to ~6.7 M nodes/s,
i.e. **~13x more nodes searched in the same wall clock, and every one of them in
a symmetry-distinct branch**. 2.4 x 10^9 nodes found no 32-point independent set
and no branch closed, so the exact value is still open.

## 6. Why this attack stalls (structural, worth recording)

* Every clique of H' has at most `omega(H') = 7` vertices (computed). Therefore a
  clique cover of the 252-vertex graph M needs at least `ceil(252/7) = 36` parts,
  and the colouring bound inside the branch and bound — which *is* a clique cover
  — can never drop below 36 at the root, while the target is `alpha(M) <= 30`.
  Greedy covers give 57 (M) and 63 (H'), and the level bound gives 48; all
  consistent with the known "pinned at 48" observation. So this B&B can only
  succeed by exhausting the tree, not by pruning.
* The same fact kills the natural "level" bound: `alpha(H') <= 6 * 8 = 48`
  (one point per projective class per level; `PG(1,7)` has 8 points).
* Symmetry is therefore necessary but not sufficient: after both levels of
  orbital branching the problem is still ~2 x 10^9 nodes wide.

## 7. Verified 31-point witness

`witness.py` (output `witness_q7.json`), all checks pass:

* 31 points of H', **pairwise non-collinear** in W(3,7) (`Hp_independence_violations = 0`,
  `chart_pairwise_collinear = 0`);
* checked against `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`
  (400 points / 400 lines): **every line contains at most one witness point**
  (`board_lines_with_2plus_witness_points = 0`, all 400 lines scanned);
* the quoted embedding `(t,u2,u3) -> (1,t,u3,u2)` was confirmed to describe the
  same graph (explicit isomorphism check, 0 violations);
* cross-check: the previously recorded local-search witness
  `../independent_k1_294/w294_ls31.txt`, decoded through its own
  `chart_q7.json` board labels, also has at most one point per line (independent
  labels, same conclusion);
* adding the chart point `P = (0,(0,0))` gives 32 pairwise non-collinear points,
  i.e. `alpha(H) >= 32` and `K(1) >= 33`.

## 8. Files

| file | content |
|---|---|
| `build_aut.py` | builds W(3,q), H, H', verifies degrees/edges/adjacency formula, verifies all 343 translations and all 2016 GL(2,q) maps as automorphisms, orbit and stabiliser data |
| `mis.c` | exact maximum-clique solver (bit-parallel colouring B&B, Tomita/San Segundo style), `--force`, `--best`, `--target`, node/time caps, JSON output |
| `mkcomp.py` | complement graphs `Gc_q{q}.txt`, `Gc_q{q}_252.txt`, relabelling maps `comp_q{q}.json` |
| `drive.py` | 66-branch orbital branching driver (8 workers, work queue) |
| `witness.py` | witness construction + board verification |
| `report.py` | aggregation, certified bounds, calibration table |
| `aut_q{3,5,7}.json`, `comp_q{3,5,7}.json` | automorphism and relabelling data |
| `Hp_q{3,5,7}.txt/.json` | H' edge lists and `(t,u)`/board-label tables |
| `results.json`, `results_q7_branches.json`, `witness_q7.json`, `run_branches.log` | results |

Reproduce: `python build_aut.py 3 5 7; python mkcomp.py 3 5 7; gcc -O2 -o mis.exe mis.c;
python witness.py; python drive.py 40 8; python report.py` (the compiled `mis.exe` is
removed afterwards; the directory contains no binaries).

## 9. Next steps that could close it

1. A bound that is not a clique cover: LP/SDP (Lovász theta) on the 252-vertex
   graph, or the "level-cover" LP with `|A| >= 4` terms, to break the 36 barrier.
2. Canonical augmentation *inside* the tree (not only at two levels): all 66
   branch point-stabilisers are trivial, so this needs a stronger group — e.g.
   the full automorphism group of H' (not computed here) or the 2016-group
   applied to partial solutions of the 66 subproblems.
3. A bespoke structural argument: the 6 levels with `K`-orbits of size 7 suggest
   a transfer-matrix/DP over levels with a 7-adic canonical form, which would
   replace 2 x 10^9 nodes by ~10^6 states.
