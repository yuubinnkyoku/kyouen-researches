# Bipartite line-graph matching parity certificate

A normalized residual with only pair obstructions is an independent-set addition game on its forbidden-pair graph G. If G is the line graph of a simple bipartite graph H, choosing vertices of G is choosing matching edges of H.

Recognition without guessing: for every adjacent pair u,v in G take N[u]∩N[v] (closed neighborhoods). In a line graph of a simple bipartite H these are exactly the full stars of vertices of degree ≥2: an edge meeting both original edges away from their shared endpoint would form a triangle in H. Require each intersection to be a clique; deduplicate them and give each clique a reconstructed H vertex. Each G vertex belongs to at most two clique stars; fill missing incidences with fresh private degree-1 endpoints. Reject duplicate H edges, require G adjacency iff corresponding H edges share an endpoint, and test bipartiteness. These checks establish necessity and sufficiency for the claimed representation, including isolated G vertices. All steps are polynomial.

For a connected component H=(X,Y,E), require one side to be saturable by a matching; exchange X,Y if necessary. Suppose X is saturable. A maximal matching that omits x∈X exists iff there is a matching avoiding x that covers all N(x). Forward: every neighbor of an unmatched x must be matched in a maximal matching. Reverse: greedily extend the witness away from x; x remains blocked, so the resulting matching is maximal in H. Test this condition for each x using bipartite matching with x deleted. If no test succeeds, every maximal matching has size |X| and the root SG is |X| mod2 by backward induction on remaining legal extensions. Otherwise a nonmaximum maximal matching exists; an augmenting path increases its size by one while preserving all previously matched vertices, so the augmented matching is also maximal. Thus the terminal parity is not uniform. This proves an exact terminal parity recognition criterion under the side-saturation assumption, not an SG classifier in the negative case. If neither side saturates, the method is inconclusive. Components are independent games, so XOR only if every component is certified. This is polynomial (elementary augmenting-path matching in the audit).

Example: H=K_n,n has n! maximal matchings (and more move sequences); every maximal matching is perfect, certified without their enumeration. No general geometric realization or novelty claim for graph matching theory.

Frozen 27 late11 cases, fixture ../packed-dispatch-20261230/output/cases.txt Git blob c22c52e69517a1c8b216816c95f03649225de154. Of all 6367 legal states, 5638 pair-only, 4922 recognized, 4166 certified, all certified SG values match independent raw mex. Root 1 of 27, ≥6 live moves 20. All 512 simple bipartite subgraphs of K_3,3 and 4096 of K_3,4 reconstructed; independently enumerate terminal matching sizes, 200 and 1264 certified respectively. In these finite suites exactly the equimatchable graphs are certified. Do not extrapolate completeness without the side saturation condition or claim speed improvement on real boards. No standard 11×11 outcome.

Reproduce (Node.js v24.24.0):
```sh
f=../packed-dispatch-20261230/output/cases.txt
git hash-object "$f"
node audit.js "$f" > audit.replay.json
diff -u audit.json audit.replay.json
```
