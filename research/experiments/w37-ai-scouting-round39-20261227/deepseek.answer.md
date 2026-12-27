1. **Neighborhood-star pair packing.** Exact object: each lift vertex \(x\) chooses an 8-subset \(N(x)\) projecting to its base neighborhood (\(\le2^8\) choices). Triangle/C4-free means the \(28\) pairs inside every \(N(x)\) are nonedges, no pair occurs in two stars, and \(x\in N(y)\iff y\in N(x)\). First computation: enumerate anchor-compatible stars, build the star-conflict graph, solve exact-one-star-per-vertex plus pair-disjointness (or a table CSP on the 50 lifts). Certificate: chosen stars verify regularity and girth \(\ge5\); conflicts give compact DRAT cores. Pitfall: \(\le25{,}600\) literals and lift symmetry; odds: high, stronger than edge-variable AMO.

2. **C5-shell bipartite reduction.** Exact claim: for independent \(S_i\subset E_i\), \(|S_i|=6\), let \(m_i\le6\) be edges between \(S_i,S_{i+2}\), \(M=\sum m_i\). In the 30-to-65 bipartite graph \(B\) between \(L_1=\cup S_i\) and \(L_2\), left degrees are \(7-\ell_a\), \(\ell_a\in\{0,1,2\}\), right degrees \(w_z\le5\) (at most one neighbor per \(S_i\)), and
\[
\sum_z \binom{w_z}{2}\le 360-M,\qquad e(L_2)=155+M,
\]
with \(L_2\) degrees \(8-w_z\). First computation: enumerate feasible \(m\)-vectors and solve \(B\) plus a residual girth-\(\ge5\) realization. Exact identities strengthen layer-2 propagation; they do not contradict alone. Odds: medium-high.

3. **Transfer-matrix layer-1 count.** Exact object: independent 6-subsets of each \(E_i\) compatible across the 65 internal and 139 adjacent cross conflicts. Contract five compatibility matrices around \(C_5\); label states by the matching-size vector \(m\), obtaining exact counts \(N_m\). First computation: meet-in-the-middle split \(2+3\) parts. Proof value: complete layer-1 census/checksum and hard input for idea 2. Pitfall: state explosion. Odds: medium.

4. **Benders/ZDD completeness certificate.** Master variables are layer-1 selections and \(m\); each subproblem tests a residual \(L_2\) degree sequence under C4-free constraints, returning no-good cuts. Compile the resulting finite search into a ZDD and compare its exact anchored-C5 model count with the known total. Exact if equal; pitfall treewidth/ZDD blow-up. Odds: medium-low.
