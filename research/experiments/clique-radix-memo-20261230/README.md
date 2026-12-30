# Clique-digit addresses: exact compact memo with constant-work child/undo updates

## Problem and distinction

Normal-play hereditary placement, n distinct labels, explicit irredundant forbidden sets of size at least two; a move adds one previously unchosen label without completing a prohibition. The external experiments use P/N (SG zero vs nonzero); the indexing theorem works for full SG as well. This is a way to **avoid allocating unreachable occupancy addresses**, not strategic equivalence: it deliberately does not merge distinct legal histories. No new claim about the optimal complexity of deciding the general game. No unknown-board run or shared-solver change.

K8045 removes all-zero words from retrograde updates (and still reserves all words); K8056 does budgeted backend dispatch. K8105 maps a nonempty safe set to its least owner and a forward-neighborhood subset, with an owner switch possible on adding a point. K8108 streams adjacent layers on a separated game. This experiment uses a board-fixed partition and one additive weight per vertex instead: both child and reverse-parent addresses update without finding an owner, reindexing the occupancy mask, or changing branch order. K8122 keeps the live mask correct, K8125 permutes labels once for move order. The Phase44 bounded full-tag policy (1024 slots, n≥16) and reverse moves from a proven loss are direct baselines, not our discoveries. Classical mixed-radix indexing and graph clique covers are not claimed as new.

## Exact address theorem

Form the undirected conflict graph of **original forbidden pairs**. Partition the labels into k cliques C_j in this graph (a singleton is allowed). For each group of t_j labels set r_j=t_j+1, stride a_j=product of earlier radices. Assign the members distinct digits 1,...,t_j. Each safe occupied S contains at most one label in C_j, so the digit for its group is either zero or that member's digit. Give v weight w_v=a_j digit(v). The exact address is f(S)=sum_{v in S} w_v. By positional representation it is a bijection from **all** clique-feasible occupancies to [0,M), M=product r_j. Every legal occupancy is included but some addresses still correspond to a cross-group pair conflict or a completed higher edge. Those states are not used: legal moves continue to be filtered against *all* original constraints.

For a legal S→S+v the group was empty, so the new address is f(S)+w_v. An immediate predecessor subtracts w_v, and its legality follows by heredity. Thus no tag, hash, popcount/rank over the whole selected set, eviction, or owner change is needed. The original occupancy mask is still carried for legality and next-live filtering. The paired predecessor-WIN hints store only exact Boolean values; not full nimbers. Equal child order, cache availability, hint policy and query sequence give the same Boolean search as unlimited exact subset memo (up to a renaming of valid keys). Unlike a bounded table, visits do not need to repeat because of cache conflicts.

M≤2^n because t+1≤2^t for every block; more sharply M≤(1+n/k)^k by AM–GM for k>0. With a supplied k-clique partition (or a heuristic actually producing k cliques), exact P/N or SG is polynomial for fixed k: at most M distinct state expansions each with polynomial move work. This is XP in k, not FPT, not a claim of polynomial-time minimum clique cover, and not a uniform reduction for all boards. No reduction if the pair graph has no edges. Example: on k conflict cliques of size t, all cross pairs allowed, the safe graph has forward degree (k−1)t at the first owner under *any* order, while the present table takes (t+1)^k. For k=3 one may forbid selected triples meeting all parts to couple the game without changing either pair graph. A sparse safe graph can instead favor K8105: on fixed27 K8105 reported only 22,031 slots, below our 81,286. No wall-time comparison against K8105 here.

Prototype uses uint32 occupied masks/keys **only for 1≤n≤20**; product is guarded with 64-bit multiplication against 2^n and all partial digit sums/weights fit that bound. For larger inputs perform bit-width, overflow and memory-budget checks *before allocating*, using a fallback on failure; the prototype is not a general production allocator. A mathematical size bound is not permission to run large enumerations. Memory numbers are byte-memo payloads only, excluding other arrays and allocator overhead.

## Fixed construction and independent verification

Apply the exact K8125 static order (decreasing pair degree, decreasing higher-edge incidence, original ID). Repeatedly start from all still unassigned labels; take the first possible label, intersect candidates with its pair neighbors, repeat until none remain, remove the completed clique and continue. This is greedy, not optimum, and does not alter the fixed search order. In each clique increasing permuted-ID labels get digits 1 onward. External singleton answers use original-ID order.

