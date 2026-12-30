# Reverse losing-witness writes in incremental DFS

## Exact rule and search bound

Use normal play and a fixed downward-closed family of legal occupied subsets, with each move adding exactly one new label. The game and original coordinate labels stay fixed for the lifetime of the cache. P means the player about to move loses, N means that player can force a win. These are not arbitrary SG numbers.

When the ordinary Boolean DFS proves a legal state S is P, every immediate predecessor S−{i} for i in S is N: it is legal by heredity and has the legal move i to the proved P child. Seed those exact N entries in the occupancy memo, even for predecessors never before requested. Skip the incoming stack parent: it is about to consume this same witness and return N. External singleton queries have no such caller, so explicitly seed the empty root on a P result. Empty S has no predecessor. This works for terminal **and nonterminal** P. It does not justify claiming any deeper proper subset N, that every ancestor of an N is P, or that a parent's SG is exactly 1.

The local update neither relies on predicted values nor requires enumerating legal moves from a parent. At a seed, S already has an inductive proof (all legal children N). Thus all seeds invariantly certify N. A write cannot turn a previously proven P into N. A DFS stack ancestor at depth |S|−1 is the current parent, already on the normal success return path; shallower ancestors cannot be affected by the same write. Boolean order, recurrence and the lazy K8122 live update are otherwise unchanged. Dense entries are one byte per subset; a write is O(1), up to |S| writes per freshly discovered P. The uninstrumented code doesn't store a witness label, only the exact Boolean answer.

**No extra expanded states with unbounded exact memo and fixed move order.** For a given state, define its decisive prefix: all children up to and including the first P child, or every child if all are N. This prefix depends only on the true answers and fixed child order. Ordinary dense memo DFS on the external query list expands precisely the reachable union of those prefixes, beginning from the requested roots. The new algorithm either returns an exact memo/seed answer or follows the *same* prefix; therefore every expansion is in the baseline union, and at most once. This is a state-count guarantee, not a wall-time dominance theorem. Seeded keys stored but never requested can outnumber the expansions saved. The result does not apply to eviction, moving order, changing games across roots, or P/N values used in disjoint-sum XOR.

**Prior work.** The one-step predecessor rule is classical game retrograde reasoning, not a new graph-game theorem. K0630 and K0644/K0663 already lift finite losses to predecessor WIN certificates on the 11×11 game; K8042/K8045 perform bulk retrograde computation. The project contribution here is its integration as an on-demand cross-branch DFS memo write, the fixed-order containment argument, and a setup-inclusive head-to-head with frozen K8122/K8125 kernels. This does not promote any unknown-board verdict or change the shared solver.

## Separate hard memory cap

A second ablation replaces the dense 2^n-byte occupancy memo by 1024 unsigned 32-bit direct-mapped entries (4096 bytes of slot payload). Every nonempty slot contains the *full* occupancy tag plus a single Boolean bit. Hash collisions cannot produce a hit on a different state. A fresh computed result replaces its slot; a speculative-in-use but mathematically exact predecessor seed is written only into an empty slot, so cannot evict a computed result. Bucket lookup and writeback use the caller's exact key even after recursive calls replace the same slot. Descending number of unplayed labels ensures termination with any eviction policy. Eviction can re-expand states and invalidate the no-extra-expansion bound. No probabilistic fingerprints. No claim of polynomial total running time. This cap is for memo payload only; static incidence vectors, allocator metadata and recursion stack remain. At n=20 dense is 1 MiB versus 4 KiB (256:1); at n<12 the fixed table can in fact be larger.

## Experiments

Run from a repository with the pinned Git objects available:

    sh verify.sh /path/to/kyouen-researches > replay.txt
    sh verify-permuted.sh /path/to/kyouen-researches > permuted-replay.txt
    sha256sum -c MANIFEST.sha256

Data: frozen late11 27 cases, independent pre-existing 7×7 holdout 36 (the K8125 generator fixed these prior to this experiment). Vertex labels and ground rules match the original occupancy game. No unknown-board searches, training, sweeps, or 11×11 performance extrapolation.

