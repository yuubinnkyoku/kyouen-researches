# Local projection and blocker-component certificates of terminal parity

**Use:** offline exact P/N certificates for reduced hereditary placement games, not a new default solver. Given n individually live labels and their minimal forbidden edges (size ≥2), certify a constant terminal parity or a parity depending on a single label. Reject means unknown. Rank four is not needed for soundness. The two methods below are different: one computes local affine hulls, one keeps shared nonlinear events as extra columns and cancels them. Neither assumes all maximal positions have equal size.

## 1. Local projection

Let N[v] be the union of v and all its incident edges. For a patch U, require a local set t⊆U to be independent of all internal forbidden edges. For each v with N[v]⊆U, require v∈t or e−v⊆t for an incident e. Every terminal T projects to a feasible t: if an interior label is absent then maximality supplies a blocker wholly in U. The converse need not hold. Pick any feasible t0, span the vectors t xor t0, and take the orthogonal complement over GF(2). Every resulting a gives the valid global equation a·x=a·t0 after zero extension; take the row span across patches and earlier valid rows. With stars and intersecting pairs of stars of union size ≤k the cost is 2^k times polynomial input work, with at most O(n²) patches. Once the affine dimension reaches |U| the patch cannot contribute any nontrivial identity. In patchfast we enumerate safe subsets via ascending DFS, refusing any partial assignment that cannot block an interior label already excluded even using all still-available labels. This yields exactly the same hull; completing to a feasible assignment cannot resurrect a missing blocker.

## 2. Polynomial certificate without patch enumeration

Let B_v={e−v : v∈e} be the blocker events for v. For a mask b, write X_b=product of x_i for i∈b, the indicator that b is selected. At a maximal safe set x,

    x_v + OR{X_b:b∈B_v} = 1.

On B_v connect b,c if b∪c is safe. Distinct connected components cannot have simultaneously active events: if both active then their union would be a subset of the same safe terminal, hence an edge of this compatibility graph. For each component A name the function Y_A=OR{X_b:b∈A}. Then

    x_v + Σ_A Y_A = 1                       (over GF(2)).

**Intern the function, not the vertex:** equal sorted blocker families anywhere have the same column; for a singleton component use the monomial column X_b, and for b={i} use the original linear column x_i. Gaussian elimination over the augmented columns, including valid Phase50 rows, twin terminal-equality rows and simplicial closed-clique rows, seeks a sum with all extra columns canceled and coefficient vector all-ones or all-ones xor unit_z. Do not assume the Y_A are independent random bits, or take them as zero. They are honest Boolean functions and every generated equation is true of their simultaneous assignment. Thus any proof of a target is valid irrespective of missing algebraic relations; incompleteness is expected. Twins here have exactly the same blocker family and hence the same terminal membership. A vertex incident solely to pair edges whose neighbors form a clique has terminal sum 1 on its closed neighborhood (known simplicial-clique rule).

For the unexpanded gate, component generation costs at most Σ_v O(|B_v|²) tests of a union for independence, polynomial in the explicit clutter/bit input. There are O(n+Σ_v |B_v|) auxiliary columns and polynomially many rows. No patch/terminal enumeration. In certificate.py the independent checker needs only that the supplied groups partition B_v exactly and that any two blockers from different groups have forbidden union. They need not be *maximal* components. It checks the selected row XOR, including the RHS, so expensive linear-system reconstruction is unnecessary for a supplied certificate. Invalid parity-bit mutations are rejected in the audits.

Optional bounded expansion: replace Y_A by 1+∏_{a∈A}(1+X_a) using X_b X_c=X_{b∪c}, idempotence and X_d=0 for an unsafe mask d. If a support budget is exceeded at an intermediate stage, keep the whole component as an opaque column, not a truncated polynomial. Alternative poly:B in verify.py expands the entire neighborhood and skips an over-budget whole row. comp:8 and poly:B are experiments, not the standalone certificate format.

For completeness: if a certificate gives |T| ≡ b xor [z∈T] and z is live at the queried root, b=0 wins by choosing z; if b=1, choosing z loses, any other move leaving z live gives the opponent the previous b'=0 case, so a win exists precisely when an ordinary move immediately disables z (a residual pair edge to z). In the constant case root SG=b. This is the existing Phase50 decision rule, not a new closed form for nonzero nimbers. Recomputed certificates on contracted one-step children use their own local labels and local parity intercepts.

## 3. Strict examples, including geometric residuals

For odd d≥3 take sites a,z and d labels i∈D. Forbidden are {a,t} for all t∈D∪{z}, and {z,i,j} for distinct i,j∈D. At each i∈D the blockers {a} and {z,j} for j≠i are mutually incompatible. The d resulting equations are

    x_i+x_a+Σ_{j≠i} x_z x_j=1.

Summing cancels each nonlinear product exactly d−1 times and leaves x_a+Σ_i x_i=1. So z is the single pivotal label, and a wins by disabling it. Indeed the maximal sets are {a}, D and {z,i}: terminal sizes 1,d,2. At least 2^d safe subsets exist, but the certificate above has d rows, each of polynomial length. This does not lower-bound optimized exact solvers, and the explicit family also has an elementary direct solution. Phase50 edge test gets no rows: for each pair edge both endpoints have incident edges excluding the other; every triple contains a pair of D labels with that same failure. No twins, isolated sites or simplicial pair vertices.

