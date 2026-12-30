# Directional risk-chain compression of hereditary placement games (Phase 40 candidate; no assigned K number)

**Scope.** Finite normal-play impartial game: play one previously unoccupied vertex while avoiding every forbidden subset; no move loses. Remove already forbidden singletons, redundant supersets and occupied stones first. The rank of a nonempty forbidden clutter is the largest edge size. Our complexity concerns explicit finite hypergraphs; not an 11×11 outcome, a practical search speedup, or a claim of primary-literature priority.

## Static certificate: one-way, not equal, links

Say u ≼ v iff, for every T disjoint from {u,v}, unsafety of T+u implies unsafety of T+v (“v is at least as risky”). This holds iff replacing u by v in each minimal edge e containing u but not v yields a set containing an original edge. This checks in polynomial time from the input. Reflexivity is immediate. For transitivity u≼v≼w, consider a witness T+u with w,u outside T. If v is outside T, replace u→v→w. If v∈T, replace v→w while u is present, then u→v while w is present. Thus it is a preorder; break equivalent ties by a fixed ID to obtain a poset. A chain cover suffices; our verifier chooses minimum width by the standard maximum bipartite-matching path-cover construction on the full strict order and validates each ordered pair in each output chain.

For each chain C let

    t(C) = max_{e in E} min(|e ∩ C|, |e| − 1)            (empty max = 0).

For a safe selection S, D = τ(S) retains only the t(C) riskiest stones of S in each chain (retain all if fewer). With global rank r, t(C) ≤ r−1. A dropped stone x∈S−D is **free** in the game after D: adding x to any legal D-extension T not containing x never destroys legality. Indeed D+x is safe. If D+T were safe and D+T+x unsafe, take a minimal edge e in the latter; it contains x and some vertex outside S, since S is safe. In x’s chain, D contains t(C) stronger (or tied and later) vertices. At most min(|e∩C|−1,|e|−2) of them occur in e, since besides x there is a vertex outside S. Thus a stronger d∈D−e exists. Substituting x→d into e gives an unsafe subset of the assumed-safe D+T, contradiction. If t=0 and x belongs to no edge it is free trivially. In particular x occurs in no inclusion-minimal residual prohibition after D, regardless of other dropped stones; all such vertices are simultaneously disjoint free factors. The after-S game is obtained from the after-D game by deleting precisely |S−D| such factors, so

    SG(S) = SG(τ(S)) xor (|S−τ(S)| mod 2).

This is a many-to-one **game-value key with a parity correction**, not an assertion of move-for-move isomorphism, not arbitrary pre-game board deletion, and not a misère result.

## Acyclic evaluation

At canonical safe D, reduce edges e−D, remove vertices with singleton bans, delete edges containing a banned vertex, and subsumption-minimize. Let H(D) be union of remaining edges, F(D) all other legal unoccupied points. Every F(D)-point is free. With p=|F(D)| mod 2, g(D)=SG(D) satisfies

    g(D) = p xor mex{g(τ(D+v)) xor (|D|+1−|τ(D+v)| mod 2) xor p : v∈H(D)}.

Proof: factor out F(D) from the current game. Its options are precisely nonfree v, and each option in the factored game is obtained by factoring out the *same* F(D) from the ordinary v-child (they remain free). Substitute the value lemma on D+v, then restore F(D). Empty option set has mex zero. This avoids free-move self loops. If τ(D+v)=D then v was just discarded, hence free at D by the lemma, contradicting v∈H(D). Otherwise one chain strictly advances its list of retained ranks (pad unused slots with a smaller sentinel, sort descending); all other chains are unchanged. Sum of retained positive index ranks strictly increases whether a slot fills or an old stone is replaced. Re-exposing omitted stones as free is harmless because their parity factors are cancelled explicitly; they cannot restore an earlier nonfree state. Time ≤ polynomial(input) × ∏_C Σ_{j=0}^{min(t(C),|C|)} binom(|C|,j); at most this many DP keys. XP for fixed rank and width, **not** FPT with uniform polynomial degree. No guarantee where width grows with n. Recognition cost included polynomially.

### Sharp global cutoff

