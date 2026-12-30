# Local comparability certificates and shared circular-gap SG

## Scope and relation to previous work

Finite hereditary placement game with explicit forbidden clutter on n points, normal play. Legal moves add one point, no move loses. Initial singleton prohibitions are removed; all supersets of prohibitions are redundant. No unknown 11×11 search, production integration, external priority claim, or asymptotic lower bound for *all* algorithms.

Checked AGENTS.md and phase41 main snapshot a966a76f1001a974ea5a03e59b999f67033eaed6, including K8124/8125. K8064 requires a transitive orientation of the **whole** safe-pair graph; K8081 generates and verifies such an orientation, K8082 and K8095 retain a global orientation while accommodating higher edges. Here each **descendant** receives an independent certificate; the original safe graph need not be comparable at all. We also supply an explicit circular representation family with a shared gap table. K8124 uses a distinct directional substitution preorder; a cycle witness below has unbounded width under that preorder. This is not a claim that shallow gate lookahead, circular-arc graph recognition, or game decomposition in general are novel in the literature.

## A: depth-local certificate and three-valued P/N

Let R(S) denote the exact residual after a safe set S. For each original edge e, compute e−S. Delete singleton-banned points and every edge containing them, and minimize by inclusion. A move is exactly a remaining point. If all remaining prohibitions are pairs and the graph of **allowed pairs** admits a transitive orientation, a certificate yields a partial order: a legal selection in that residual is exactly a chain. The descendants after selecting x lie separately below and above x, with all cross pairs allowed by transitivity. This produces disjoint sum of the two open interval games. Add artificial bottom and top; compute

    G(a,b) = mex{ G(a,x) xor G(x,b) : a < x < b }.

Topological span strictly decreases at each recurrence, with O(n²) table entries and O(n³) straightforward time. This is K8064; the executable also uses an exact final check of the original undirected edge set and transitivity of its K8081-style orientation attempt. Failure of the heuristic is UNKNOWN, not proof of noncomparability. We do not use a complete circular-arc graph recognition algorithm.

**New gate.** At depth d=0, use the above exact leaf certificate or UNKNOWN. At depth d>0, if it declines at S, inspect each child of R(S) recursively at depth d−1. If every child has certified SG, return mex of those values. Otherwise return UNKNOWN. Induction on d and the ordinary SG recurrence proves every answer, even when the transitive orders at different leaves are unrelated.

For P/N we can do more, without asserting an integer SG:
- Direct certified SG gives N iff nonzero.
- If a child is certified P, certify the parent N, even if other children are UNKNOWN.
- If every child is certified N, certify the parent P.
- Otherwise return UNKNOWN. Empty child list gives P.

This is three-valued short-circuit proof search bounded by a local structural leaf gate. Soundness is immediate by induction even if the leaf recognizer is incomplete. P/N-only values must not be used as SG in a disjoint sum. Distinguish leaf certificate cost from saved search states. For a fixed depth d, at most Σ_{i≤d} binom(n,i) distinct legal prefixes are examined by memoization (remaining depth is fixed by prefix size). Each node has polynomial residual/recognition/gap computation. Thus polynomial time for fixed d, XP in d, and strict success/fail-unknown; not a solver for every graph. A conservative O(n^4 poly(input)) leaf cost includes the forcing-class recognizer; with supplied orientation witnesses the interval SG step needs O(n³). Real input coverage is reported below; no timing or claim of benefit over existing LUT or mixed-edge K8082/8095.

## B: circular-gap table, no global orientation required

