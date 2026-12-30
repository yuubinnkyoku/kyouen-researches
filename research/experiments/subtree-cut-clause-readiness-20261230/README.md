# Mixed-rank subtree cuts: keep readiness of crossing forbidden edges, not the chosen history

## Input and certificate

Finite normal-play single-placement game: labels are played at most once and a set is legal iff it contains no minimal forbidden edge. Remove initially unplayable singletons first. Write the remaining clutter as forbidden pairs P plus higher edges E of rank ≥3. Supplied certificate: a tree T with h≥1 sites, and a **nonempty connected** footprint F(v) per move. Two distinct labels overlap in T iff they form a forbidden pair. A higher edge consists of mutually disjoint footprints (follows from minimality). Unlike a capacitated site model, higher edges are explicit clauses and need not have a common site.

Cut test: for every label x and higher edge e,

1. if F(x) meets F(y) for some y in e other than x, there is no requirement: any realization containing x and y is already impossible;
2. otherwise all footprints F(y), y in e minus {x}, must belong to **one component** of T minus F(x).

This includes x in e, and includes x outside e. A tree, footprint nonemptiness/connectivity, exact agreement of intersections with pairs, and all cuts are polynomial to check on the explicit input: precompute intersections, and for each x label all components of T minus F(x) by traversal, then scan each e. One straightforward bound is O(n² h+n h+n sum_e |e|) with dense Boolean site vectors and recorded representative sites. Checking the supplied clutter for inclusion-minimality is also polynomial and is separate. A successful test certifies exactness, failure of a *particular* host says nothing against other representations.

## Why the higher constraints do not couple the surviving regions

Fix any safe history S (the labels, not their order). Remove all selected footprints. A not-yet-selected candidate is **pair-live** iff its footprint belongs to a connected component R of the surviving host; call that set of labels V(R). Pair-live is not necessarily fully legal. In particular, do not discard singleton fragments of higher edges from the host.

A higher edge is permanently dead if one of its unselected members conflicts with a selected label. Otherwise every remaining member is pair-live. For every p in S, its footprint cannot overlap any other member of such a nondead e: unselected members are live and selected members are mutually compatible. By the cut condition all unselected members of e are in a single component of T minus F(p). For any two of them, the unique tree path between representative sites avoids every F(p); it thus avoids their union. Consequently all remaining members belong to **one** component after removing all of S. A safe history cannot have already exhausted e.

This proves independent disjoint-sum games on the remaining regions, not just immediate independence of legal moves. If e meets V(R) and some exterior member was not selected, a nondead e would have unselected members in two components, or a non-pair-live member, both impossible. Hence that edge is permanently dead. It cannot become active later by play in another component. A fragment entirely in a different region cannot affect R either. This resolves the distinction between an *unselected* external endpoint and an already *dead* edge: simply assuming they are interchangeable without the cut lemma is unsound.

## Canonical key, exact recurrence, bound

For each crossing e (both e∩V(R) and e outside V(R) nonempty) store **one bit**: every member outside V(R) has already been selected. Call the ready crossing-edge set B. Inside R the live fragments D_e equal e∩V(R) for all e wholly inside and for ready crossing e; ignore all other higher edges. Higher edges can of course be logically redundant at this stage; this does not affect correctness.

A move x in V(R) is legal unless a live fragment is {x}. Cut F(x) from R. For each child component C with V(C) nonempty, a crossing edge e is ready there iff its parent fragment was live and D_e minus V(C) is a subset of {x}. Every omitted member is accounted for: outside R it was already selected; between R and C, only x was just selected. A newly blocked neighbor or a member outside C that was not selected does **not** count. An inactive parent fragment cannot become active since its old missing external member cannot be selected by x. Entirely internal child edges are unconditionally live. Take the XOR of the child values, mex over legal x. Recursion strictly shrinks R. At root R=T with B empty; at arbitrary reachable S take XOR over regions with bits defined directly by S. The cut lemma, update and induction prove exact global SG. No symmetry assumption on regions or edges is used.

Let ell be the tree's leaf count (one for a singleton). A nonempty connected induced region is uniquely determined by its leaves, or its singleton; it has ≤ell leaves by pruning outside leaves successively. There are at most L(h,ell)=Σ_{i=1..min(h,ell)} binom(h,i) such regions. For b the maximum number of crossing higher edges of any such region, at most 2^b choices of B suffice for each. Root SG and all root options thus cost **L(h,ell) 2^b poly(explicit input)** time and at most this times polynomial input in space by memoization (fixed ell: XP in ell, not FPT in ell). b is an upper-bound parameter: evaluating it in advance is unnecessary, often only a fraction of all signatures occur, and limiting computations to reachable regions can sharpen it. Graph-only polynomial algorithms for bounded asteroidal number were already known: [Bodlaender and Kratsch, Kayles and Nimbers (2002)](https://www.sciencedirect.com/science/article/pii/S0196677402912150). No claim of literature priority.

## What is different from existing items

K8127 is pure pair/circular gap; K8082/K8095 use safe-poset gaps with active higher supports. Here we certify independent *forbidden-pair subtree* regions under higher clauses, including branching hosts, and bound the extra bits by crossing clauses only. K8131/K8133 specify all constraints as capacities on sites with connected footprints, recording loads/histories/stocks. Their bound does not as stated apply to external clauses on fixed **pair-only** footprints: e.g. disjoint singleton footprints on three leaves cannot jointly violate any capacity on those footprints, but the external triple is valid here. We do **not** prove that a different compact capacity representation is impossible. In fact arbitrary explicit clutters can be encoded with one high-capacity hub and one leaf per edge, at potential cost to the parameters. The three-arm example below can also be encoded by extending distinguished singleton footprints to a central capacity-two site while keeping the first arm site capacity one. This is a different certificate and bound, not an exponential separation from all previous algorithms.

