# Exact SG on capacity trees without compulsory unit anchors

## Model, question and answer

A finite host tree has M sites of positive integer capacities c_h (maximum c) and n distinct one-use move labels with prescribed **nonempty connected** footprints. A label fills one slot at every site it touches. A selection is legal if no capacity is exceeded. Normal play, mex and disjoint-sum XOR. When a forbidden clutter is supplied instead, the representation must be verified: the inclusion-minimal sets among all (c_h+1)-subsets of each site's label bag must equal the supplied minimal forbidden sets. The theorem does not find a representation.

[K8131](https://github.com/yuubinnkyoku/kyouen-researches/blob/3ae036ca3b6709dcce211e2469da333ae3aad419/research/knowledge/items/K8131-capacity-tree-boundary-load-dp.md) requires a capacity-one site in each footprint. We drop that condition, with two different state bounds. A load vector **alone** is not sufficient. The crucial extra information is a few finite stocks of move types, or a bounded local set of actual labels played. We prove a bound using k, the minimum number of sites stabbing **all initially unanchored** footprints. This is not the number U of understocked types.

## Type-stock DP

Group identical footprints F into a type of initial stock q_F (number of labels); choices of remaining labels of a single type give isomorphic successors. Remove saturated sites. A move is playable iff an unused label exists and its footprint lies wholly in one surviving component R (integer capacities and connected footprints). Different components cannot interact or share a remaining type, and moves can only shrink components. XOR their values.

Inside R store its live site set, the nonzero local loads, and unused stocks of types wholly in R **only if** that stock is strictly smaller than the minimum remaining spare capacity on the footprint. A missing stock means nonbinding, *not* exhausted. Test each wholly included type; if stock zero skip. Otherwise decrement its recorded stock if present, increment all its local loads, cut saturated sites, restrict the load/stock maps to each child component, and drop stocks now nonbinding. If no saturation occurs, R remains the same but its spare budget decreases. Take mex of child XORs. Sum of positive spare capacities strictly decreases along a component call on every move, giving a well-founded induction even with no cut.

Why forgetting is safe: if a type initially has at least its footprint's minimum capacity in copies, any history where that footprint is still live has at least its minimum spare capacity in unused copies. More generally, once unused stock is at least the current minimum spare, competitor moves can only lower that minimum. A move of the type itself reduces both stock and minimum spare by one. This property therefore persists while the footprint lives; a move which kills it ends the matter. This proves the stock truncation exactly, including equality and duplicate labels. Initial understock means q_F < min(c_h : h in F). Every such F uses only initially nonunit sites. Distinct types are distinguished only by footprints.

Let L be the number of degree-one host sites, with L=1 for a single-site tree, and H the number of initially nonunit sites. Put B(M,L)=Σ_{i=1}^{min(L,M)} binom(M,i). A nonempty connected region R is determined by its degree-one sites (or its only site), at most L since pruning exterior leaves never increases this number until singleton. At fixed R there are at most c choices for each live nonunit site's spare capacity; unit spare is fixed at one. Each of U initial understock types has at most q_F+1 ≤ c actual stocks; after R and the loads are fixed, canonicalization merges some of these rather than adding a new choice. Hence

    #keys ≤ B(M,L) · c^(H+U),     U ≤ 2^H − 1.

This is polynomial for fixed L,H,c; the factor involving H may be enormous. Work per key is polynomial in explicit labels/sites and capacity bit lengths. Prototype assertions/exhaustive comparison are not part of this bound.

## Boundary plus transversal bound (H may be unbounded)

Consider a reachable component R. Keep Z, the set of *selected labels* whose footprints meet R. Loads on R and all used labels wholly in R are known from Z. A candidate wholly in R is playable iff its label is not in Z. After selecting u, cut saturated sites in R. Each resulting Q gets just the labels from Z∪{u} meeting Q. The same induction on spare sum proves this second exact recurrence. The stock key above is a function of (R,Z): labels wholly in R can have been used only in Z and all component loads are induced by Z. It therefore also satisfies this second key bound.

Split Z into crossing labels and labels wholly inside R. Each crossing footprint covers an outside neighbor of R, by path connectedness. Every such neighbor is saturated; each outside component of the tree minus R has exactly one attachment edge and contains a distinct leaf of the original tree (take a farthest vertex in that branch). Thus there are at most L exterior neighbors, and at most Lc crossing labels. Every previously selected footprint wholly inside R is **unanchored**: any original unit site on it would be saturated, hence outside R. Fix any stabbing set X for all initially unanchored types. An inside label touches a site of X inside R; such a live site x has at most c_x−1 chosen labels incident. Therefore

    |Z| ≤ Lc + Σ_{x in X∩R}(c_x−1) ≤ Lc+k(c−1)

when X has minimum cardinality k (not necessarily minimum weight). Consequently both DPs above satisfy

    #keys ≤ B(M,L) · Σ_{j=0}^{min(n,Lc+k(c−1))} binom(n,j).

Take the smaller of the two proven bounds. Fixed L,c,k yields polynomial time (XP), even with unbounded H,U,support and mixed rank. k=0 recovers the original boundary-history bound. Do not replace k with a stabbing number of only the understocked types: interior loads can come from types of abundant stock too. This is a parameter bound for a *given* capacity model. One could trivially attach a private unit leaf for each otherwise unanchored label; this may greatly increase L. We do not claim impossibility of a different compact anchored representation.

**Computing k.** Root the tree arbitrarily. The minimum-depth site top(F) of each subtree is unique and ancestral to every site in F; otherwise the path in the subtree would include a shallower site. Scan types in nonincreasing depth of top. If F is not hit yet, choose its top for X and F for a disjoint packing. Any remaining F' intersecting F at y has top(F') and top(F) on the root-to-y path. Since top(F') is no deeper, the path from top(F') to y includes top(F) in F'. It is now hit and cannot later enter the packing. Thus the packing is disjoint, and its size equals |X|. Every stabbing set needs at least that many sites. Polynomial construction, not a novel subtree min-max theorem; compare [EGRES TR-2004-06, §4](https://egres.elte.hu/tr/egres-04-06.pdf#page=10). Our use is to bound *selected labels wholly inside live components*. No external priority claim.