**Prior art:** H. L. Bodlaender and D. Kratsch, [Kayles and Nimbers](https://www.sciencedirect.com/science/article/pii/S0196677402912150), Journal of Algorithms 43 (2002), 106–119, already establish O(n³) for Node Kayles on circular-arc and cocomparability graphs. This is an independently verified specialization/reproduction for the repository’s forbidden-clutter setting, not a new general complexity result.

Consider an abstract pair-only *conflict* graph represented by arcs on a circle: a forbidden pair iff their closed arcs intersect, including endpoint touches. This representation is a sufficient certificate, not a necessary claim about arbitrary residual graphs. It can be verified in polynomial time against all pair prohibitions. Assume proper connected closed arcs; single point arcs are allowed, and a full-circle arc is separately universal-conflicting and yields a terminal child (SG=0).

Selecting proper arc v leaves only arcs disjoint from it, which lie in the connected open complementary gap. In that gap the nonconflicting pairs can be oriented from left to right, giving a transitive orientation. Thus every child has a local interval certificate even if the original graph has no global certificate.

One can share all these interval computations. Let endpoints of proper arcs be cyclically ordered. G(a,b) is the SG of all proper original arcs fully **strictly inside** the directed open circular gap from a to b. For a=b this means the whole circle with that endpoint removed (full turn, not empty). Full-circle arcs never qualify. If a contained arc has oriented endpoints l,r, selecting it leaves arcs entirely within exactly one of the gaps (a,l) and (r,b): any arc touching or spanning the chosen closed arc conflicts and disappears. The two groups cannot intersect, so are independent games. Both resulting gap lengths are strictly smaller because containment is strict, even for a point arc. Therefore

    G(a,b) = mex{ G(a,l_v) xor G(r_v,b) : v lies entirely inside (a,b) }.
    SG(root) = mex({ G(r_v,l_v) : v proper } ∪ {0 if a full-circle arc exists}).

Every singleton child value is produced by the same table. There are at most (2n)² ordered endpoint pairs; with their cyclic ordinals sorted once, containment is constant time. The O(n²) gap lengths can be sorted in O(n² log n), then each checked against n arcs; total O(n³) time, O(n²) space under standard unit-cost endpoint-order model. If a nonempty selected set consists of pairwise disjoint arcs, its SG is likewise XOR of the gap table values for the gaps between consecutive selected arcs. No orientation search or independent state subset recursion is needed given a verified circular-arc representation.

### Explicit unbounded witness

For odd n≥5, take circumference 2n and arcs from 2i to 2i+3 modulo 2n. Each intersects precisely its cyclic neighbors, so the conflict graph is the chordless odd cycle. The safe-pair graph cannot have a transitive orientation: otherwise its chain length is at most floor(n/2) (independent set of the conflict cycle), and each antichain has size≤2 (clique of the conflict cycle). Grouping elements by the length of a longest chain ending there gives at most floor(n/2) antichains, covering at most n−1 vertices, contradiction. Every child is nonetheless an interval graph as above.

For n≥5 all different vertices have equal conflict degree and distinct open neighborhoods (after separately deleting each other if adjacent), so neither directional risk comparison is possible on any distinct pair. The K8124 risk-order width on this family is n, not bounded. This does not preclude other known exact algorithms for cycles.

Independent set count of the cycle is f(n−1)+f(n−3), where f(k) is the number on a k-vertex path: f(0)=1, f(1)=2, f(k)=f(k−1)+f(k−2). This is exponential, while the shared gap table has at most 4n² entries. n=61 has 5,600,748,293,801 safe subsets. These are abstract conflict-arc graphs, not claims of realizability as common-circle residuals on grids. For n≤17 the implementation checked all legal states against raw edge-based oracle and root against the shared table. Larger cycles only use independent mathematical counting and interval/arc recurrence agreement.

## Finite independent verification

```sh
python3 verify.py /path/to/packed-dispatch-20261230/output/cases.txt /path/to/static-order-lazy-mask-20261230/holdout.txt > replay.json
cmp replay.json audit.json
sha256sum -c MANIFEST.sha256
```

Input pins: fixed27 blob c22c52e69517a1c8b216816c95f03649225de154 (SHA256 02c118002583f2d135b1439d1fb64aad74bd77ac25a4e963632a9d819d848c5b); independent 7×7 holdout36 fixed in K8125 prior to its evaluation, SHA256 e04a2b722c8d59048a1e8208c891744e35d8000646e756407ba3723c02b6d8f0. No new 11×11 states generated except direct evaluation of descendants of these frozen tiny residuals.

Pure stdlib recursive reference checks candidate child legality against ALL original edges and recursively takes mex. For every safe state, independently assert the reduced legal move mask, and every **non-UNKNOWN** SG and P/N equals raw reference. No orientation, circular-arc model, or bounded-ply shortcut is used by reference. All 7,020 labelled clutters on one to five points (no singleton forbidden, arbitrary rank, including empty clutter) gave 116,416 safe states. Fixed27 and holdout36 give 6,367 and 6,435 safe states respectively. All assertions passed.

Three depth settings, SG and P/N separately. Higher edges are retained until they actually shrink or vanish; leaf recognition is deliberately conservative (pure pairs only).

|set/scope|total|exact SG d=0 / 1 / 2|exact P/N d=0 / 1 / 2|
|---|---:|---:|---:|
|fixed27 roots|27|2 / 5 / 12|2 / 15 / 20|
|fixed27 root + singleton|350|131 / 173 / 253|131 / 295 / 330|
|fixed27 every safe state|6367|5528 / 5911 / 6215|5528 / 6257 / 6347|
|fixed27 live ≥6|1119|420 / 693 / 969|420 / 1012 / 1099|
|holdout36 roots|36|6 / 13 / 22|6 / 24 / 29|
|holdout36 root + singleton|462|185 / 290 / 385|185 / 415 / 452|
|holdout36 every safe state|6435|5656 / 6109 / 6337|5656 / 6369 / 6424|
|holdout36 live ≥6|1030|355 / 718 / 932|355 / 964 / 1019|

Among fixed27's 591 live≥6 states containing high-rank edges, 485 / 571 P/N values are certified with d=1 / 2; holdout36 has 584 such states, 518 / 573 certified. d=0 certifies none of these states by design. Root coverage and large-live sampling matter; the very high all-state coverage includes many trivial terminal/small states. Even depth two still leaves 7 roots undecided in each dataset. Coverage increase is not a measured speedup, and comparison is against the pure-pair K8081 leaf variant rather than every more powerful existing gate. A large depth budget or orientation-recognition overhead can make this slower than plain recursive memoization.

The circular shared-gap recurrence is additionally tested on 400 fixed-seed abstract circular-arc instances (1–10 arcs, integer endpoints, circumference 17, includes repeated endpoints and point arcs), with independent exact raw overlap computed by enumeration of integer points (valid for integer-endpoint arcs) and raw SG recursively checked at every safe set. See audit.json for exact counts. This separate random audit tests the circular SG theorem, not its prevalence among the real residuals. No circular-arc recognition/applicability rate on the frozen geometric inputs has been established.

## Limits / next step

For regular or other certified circle-arc representations, the gap table yields a true polynomial-time structural algorithm. For arbitrary mixed-rank geometric residuals, bounded-depth pure-pair comparability lookahead is only a conservative exact certificate. The large improvement in coverage motivates investigating whether a cheap first-level losing-child certificate beats ungated lazy recursion under setup-inclusive timing, or whether using K8082/K8095 as alternate leaves helps; current experiment makes neither claim. No implementation adoption or 11×11 verdict.