clique.cpp has a nested incidence-list implementation with vs without predecessor writes, and a separate compact implementation in flat.inc. For the flat compile, first count per-label pair/higher degrees to determine the permutation; assemble permuted pair masks and one contiguous CSR higher-edge incidence array (offset span per label) without creating a temporary Case of permuted edges or many growing per-label vectors. The matched flat subset, fixed-4-KiB full-tag bound, and clique tables have the same ordering, CSR preparation, DFS recurrence and proven-loss hints; bounded seeds use empty slots only and may be evicted, the other two are exact direct arrays. K8125, Phase44 nested bounded/lift and its threshold dispatcher are built from pinned blobs. The order and input sampling are not tuned to each board.

The independent all-occupancy oracle checks original-label edges and computes exact mex by descending mask. Check all safe states, counts and all legal transitions; all three modes (root, singleton batch, root then all singletons) must agree with original raw answers. For every board the program enumerates **every clique-feasible mask**, verifies uniqueness, range and exact coverage of M addresses, and verifies stored Boolean payloads against raw SG. The separate Python verifier checks addition AND subtraction on every transition of the full coalesced address domains. 7,020 labelled irredundant clutters on ≤5 vertices: 116,416 safe states, 205,276 arcs, bijection onto 164,172 clique addresses. Across fixed27 and three 7×7 samples (135 cases total) all root and descendant checks agree; bounded tests only. O2 and nonrecovering UBSan pass. The inherited bench.cpp has an unused renamed-main warning; it isn't invoked.

|sample|dense subset slots summed|clique slots summed|maximum clique slots on one case|cases with clique payload <4 KiB|true legal states|legal arcs|
|--|--:|--:|--:|--:|--:|--:|
|fixed27|2,021,008|81,286|20,736|21/27|6,367|20,285|
|old holdout36|5,831,648|148,920|55,296|28/36|6,435|18,914|
|Phase44 fresh36|3,534,400|56,798|15,360|31/36|4,471|12,258|
|new seed46, 36|3,467,648|94,801|31,104|29/36|4,388|11,826|

These sums are per-board allocations added for description; the main benchmark creates and destroys one board at a time. On 7 of 36 seed46 boards the clique table is **larger** than the bounded 4 KiB table. Address count is not total working set or count of actually expanded memo entries.

## Timings, including what did not improve

Fresh seed 4620261230 and unchanged K8125 generator/config, with policy fixed in transfer-plan.txt prior to generation. Regenerated earlier seed 4420261230 too; the three 36-case samples contain no equal complete preselection coordinate sets, but same generator/geometry and no isomorphism exclusion. The “all” suite is one sequential batch of all cases, not a mean of subgroup speedups. Timed: fresh setup, permutation, compilation, allocation, actual P/N and teardown each case. Excluded: input/independent verification. Full factorial execution orders, four repetitions per individual observation (nested four routes: 24 orders twice; flat five routes: all 120 orders); paired medians for each of three independent O2 processes. No fixed CPU frequency or affinity. All raw observations summarized in audit.txt/summary.txt. Repeated clock measurements, not a confidence interval or production extrapolation.

|all 36 seed46, range of three paired medians|root|root then all singleton children|
|--|--:|--:|
|Phase44 threshold / **flat clique** (total change)|1.944–2.021×|1.637–1.677×|
|nested clique with lift / flat clique with lift (same address)|1.867–1.957×|1.550–1.572×|
|flat **subset** / flat clique (matched layout and lift)|2.461–2.542×|1.791–1.822×|
|flat **bounded** / flat clique (matched layout and lift)|1.052–1.065×|1.128–1.158×|
|Phase44 threshold / **nested** clique with lift|0.988–1.008×|0.957–1.001×|

So replacing the address alone in the original nested style is at best near break-even against Phase44; most of the pipeline win accompanies compact incidence/compilation. Do not attribute the full gain to the clique theorem. Combined pipeline also wins on the other three finite suites (summary.txt); sparse/small or different order may behave differently. In the smallest seed46 subgroup the flat subset beats flat clique (extra preparation can outweigh saved payload). No claim for persistent search, hardware beyond this cloud CPU, >20-point residuals, or the unknown full 11×11 board.

### Reuse control (separate experiment)