## Load-only obstruction and an explicit scalable witness

Two sites A,B each of capacity two; one label on each of {A},{B},{A,B}. The joint move and the selection of both singleton labels give the same loads (1,1) and same live region. After the former the two singletons are independent, SG=0. After the latter only the joint move remains, SG=1. Tracking just loads after removing the anchor assumption would incorrectly merge these states.

For t≥1, use a path in order h1,...,ht,a1,...,at. The h sites have capacity two and a sites one. Unanchored P_i spans [h1,h_i] with one copy each except two copies of P_t. Anchored Q_j spans [h_j,a1] with one copy each. Include every singleton and adjacent domino on the a-tail. There are 4t labels. L=2,c=2,k=1, whereas H=t and U=t−1. Every capacity-two constraint h_i is nonredundant: choose Q_i, one P_i and a distinct P ending at or beyond h_i (use the duplicate at t). Their triple overlaps exactly at h_i, and every pair is legal. The Q moves conflict with one another at a1; tail moves are coupled through a1 and shared domino endpoints. The primal constraint system is connected, has both minimal pairs and triples, and is not merely a disjoint sum of trivial singleton games. Even tail singletons alone generate ≥2^t safe sets.

For an exact count define f(0)=1,f(1)=2 and f(s)=2f(s−1)+f(s−2) counting disjoint tail monomer/domino selections by the leftmost site. Among the t+1 P labels select at most two; let N=1+(t+1)+binom(t+1,2). With no Q, count N f(t). With Q_j the occupied a1 leaves f(t−1) tail choices, and pairs of P labels both extending to h_j or beyond are forbidden. Total

    N f(t) + f(t−1) · Σ_{j=1}^t (N−binom(t−j+2,2)).