## Three tiny failing weakenings

* Ignore cuts by x in e: three singleton footprints on a path, sole forbidden triple all three. After the middle move both endpoints together are a forbidden pair, actual SG 1, versus 0 for two independent singletons.
* Ignore cuts by x outside e: four singleton footprints in order a,b,c,d; only forbidden edge {a,c,d}. After b, actual SG 0 but independently playing regions as if the spanning clause were dead gives SG 1.
* Forget readiness: star with three leaves occupied by a,b,c; alternative a' duplicates a's footprint (one forbidden pair a,a'). Only higher edge {a,b,c}. After a and after a' exactly the same host region remains. In the former the two remaining labels form a forbidden pair (SG 1); in the latter they are free (SG 0). All cuts pass. All three counterexamples are checked by raw-mask mex.

## Scalable mixed three-arm family; independent analytic count and SG

Tree: a central site and three arms of t≥2 sites. Each arm has its distinguished singleton on site 1 and interval labels [j,j+1], 1≤j<t. Add one hub move touching the center and the three sites numbered 1. Forbid the triple of distinguished singletons. Cutting a singleton or interval on an arm never divides the other arms' distinguished labels; if an interval covers a distinguished site the corresponding triple is dead. The hub intersects every distinguished label. Thus the test passes with ell=3, b≤1. Pair-conflict graph connected, genuine rank-3 clause.

Each arm's pair graph alone is a path P_t in label order singleton, first interval, second interval, ... . Write I(0)=1,I(1)=2,I(t)=I(t−1)+I(t−2). Without the hub in the set, count I(t)^3−I(t−2)^3 (subtract all three distinguished singletons). With the hub in the set, each arm's first two labels are forbidden, which restores I(t−2)^3. Exact number of legal *subsets* = I(t)^3. This is not the runtime of a traditional early-cut solver.

Independent SG oracle (no host regions, footprints or bits): precompute Node-Kayles values on P_m by standard splitting at the chosen index and its two neighbors. Keep three core-attached prefix lengths, a count q of previously selected distinguished labels, and hub availability. If the hub is played, the three paths left have lengths max(0,m_i−2). Selecting position j (0-based) on a prefix of length m detaches a free path of length max(0,m−j−2), leaves prefix max(0,j−1), disables a previously available hub iff j=0 or 1, and increments q iff j=0; reject j=0 if q=2. Detached suffixes have no distinguished labels or hub-adjacent positions because j+2≥2. Canonicalize the three interchangeable arms and mex the XORs. This is implemented separately from the general algorithm.

At t=20 (61 labels), the **analytic** legal-subset count is 5,555,577,996,431; the region algorithm actually filled 9,601 keys on 8,461 visited regions and returned SG 0. The independent arm oracle agrees at all reported sizes (t=2,3,4,5,6,10,20). All safe subsets additionally checked by raw mex at t≤5. No 11×11 geometric realization, whole-board result or measured wall-clock improvement is implied.

## Real frozen fixtures and controls

Portable copies fixed27.txt and holdout36.txt are unmodified integer bit masks from commit 700be7839aebe9e1bb8284797fc22aed5989942c, research/experiments/{packed-dispatch-20261230/output/cases.txt,static-order-lazy-mask-20261230/holdout.txt}. SHA-256 per fixture in audit.json. They are small known late residuals, not the unsolved full 11×11 board. Root and each one-move residual separately: remove unplayable labels, shrink edges, subsume supersets. For the pair graph enumerate maximal cliques with Bron–Kerbosch and build **one deterministic** maximum-intersection spanning tree; directly validate running intersection and the cut condition. Disconnected clique components are linked by arbitrary zero-weight ties. This experimental search for a host is *not* the polynomial certificate verification bound, and does not optimize leafage, use additional Steiner sites, or search alternate clique trees.

* Only 3/10 pair-only roots and 0/53 mixed roots certified. Of mixed roots 9/53 passed the pair-host validation and then failed the cut test.
* Children: 255/350 pair-only and 4/399 mixed certified. The four mixed children have 138 safe subsets in all. Their four child-root SGs happened to match dropping the higher edges, **but 23 of those 138 internal SGs differ**. Cases (zero-based fixture id, move) = fixed27 (7,3),(12,2), holdout36 (24,8),(24,16). These 138 and all other recognized positions were checked at every safe subset by independent raw legality/mex.
* 320 seeded random unconstrained hosts/clauses: accepted 81/81 pure and 7/239 mixed; all SGs equal at respectively 1,010 and 138 safe subsets. 96 additional constructed mixed positive hosts with overlapping clauses, duplicate leaves and hub moves: 22,019 safe subsets all matched, 1,630 per-model regions reached with >1 readiness signature, crossing-width maximum visited 5. Repeated raw subsets across fixtures/cases are not unique overall.

Large legal-subset compression in a constructed family is real. Mixed-root recognition on these two frozen samples is zero, and recognition/timing benefit over earlier solvers is unproved. Do not propose a production dispatcher on this evidence.

## Reproduce

Python 3.10+, standard library only. Run from this directory:

    python3 verify.py > /tmp/phase48-check.json
    cmp audit.json /tmp/phase48-check.json
    sha256sum -c MANIFEST.sha256

An optional positional argument is a repo root to read the same two frozen source files there instead. The independent raw solver tests membership of forbidden masks and takes mex over labeled supersets; it does not use the cut model.