reuse.cpp and verify-extra.sh also evaluate the three matched flat backends with the original incidences and allocation reused, but **all memo payloads reset before each timed independent solve**. On all 36 new cases, flat bounded / flat clique = 1.243–1.257× root and 1.228–1.277× joint; dense subset / flat clique = 6.379–6.631× and 3.051–3.118×. This includes reset cost, excludes board construction/destruction, and keeps one instance per case and representation resident. It is not warm repeated lookup with retained P/N answers, nor isolated microarchitectural proof of what caused the difference. See reuse.txt; no multiplication with setup-inclusive speedups.

## Untimed coalescing and rank>2 extension

A separate, optional construction tightens the memo *address domain* (not part of any four-/five-route timing). Merge disjoint clique blocks C,D into pairs of groups. Within a merged group use one local digit for empty, each singleton and each two-label choice (v,w), v in C and w in D, **except** original forbidden pairs. Total radix (|C|+1)(|D|+1)−|E(C,D)|. Rank empty as zero, then singletons, then allowed cross pairs. On adding v, the old local digit is empty or a singleton of D (if v is from C; symmetrically if from D). Recover it by s intersected with the opposite clique mask, at most one bit. The new-minus-old rank times the stride is a precomputed unary increment for no opposite label and a table delta[v,w] otherwise. Subtract the same increment on removal. No trial step through an illegal cross pair is necessary. Constant-number word operations given the opposite-bit identifier and a directly indexed delta array; setup/metadata can require quadratic space and the table encoding isn't linear in single-label weights. No claim that the C++ primary policy used these deltas.

For a disjoint higher prohibition e of t labels from singleton blocks one may use ordinary local subset digits 0,...,2^t−2: only the full (all ones) local mask is omitted. Every label adds its binary place value times stride independent of all other selected labels. Multiple such edge blocks plus clique/paired blocks use the same mixed-radix proof, retaining all external constraints. On a connected pure rank-three family (3m labels, consecutive disjoint triples plus bridge triples {last site of block i, first two of block i+1}) the clique table is 8^m while the designated disjoint-edge table needs 7^m exact slots. Alphabet/domain comparison, not a lower bound on optimal complexity or a timing. Verified raw count and SG through m=4; larger m compare integer products only. This direction covers games with no original forbidden pairs.

coalesce.py greedily chooses disjoint pairs by largest fractional savings |E(C,D)|/((|C|+1)(|D|+1)), exact integer cross-multiplication and stable tie order. A second variant first selects disjoint rank≥3 prohibitions entirely among singleton clique blocks (rank then mask order), then runs the same pairing on remaining blocks. The two greedy heuristics compete; extra higher-edge handling is not monotonically better than optimal or even pair-first. Both are always ≤the original clique payload. Python enumerates the whole Cartesian digit domain; checks addition/subtraction on every predecessor edge there, and independently recursively compares full SG through every raw-safe state. Original-mask mex and packed-address mex both use full original forbidden edges.

|sample|clique|paired cliques|higher-edge first then paired|
|--|--:|--:|--:|
|fixed27|81,286|40,286|41,009|
|old holdout36|148,920|61,226|62,716|
|Phase44 fresh36|56,798|26,417|26,743|
|seed46|94,801|37,602|38,467|
|all 7,020 small|164,172|151,065|144,023|

This extension has no measured wall-time advantage: it is independently proved and finite-verified for addressing and exact SG, **not timed**. No claim against K8105's smaller 22,031 fixed27 slots or actual safe state count. A practical next comparison would pair only when reduction pays for metadata and setup; do not multiply these slot reductions into timing estimates.

## Reproduction

Python 3 standard library, GCC C++17, assertions enabled. Supply a clone with the pinned Git blobs from K8122/K8125 and Phase44 (optional second argument: directory with byte-identical Phase44 compare.cpp, permuted.cpp, fresh36.txt if those Git objects have not yet been fetched).

    sh verify.sh /path/to/repo > replay.txt
    sh verify-extra.sh /path/to/repo > reuse-replay.txt
    python3 summary.py replay.txt
    sha256sum -c MANIFEST.sha256

Scripts are non-destructive temporary builds; no unknown-board search. Floating timings vary, exact counts/SG checks and both seed files must match. Measured source snapshot before this work: main 2d116be63136912971734a7899d3f68765a69121, read AGENTS.md. No production solver modified.