A second exact SG oracle for this family keeps the tuple of selected P indices (including the second P_t as a separate index), chosen Q index or zero, and active front length s of the tail. Isolated tail SG B(s) has the usual monomer/domino remove-and-split mex. A front piece placed after j sites leaves front length j and independent tail B(s−j−length). A Q pick is possible only if front nonempty and Q absent; after that front=0 and the remaining tail contributes B(s−1). P picks never exceed two; if Q_i is present then at most one selected P may reach h_i. Apply mex to those options. This oracle does not call a resource-tree solver. Through t=18 both DPs and family oracle agree, with exhaustive raw count and all-state check for t≤3. For t=18 (72 labels), count 7,571,590,399 by counting formula, SG=3, 6,043 explicit history keys vs 4,442 stock/load keys. This is not a lower bound for another solver, a geometric grid realization, or a speed measurement.

## Independent finite checks and geometric recognition

verify.py enumerates every labelled legal subset using original capacities and computes direct label mex by descending numeric subset order (all strict supersets have larger masks). This does not use grouping, region splitting, historical keys or packing. The stock/load DP answers each legal state, and the explicit history DP matches the raw root. Verify the cardinality-minimum transversal with exhaustive site subsets on every small host. Test every path of 1–3 sites, capacities 1..3, stock 0..2 on each nonempty interval, retaining 1..5 labels: 8,142 models, 101,380 safe states, 6,454 models with unanchored moves, 5,777 with understock. Separate fixed-seed 450 tree instances: 16,950 safe states, 359 with unanchored types, 323 with understock. These are not counts of inequivalent games. Additional regression cases cover load-only failure, exact understock exhaustion, overstock, a split killing a crossing type, and a competitor making a tracked deficit nonbinding before saturation. All tests bounded and deterministic.

gate.py is a separate *sufficient* experiment on the pinned roots. As in K8131 start with maximal forbidden pair cliques and each higher edge of size r as a capacity r−1 bag. Original baseline gives isolated pair vertices their own unit bag. Our variants omit such singleton anchors unless no bag covers the label. Then optionally extend each higher bag greedily by a label when every newly implied forbidden r-subset is either (1) an original edge of size r, or (2) contains an original forbidden edge, permitting redundant constraints. Skip an already covered higher edge. Two deterministic orderings tested. For each candidate build a maximum-intersection-weight tree of bags. Reject if any label's occurrences are disconnected. **Verify exact equality** of inclusion-minimized expanded forbidden sets before evaluation. For every recognized model additionally check equality of legal families on **every** labelled mask and compare SG against direct original-edge mex at every legal mask. This enumeration, maximal clique search and potentially large bag expansion are verification costs, not polynomial recognition claims.

Frozen27: baseline 1/27 → union 2/27; holdout36: 3/36 → 8/36. Six additional roots all already have unit anchors under a successful alternative model: gains are from compiling permissively extended capacity bags (variant 2), not evidence that dropping anchors by itself increases root coverage. There are 37 + 223 distinct labelled safe states across the recognized roots (count each root's states once across variants). The only recognized root using an unanchored footprint in these variants is holdout index 3, already recognized before: simple removal of private unit bags changes M 7→5, L 4→3, k 0→1, U=0, exact SG0 and 34→24 stock/load entries; all 68 legal masks' SG and all masks' legality verified. Other alternative certificates could exist. No runtime comparison, production adoption, or global 11×11 result. The abstract mixed family and the frozen physical samples are separate forms of evidence.

## Reproduction

Python 3 standard library, do not use -O. From this directory:

    python3 verify.py > /tmp/anchorfree-replay.json
    cmp /tmp/anchorfree-replay.json audit.json
    python3 gate.py /path/to/packed-dispatch-20261230/output/cases.txt /path/to/static-order-lazy-mask-20261230/holdout.txt > /tmp/anchorfree-gate.json
    cmp /tmp/anchorfree-gate.json gate.json
    sha256sum -c MANIFEST.sha256

Input SHA-256: fixed27 02c118002583f2d135b1439d1fb64aad74bd77ac25a4e963632a9d819d848c5b, holdout36 e04a2b722c8d59048a1e8208c891744e35d8000646e756407ba3723c02b6d8f0. Historical comparison item K8131 commit 3ae036c; latest main observed 57e59b9f493c51e0b25df9e26a589ca84e5c068a. No production run or repo edits.