[K0683: rank-three geometric universality](../../knowledge/items/K0683-rank-three-residual-geometric-universality.md) already realizes every such minimal rank≤3 clutter on an integer point subboard with a safe occupied prefix; do not claim a new universality theorem. geometric.py supplies concrete d=3,5 coordinates (16/29 sites) and independently checks all 1,820/23,751 4×4 integer determinants by a 24-term permutation formula. Only 7/16 intended forbidden quads remain; contracted game has 13/39 safe states and the asserted parity. These boards contain just the named sites, not a full box.

Graph-only separation: tile i has two mutually compatible guard vertices L_i joined to q disjoint right pairs, with q even; there are no other internal conflicts. Add all four edges between the guard pairs of consecutive tiles to make a connected chain. The guards in a tile are false twins. All blockers in L_i form one shared component on either vertex of a right pair; that pair's mate is incompatible with them. For a fixed tile and each right pair u,v the equation x_u+x_v+Y_{L_i}=1 holds. Use one such row per right pair; even q cancels Y, and the twin equality cancels the two guards. Every terminal has even size, hence empty SG=0. Phase50 plus twins/simplicial alone yields only guard equalities, insufficient for any constant/one-pivot target. With q=4 a tile can finish at size two or four; the connected chain admits at least 3^{qm} safe sets by playing only right vertices. A 12-tile 120-label input generated and checked a 60-row proof. No full-grid claim. Graph joins/modules may give other fast proofs; this separates just the compared primitive gate.

## 4. Actual fixed residuals and cost

All first children are contracted, dead labels removed, subsumed edges dropped, surviving labels compressed in original order. Counts are labeled occurrences, not independent samples. In fixed27 / holdout36 / fresh36 (99 roots, 1,156 first children; fixtures pinned below):

|Gate|roots (out of 27 / 36 / 36)|children (out of 323 / 426 / 407)|
|---|---|---|
|Phase50 baseline|0 / 0 / 0|60 / 91 / 103|
|+ twins and simplicial|1 / 5 / 3|110 / 155 / 172|
|+ component-OR, no expansion|1 / 5 / 4|116 / 162 / 181|
|+ component expansion cap 8|1 / 7 / 4|123 / 172 / 193|
|Patch hull k≤9, either enumeration|3 / 10 / 7|156 / 216 / 248|

Every discovered target checked against all terminal parities and an independent raw mex at the corresponding root, 68,730 case-local safe states. These are late endgames. The three-row strict comp-vs-struct seven-label fresh36 certificate (zero-based row 8) is in extra-audit.json, not just a family extrapolation. 1,099 simple graphs with n≤5 + 500 seeded mixed clutters + all 1,255 fixture cases: 1,803 generated proofs checked against terminal lists and raw outcome, all 1,803 flipped-RHS proofs rejected.

Broad patch: 1,962,780 submask assignments; safe DFS 183,897 safe-node visits with same patch order/results. Visits have different costs. Local wall time, CPython 3.12.16, no cross-case cache: six suite/root-child group medians over five rotated measurements, summed, seconds: raw 0.114; Phase50 + fallback 0.163; twins/simplicial 0.186; unexpanded component 0.331; comp:8 0.409; patch9 complete submasks 1.998; patchfast9 0.907. All runs pay gate construction on each independently normalized input and call the *same* memoized, short-circuit raw P/N solver on rejection; common input parsing/child construction and offline checks are excluded. These are Python reference comparisons, **not** C++ engine timings. On these real samples no unconditional gate beats raw; keep offline or use precomputed proof witnesses. The faster patch enumeration recovers the same 20+620 certificates at ~45% of the original measured time, not a universal speedup.

Solved synthetic q=4 chain, no geometry setup: at m=3, 30 live sites, the complete raw P/N walk visited 26,252 states, median 216 ms versus ~0.93 ms for certificate generation **and** checking. At m=4, raw reached its 30,000-state cap without an answer whereas the checker finished; no censored timing is a speed ratio. The one-tile walk, by contrast, was faster than the gate. This small single-machine result is specific to labeled order and these implementations, not against every algorithm for the family.

**Scope and related work.** Constant maximal-set weights in graphs and the associated well-covered vector spaces over fields are established: [Caro, Ellingham & Ramey, local weights](https://doi.org/10.1137/S0895480196300479), [well-covered vector spaces](https://doi.org/10.1137/S0895480101393039), [graph modular decomposition](https://doi.org/10.1007/s40314-023-02502-8). Here the local projection/cancelable-component certificates target mixed forbidden clutters and optional pivotal parity, not a new general theory of well-covered graphs, a complete recognizer, or an 11×11 result. Compare K8040 for existing tight-slack terminal parity and K8152/K8153 (Phase50) for the pivot rule and geometric saturation.

## Replay

Standard Python 3.10+; no downloaded dependencies. From this folder:

    python -B verify.py | cmp - audit.json
    python -B extra.py | cmp - extra-audit.json
    python -B geometric.py | cmp - geometry.json
    sha256sum -c MANIFEST.sha256
    python -B extra.py bench 5       # new timings, not byte-identical
    python -B synthetic.py           # bounded, known synthetic family only

Use certificate.py as a local CLI: feed JSON containing n and edges (integer bitmasks, individually live, no singletons); it returns a checkable polynomial certificate and win flag, or null. Fixed suite inputs are verbatim from repository commit 501142020b61eeb8183f909691808e01f590df4e: packed-dispatch-20261230/output/cases.txt (blob c22c52e69517a1c8b216816c95f03649225de154), static-order-lazy-mask-20261230/holdout.txt (001d46c2ea8c834a03210b175fb7dabce9206676), reverse-lift-bounded-memo-20261230/fresh36.txt (1f57ad123cb5c7799ef59c57c79d4a78f28310a7), all under research/experiments/. Fixture identities, theorem scope and actual raw controls are separate.
