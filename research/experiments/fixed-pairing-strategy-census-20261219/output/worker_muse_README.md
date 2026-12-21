# Kyouen pairing census — README

## Build and run

```sh
g++ -O2 -std=c++17 -o pairing_census pairing_census.cpp
./pairing_census            # Windows: pairing_census.exe
```

No arguments are needed: the program runs T1–T8 and writes `results.json`
in the current directory (exactly the five top-level keys specified).
Optional diagnostic flags (not used for the delivered results):
`--census-one --n=N --x=X --y=Y [--threads=K] [--prefix=D] [--progress]`
runs one census case (`--x=-1 --y=-1` means `S0 = {}`) and prints its
count/nodes/seconds instead of writing `results.json`; `--threads=K`
forces the worker count and `--prefix=D` forces the parallel prefix
depth described below.

## Method

Board, point index `p = x + n*y`, and the game are exactly as in the brief.

**Determinant test (T1, and safety tests everywhere they are specified).**
For points `p1..p4` let `M` have rows `[x*x+y*y, x, y, 1]`. Subtracting
row 1 from rows 2–4 does not change `det M`, and expanding along the last
column (only entry: the 1 in row 1) reduces `det M`, up to sign, to the
3×3 determinant of `[s_i - s_1, x_i - x_1, y_i - y_1]` (`i = 2,3,4`,
`s_i = x_i^2 + y_i^2`). A 4-set is forbidden iff this integer determinant
is 0. `forbiddenByDet` evaluates it in exact integer arithmetic;
`isSafeByDet` tests a set by evaluating it on every 4-subset. T1 counts
forbidden sets by this test over all 4-subsets and the program aborts if
any count differs from the brief's ground truth (n = 3..9:
14, 194, 826, 2491, 6364, 14564, 29152 — all reproduced).

**T2 (literal danger test).** `zeroDangerLiteral` enumerates the
forbidden sets `T` by evaluating the determinant on *every* 4-subset of
the board (no precomputed quad table is used anywhere inside it), builds
`U` exactly as in the LEMMA (`pairs(p)` deduplicated together with `S0`;
asserts `x ∉ U`), and tests "U safe" and "U+{x} safe" by evaluating the
determinant on the fly for every 4-subset. It returns true iff no danger
exists (zero-danger).

**T3 (literal criterion).** `literalPass` enumerates every
`S = S0 +` (union of any subset of the pairs), keeps the safe ones, and
for every `x ∉ S` with `S+{x}` safe requires `S + {x, M(x)}` safe.
Safety is again by the determinant on the fly.

**T4/T5 (self-tests).** T4 checks all 9 openings × all 105 perfect
matchings on `B_3` (945/945 agreements asserted). T5 uses one
`std::mt19937` seeded with 12345, consumed in the order
(n=4, `S0={}`), (n=5, `S0={(2,2)}`), (n=5, `S0={(0,0)}`); each sample is
drawn by shuffling the free points with `std::shuffle` and pairing
consecutive points, which is uniform over perfect matchings. 300 samples
each, 300/300 agreements in every group (asserted in-program).

**T6 (census).** DFS branching always on the **largest-index unmatched
point**, trying mates in **descending** index order. After each tentative
assignment `a–b`, only dangers `(T,y)` whose `T` contains `a` or `b` can
have become evaluable (the PRUNING FACT: a danger depends only on the
mates of `T \ {y}`, and `a`/`b` was previously unmatched); those are
evaluated immediately (same `U` construction; safety of `U` and
`U+{x}` by the determinant on the fly — the forbidden-quad list built
once per case by the determinant test is used only to *enumerate
candidate* `(T,y)` pairs, never to test safety) and the branch is pruned
iff a danger is found. Cases: (a) n=3, all 9 openings, with the full
list of zero-danger matchings in `examples`; (b) n=4, `S0={}`;
(c) n=5, `S0={c}` for c in (0,0), (1,0), (2,0), (1,1), (2,1), (2,2) in
that order.

*Threads.* `std::thread::hardware_concurrency()` (capped at 16) workers.
For parallelism the sequential DFS tree is cut at a prefix depth
(4 assigned pairs when there are ≥12 free pairs, 3 when ≥8, else 0):
the prefix is generated sequentially in the same branching order, each
prefix node becomes a task, and workers take tasks dynamically by atomic
index. This partitions the same search tree, so counts and node totals
are identical to the sequential DFS (`--threads=1` reproduces every
count and node total in `results.json`). **Node definition:** one node
per DFS call, root call counted, a child call counted only when its
assignment survives the pruning check (in parallel mode the task root
is counted once during prefix generation). **Seconds definition:** wall
time of task generation + search for the case (excluding the one-off
construction of the forbidden-quad list for that case).

