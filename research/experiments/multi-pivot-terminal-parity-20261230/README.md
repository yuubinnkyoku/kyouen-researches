# Multi-pivot terminal parity for finite placement games (Phase52)

A position consists of a finite downward-closed family of legal selected sets; each move adds one vertex, normal play. For terminal sets T, assume the verified universal relation
`|T| mod 2 = b XOR [T intersects Z]`.
Z need not be a clique. Given legal S, put p=b XOR (|S| mod 2), and let L be the unselected, currently legal members of Z. Downward closure makes illegality permanent.

* If S already meets Z or L is empty, the parity of all remaining play lengths is fixed to p XOR [S meets Z]. The SG value equals this bit by induction: all child values have the opposite bit, and an even nonterminal has at least one child.
* Otherwise, p=0 is N: taking any member of L hits Z and leaves a fixed-even child. With p=1, taking a member of L leaves a fixed-odd child (N); any move outside Z leaving some member of L live gives p'=0 and N; a move outside Z that kills every member of L gives a fixed-even child (P). Thus for p=1 N iff such a move exists. In the compacted residual, with all vertices individually legal, this is membership in the intersection of pair-forbidden neighborhoods of L; at arbitrary S compute current legality rather than using the original pairs.
* In the active branch this is only P/N; SG may exceed 1. If the forbidden-pair graph is the complete join of four groups of sizes 1,1,2,2, terminal masks are 1,2,12,48; Z={first two singleton alternatives}, b=0. No constant or single vertex target exists (the two even and two odd terminal sets are disjoint within each parity). The OR target gives N while exact root SG=2.

## Recognition and validation
If Z is a pair clique, at most one of its labels is selected in any legal set, so OR=GF(2) sum. The K8158 local blocker-component identities may certify the linear target with coefficient 1 on every vertex outside Z. The generator carries provenance and enumerates only cliques up to size 4 via neighborhood intersections, including 0 and 1; the checker recomputes identity predicates, checks that every pair of Z is forbidden, XORs the selected identities, checks target+constant, and applies the theorem. For fixed bound k the number of candidate cliques is O(n^k) worst case; GF(2) basis computation and each reduction are polynomial in explicit input size. Certificate evaluation does not enumerate the terminal family. The checker deliberately rejects singletons, dead labels, out-of-range/nonminimal edges rather than applying the reduced-root formula there. Unknown is not P. A separate optional direct mode tries existing singleton-blocker OR columns (without a clique requirement), with matching explicit symbolic target verification. It added ZERO cases beyond the clique certificate in this audit; no recognition or speed claim for it.

If enumerating all terminals is feasible, the exact largest possible Z for fixed b is V minus the union of parity-b terminal sets. A solution exists iff this largest Z hits every terminal of opposite parity. This is a characterization, not a polynomial general recognizer.

## Reproduce
Run within this directory; the three frozen geometric input files and prior local-identity code are in the adjacent K8158 experiment, no external package needed.
```sh
python replay.py > replay.out.json 2> timings.out.json
cmp replay.json replay.out.json
python independent.py --small 5 --fixtures ../terminal-parity-local-affine-components-20261230 > independent.out.json
cmp independent.json independent.out.json
python independent_impl.py ../terminal-parity-local-affine-components-20261230 . > independent-impl.out.json
cmp independent-impl.json independent-impl.out.json
python direct_audit.py > direct-audit.out.json
cmp direct-audit.json direct-audit.out.json
```
Independent enumeration starts from legal downsets, constructs SG bottom-up, and for child fixtures reconstructs the minimal nonfaces by filtering original faces (not the generator's contraction). All 7,774 labelled nonvoid downsets on 0..5 labels including singleton exclusions, 122,736 legal states, 59,224 valid target pairs, 711,680 fixed-branch SG and 201,385 active P/N predictions agreed. The geometric fixtures were already frozen for prior phases, not a new out-of-sample set: 99 roots and 1,156 first children. Component single/constant target vs clique extension: root 10→13, children 459→512. Exhaustive terminal-family oracle recognizes 36 roots and 827 children; 16 roots and 198 children only via multi-target (not any singleton/constant). No speed claim: CPython three repeats all 1,255 positions (inputs & child contraction excluded, per-position certificate construction/check or fallback included) median raw 0.133 s, single 0.506 s, clique 0.494 s, direct 0.505 s. Raw is faster. The optional direct-column trial certified 3,417 of 4,699 small graph/random mixed cases, none requiring its extra mode. No C++ benchmark and no unknown 11×11 full board verdict.