* A separate full-mask reference checks every original edge for legality, then performs reverse-size mex. All five routes' root / every singleton / joint (root first then every singleton) Boolean answers match in original external order. Dense memo contents and bounded final slots checked against independent SG; counted bounded route checks new results, hits and proposed hints too. All legal masks also queried in descending numerical order in a fresh audit instance. Counters are outside the timing path. Pin Inc::lazy from K8122 and Perm from K8125 by Git blob hashes, never by a moving file name.
* Exhaustive 7,020 labelled irredundant clutters on 1–5 vertices without singleton bans: 116,416 safe states and 205,276 legal moves; checks pass. Geometric suites together contain 12,802 safe states and 39,199 legal moves. Nonrecovering UBSan and O2 agree.
* Fixed exact order and unlimited memo: root misses 2,413→1,596 fixed and 2,736→1,825 holdout. Root+children 4,313→2,700 and 4,515→2,878 respectively. Dense joint proof writes (excluding skipped spine parent) total 3,583/3,497; distinct fresh seeds 2,168/2,131; first actually returned on lookup 1,347/1,341. Failure to use a seed is counted, not hidden. Root+children bounded no-lift vs bounded lift has 4,612→3,152 and 4,797→3,269 misses; recomputation exceeds the corresponding unlimited result.
* Each timed observation is fresh model setup (including new allocation/clear), solve, teardown of every case in that suite, averaged across four batches. Only the raw audit and input reading are excluded. Sites are ordinary shared cloud CPU with uncontrolled cache warmth/clock; no pinned-core guarantee or claims about production hardware. Report median microseconds per suite and median of paired ratios. Unpermuted: all 120 orders of the five variants once per process, three processes. K8122 exact, dense-no-lift template control, dense lift, bounded no lift, bounded lift. Permuted ablation: all 24 orders ×2, three processes; permutation setup, original-ID singleton ordering and inverse mapping included. Compare within the same executable, never multiply speedups from different experiments.

### What actually improved

Ranges below are the smallest and largest **paired median speedups** across three separate processes. The old fixed and holdout tables refer to their largest predefined suite only. “Bounded” is unconditional in these ablations.

|reference / change|fixed27 root|fixed27 root+children|holdout36 root|holdout36 root+children|
|---|---:|---:|---:|---:|
|K8122 / dense lift, same original order|1.079–1.089|1.170–1.193|1.076–1.092|1.112–1.143|
|K8125 / permuted dense lift|1.017–1.023|1.091–1.129|1.007–1.071|1.024–1.097|
|K8125 / permuted bounded **without** lift|1.847–1.871|1.436–1.546|2.137–2.204|1.720–1.850|
|K8125 / permuted bounded **with** lift|1.824–1.860|1.476–1.585|2.194–2.251|1.782–1.799|

The bound with exact tags changes allocation/init volume, working set, indexing and replacement together. The no-lift ablation shows **the bounded backend accounts for much of the larger-suite gain**; it is not proof that zero-filling alone caused it. Holding the bounded backend and permutation fixed, the marginal benefit of loss lifting is mixed (fixed largest root 0.975–0.989; holdout largest joint 0.972–1.022). Do not advertise the full speedup as a payoff from reverse propagation. Conversely, counting only DFS nodes misses the end-to-end initialization/cache tradeoff. The unconditional bounded+lift route with K8125 order on the smallest suites is consistently slower: root 0.824–0.849 fixed / 0.774–0.796 holdout. See summary.txt for other cells and audit logs for absolute times.

### Fresh threshold-policy transfer

After the two comparisons we recorded transfer-plan.txt and froze a simple non-optimized rule: for n<16 run the unchanged K8125 route, otherwise the same permuted order with 1024-slot memo and reverse hints (64 KiB or more of dense payload is displaced). A third sample reused the existing deterministic 7×7 greedy generator with **only the PRNG seed changed** to 4420261230; no complete starting board or long unknown search. Thirty-six new sampled prefix positions, none equal to the old holdout's 36 coordinate sets; distribution/geometry is related, not independent hardware or a stress test of all game classes. The same prefix check does not assert the absence of isomorphic residuals. Output pins and raw prefix witnesses are included. Seven of the 36 roots cross the threshold.

    sh verify-transfer.sh /path/to/kyouen-researches > transfer-replay.txt
    python3 summary.py

All 4,471 safe positions / 12,258 arcs independently audited against original-edge mex. All three root/children query modes of the threshold routes match the original reference. Rebuilt the new sample from the pinned K8125 generator; O2 in three processes and nonrecovering UBSan pass. Timing is setup-inclusive as before (all six execution orders ×8, four batches); suite 3 means **one sequential run over all 36** cases rather than an average of subgroup ratios.

|all 36 new positions|root|root+children|
|---|---:|---:|
|unchanged K8125 / threshold policy, no lifts|1.814–1.889|1.594–1.686|
|unchanged K8125 / threshold policy, with lifts|1.856–1.918|1.724–1.752|
|matched threshold no-lift / lift|1.005–1.036|1.031–1.066|

This is evidence to try the policy in a controlled pilot, not a threshold optimum or a change to the production solver. These are batches of *small fixed residuals*, each with a fresh cache. Performance for a persistent multi-query solver that amortizes dense allocation, more than 20 candidate labels, other move orderings, sparse games with very large live working sets, or full 11×11 is unknown. No cross-board cache reuse is safe without a board identity key.