**T7 (opening theory).** Memoized recursion `win(mask)` over safe
positions (bitmask of stones): a position is N iff some legal move
(`S+{p}` safe, tested against the forbidden quads through `p`) reaches a
P-position; terminal positions are P. The memo is shared across openings
of the same board size. `{c}` is N iff `win({c})`. The P-pair graph has
edge `{x,y}` iff the safe position `{c,x,y}` is P (for a 3-set safety is
automatic, but it is checked anyway). `degrees_desc` lists the degrees
of *all* free points in descending order (zeros included);
`degree0_points` are listed in increasing point index. Maximum matching
in this general graph is computed exactly by DP over subsets
(`dp[mask]`, pick the lowest set bit, leave it unmatched or match it
with a neighbour; V ≤ 24, so ≤ 2^24 states); `perfect_matching_exists`
iff the maximum equals V/2.

**T8.** `results.json` is written by the program. Additionally, before
writing, the program re-verifies every emitted census example with the
*literal* danger test (and that it is a perfect matching on the free
points), and aborts on any mismatch of the ground-truth forbidden
counts or of any self-test agreement count, so a wrong `results.json`
cannot be produced silently.

## Key numbers (delivered run)

- Forbidden counts F_3..F_9: 14, 194, 826, 2491, 6364, 14564, 29152.
- Self-tests: n=3: 945/945; random samples: 300/300 in each of the three
  groups.
- Census (zero-danger matchings / nodes): n=3 — only the centre opening
  `c=(1,1)` has any: **6** matchings (nodes 44; full list in
  `examples`), all other 8 openings 0 (nodes 21–32). n=4, `S0={}`: **0**
  (385 nodes). n=5: **0** for every representative opening
  (nodes: (0,0) 1217, (1,0) 1682, (2,0) 1292, (1,1) 1226, (2,1) 1238,
  (2,2) 1123).
- Opening theory: n=3 — `{c}` is P for every c, the P-pair graph is
  complete (28 edges, all degrees 7, perfect matching exists). n=5 —
  `{c}` is N for c=(0,0), (1,0), (2,1) and P for c=(2,0), (1,1), (2,2);
  P-pair edges / maximum matching: (0,0) 38/9, (1,0) 66/11, (2,0) 58/11,
  (1,1) 106/12 (perfect), (2,1) 52/10, (2,2) 106/12 (perfect).

## Runtimes

Delivered run (16 worker threads, this machine): **total 4.75 s**
(program-printed). Per-case census
seconds are recorded in each `results.json` entry (final run: n=3 cases
≈ 0.0001–0.0007 s each; n=4 ≈ 0.40 s including parallel overhead,
0.007 s single-threaded; n=5 cases ≈ 0.15–0.44 s each). Re-running the
program regenerates `results.json` with fresh timings; all counts,
nodes and examples are deterministic and unchanged.

## Independent cross-checks performed during development

(not part of the delivered program) A separate Python implementation
recomputed, from the brief's definitions: the determinant by the
4×4 permutation formula (agrees with the 3×3 reduction and gives
826 forbidden sets for n=5); the full census for all 16 cases by
re-scanning *all* evaluable dangers at every assignment (same counts
**and** same node totals as `results.json`, and the n=3 centre examples
match as sets); the literal criterion vs the lemma on all 945 n=3
matchings and on random n=4/n=5 samples (all agree); and the opening
theory for n=3 and n=5 (same root outcomes, edge counts, degree
sequences and degree-0 points, with maximum matchings certified by an
explicit matching of the claimed size plus a Tutte–Berge witness
`U` with `odd(G−U) − |U| = V − 2·(maximum)` for the non-perfect cases).

## Deviations / interpretive choices

No deviation from the brief's definitions. Choices made where the brief
leaves a point open, each also noted above:

1. `forbidden_counts` is emitted for n=3..9 only (the T1 scope; the
   brief's ground-truth values for n=10, 11 are not emitted).
2. Node and seconds definitions for census entries are as defined
   under T6 above (the brief does not fix a node convention).
3. Census `examples` are sorted canonically (by point-index pairs);
   for n=3 this is the full list as required. For n≥4 the code caps
   stored examples at 1000 — never reached here since all counts are 0,
   so `examples` is empty there. All cases are `complete: true`.
4. Census/opening case order: n=3 openings by increasing point index,
   then n=4 `S0={}`, then the n=5 representatives in the brief's order
   (0,0), (1,0), (2,0), (1,1), (2,1), (2,2).
5. `degrees_desc` includes degree-0 vertices; `degree0_points` is in
   increasing point-index order.
6. Parallel execution (item under T6) changes only scheduling, not
   counts, nodes, or the (sorted) examples.
