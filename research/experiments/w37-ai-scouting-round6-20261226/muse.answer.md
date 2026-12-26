Ranked computations:

**1. Bounded-distance exact repair of the nearest disjoint states — target (b).**  
Core idea: complete the known near-misses instead of restarting search. Seeds: \(S_0\), 100 lines disjoint from \(Y_0\) with loads \(\{1:8,2:384,3:8\}\), \(I=408\); and a valid overlap-5 cover \(Z_5\).  
Model (CP-SAT): binaries \(a_\ell\) for removing \(\ell\in S\), \(r_\ell\) for adding \(\ell\notin S\cup Y_0\); \(\sum a=\sum r=t\); for every point \(p\), \(\text{load}_S(p)+\sum_{\ell\ni p}r_\ell-\sum_{\ell\ni p}a_\ell=2\). Try \(t=4,8,12,16,20,24,32\). Phase 2 adds pair-count branch \(n_0\le 2295\) (below \(H_B,H_A,\)Y0-type) via AND-linearisation of nonadjacent pairs.  
Why escape: exact completion inside a Hamming ball, not hill-climbing stuck at overlap 5; \(S_0\) is asymmetric and load defects are only 16 points, giving strong propagation; no symmetry subspace imposed.  
Cost/evidence: 300–400 binaries, 400 equalities; \(t\le16\) plausibly minutes, \(t=24\) plausibly hours. SAT = disjoint 2-cover outright. UNSAT at \(t\) = scoped distance lower bound. *[Speculation: true distance to a disjoint cover is unknown and may exceed 24.]*

**2. Anti-profile unseeded exact-cover search for a fourth profile — target (a).**  
Core idea: search the full 2-cover space while explicitly excluding the three known graph-profile tuples.  
Model (CP-SAT portfolio, random seeds/phases): \(x_\ell\in\{0,1\}\), \(\sum x=100\), per point \(\sum_{\ell\ni p}x_\ell=2\). For nonadjacent line pairs precompute common-neighbour class \(k\in\{0,\dots,4\}\), linearise \(y_{\ell\ell'}=x_\ell x_{\ell'}\), \(n_k=\sum y\). Add reified tuple exclusions \(\sum_k|n_k-P_k|\ge1\) for \(P=H_A,H_B,\)Y0-type. First branch: extremal \(n_0\le2295\). After a hit, compute stabiliser (nauty/GAP); if nontrivial, add orbit-difference clauses \(\sum_{\text{orbits}}|x_\ell-x_{g\ell}|\ge1\) for that \(g\) and resolve toward trivial stabiliser. Verify non-orbit-identity by canonical form of the coloured point-line incidence subgraph against representatives of the 1428 pseudo masks, 14 tabu covers, and \(Y_0\).  
Why escape: prior enumerations restricted to symmetric subspaces and SA was seeded inside known orbits; this is unseeded, full-space, and profile-forced outside all logged orbits.  
Cost/evidence: ~68k pair ANDs — heavier, plausibly hours per seed. SAT + new canonical hash + new tuple = fourth-profile cover. Long UNSAT would be strong but is *[speculation: likely only a timeout]*.

**3. Direct coupled-pair search for an asymmetric splittable 4-cover — target (c).**  
Core idea: search for two disjoint 2-covers \(A,B\) directly, rather than testing catalogued \(m4\) covers for splittability.  
Model (CP-SAT): \(A_\ell,B_\ell\in\{0,1\}\), \(A_\ell+B_\ell\le1\); per point \(\sum A=2,\ \sum B=2\). Case-split at a fixed point \(p_0\): enumerate \( \mathrm{Stab}(p_0)\)-orbit representatives of ordered disjoint \(2+2\) subsets of the 8 lines through \(p_0\) (precompute in GAP; *[unverified: expected \(\lesssim20\) reps]*), fix one per run. Add anti-catalogue Hamming constraints: distance from \(A\) and from \(B\) to every canonicalised known \(m2\) mask (1428 pseudo + 14 + \(Y_0\)) at least 25 (linear).  
Why escape: all 27,426 tested closed \(m4\) covers are unsplit, but those were symmetry-closed; here asymmetry is enforced by distance constraints and halves are coupled only by disjointness.  
Cost/evidence: 800 binaries, 800 equalities, 1428 distance constraints; plausibly hours–days per case. SAT gives a splittable \(m4\) and two disjoint \(m2\) covers simultaneously — the highest-value outcome class.

**4. \(Y_0\)-directed mid-size trades chaining p5 \(m4\) covers to a container — targets (b),(c), open \(a=8\)–\(24\).**  
Core idea: use the 872 p5 covers as starting points, but search for *new directed* trades that increase \(|C\cap Y_0|\), exiting the p5 family (whose \(a=25\) trades only permute it).  
Model (CP-SAT per fixed \(C\), choosing the ~8 p5 covers with largest \(|C\cap Y_0|\)): \(A\subseteq C,\ R\subseteq C^c\), \(\sum A=\sum R=a\in\{8,\dots,24\}\), per point \(\sum_{\ell\ni p}(A_\ell-R_\ell)=0\), maximise gain \(g=\sum_{\ell\in Y_0}(R_\ell-A_\ell)\ge1\). Apply any gain trade, then test the new \(C'\) for splittability by ILP (\(y_\ell\le C'_\ell\), per point \(\sum y=2\)); iterate up to ~10 gains or until \(Y_0\subseteq C'\).  
Why escape: \(a\le7\) is closed and \(a=25\) internal trades are family-preserving; directed \(8\)–\(24\) trades with \(Y_0\)-gain objective are the untested middle, and the first success necessarily breaks p5 symmetry.  
Cost/evidence: 400 binaries, 400 load-difference equalities; per \((C,a)\) plausibly minutes–hours. Evidence = a verified gain chain, a split at any stage, or \(Y_0\subseteq C\) (then \(C\setminus Y_0\) is disjoint). *[Speculation: a mid-size trade with positive \(Y_0\)-gain may not exist for most \(C\).]*