For any r≥2 use E={{a,b},{a,c1,…,c[r−1]}}. All c can be in one chain (equivalent). S=all c has residual free b only, so SG=1. Retaining r−2 would keep D=S−{one c}. Its residual is the 3-vertex star with centre a and leaves b and the last c: centre first gives 0, leaf first gives 1, hence SG(D)=2. The predicted 2 xor 1 is 3, not 1. This does not imply each particular chain-local t is optimal.

## Mixed-rank bounded-width witness

Take five independent lists of k ranked vertices (indices 1..k) cyclically. Between cyclically neighboring lists ban the pair (i,j) iff i+j≥k+1; additionally prohibit every triple from list 0. No larger forbidden edges. Increasing an index only adds bans, so each part is a valid risk chain: t=(2,1,1,1,1) for k≥3. Root complexity O(poly(input)·k^6), and at least 2^(2k) distinct safe states (all subsets of parts 1 and 3). Vertex cover of the pair graph is at least k by a matching on parts 1 and 2; no transposition twins (index-specific bipartite neighborhoods; different parts have distinct neighboring parts). The highest indices induce C5 in the pair graph and also in the safety complement; a transitive orientation of that induced chordless odd cycle is impossible (successive arrows must alternate). Thus the K8064/K8082 safe-pair-poset gate is not available. The witness is an abstract forbidden clutter, **not** a claim of realization on an integer board. We compare to explicit safe-state DP, not a lower bound for other algorithms.

## Relative to repository

Inspected Git HEAD 5df48ef1ae82b3e4ea1958bdef1487432d7c29ee and item names/search including dominance, vicinity, poset, symmetry and rank compression. K0344 / K8008 / K8063 use actual exchangeability (all within-class permutations preserve the clutter); strict one-way substitutions are enough here and the stored object is an occupied-prefix value key, not a static deletion of equal vertices. K8030 uses an off-core independent-part/boundary-clause union; no such cover or prohibition on multi-outside-vertex edges is needed here. K8064/K8081/K8082 order **pair-safe comparability**, split chains of selected mutually comparable vertices at played vertices, and K8082 tracks high-edge support. Our risk order compares the effect of *substitution*, not coexistence or chain membership of the played set. K8034 uses transverse-edge interchangeability of modules, not this implication. No authentication, security, unknown-board computation, code deployment or production decision is involved.

## Reproduce

    python3 verify.py /path/to/research/experiments/packed-dispatch-20261230/output/cases.txt > audit.json

Pure stdlib. Fixture path in pinned git tree: research/experiments/packed-dispatch-20261230/output/cases.txt. Direct reference recursively tries every unused vertex against every original edge and takes mex, with no chain, free or rank shortcut. For all small clutters and fixtures, **every safe state**, not only every root, checks raw SG and discarded vertices disjoint from all minimal residual forbidden edges (check via the free mask). “freeOnly” uses identical free factoring, with identity τ; “dp” is the initial-root reachable canonical cache count before auxiliary verification visits.

- Every labelled antichain of forbidden subsets of size≥2 on n=1..5: 1,2,9,114,6894 instances; 116,416 safe-state checks in 7,020 instances. Empty edge is excluded (would make initial state illegal). Mixed and higher-rank inputs included; rank 5 included as well. Uniform-counterexample checks r=2..9.
- Frozen 27 endgame roots: every one of 6,367 legal queries agrees. Root SG memo states sum: raw 6,367 / free-only 6,291 / risk-chain 6,121; improvement over free-only on 16 roots. Of all queries 190 actually discard ≥1 stone. Shape of order matters: e.g. 20 vertices, width 19, 821 canonical states vs 821 free-only. End-to-end speed and P/N short-circuit performance are **not measured**.
- Cyclic mixed-rank construction k=3: n=15, raw 652 / free-only 641 / compressed 251, SG=2; k=4: n=20, 4192 / 4160 / 799, SG=0. k=5: n=25, compressed 2133 keys, SG=5; k=6: n=30, compressed 4987 keys, SG=0. For k=5/6 the exact numbers of labelled safe sets are 25,264 / 145,792 independently by a maxima count: choose maxima m_a in 0..k, impose m_a+m_(a+1)≤k on each cycle edge, and multiply the part counts (1 for empty, m_0 for nonempty capped part 0, 2^(m_a−1) for each other nonempty part). Only their SG values, not the safe-set counts, lack an independent exhaustive check. State-count reduction is not a runtime claim.
