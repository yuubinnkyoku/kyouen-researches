### 1. Pairwise differences and depth-2 switches — best cost/return
Compute all \(\binom{1670}{2}=1,393,615\) intersections using 400-bit line sets, sorted by  
\[
|C_i\triangle C_j|=400-2|C_i\cap C_j|.
\]
For pairs with distance \(\le 96\), put \(P=C_i\setminus C_j,\ N=C_j\setminus C_i\); they have equal point-incidence counts. CP-SAT-search for a proper nonempty subtrade \(P'\subset P,\ N'\subset N\) with equal counts at all 400 points and \(16\le |P'|\le23\), then test indecomposability. In parallel, retest the stored \(100{,}000\) images \(\phi(t)\) against profile representatives: require \(\phi(R)\subset C\), \(\phi(A)\cap C=\varnothing\), and iterate successful switches.

**Cost:** pair intersections minutes; selected subtrade SATs minutes each; switch retesting under roughly an hour optimized.  
**Positive outcome certifies:** an indecomposable trade with \(a<24\), or a depth-2 cover outside the previous profiles.  
**Pitfall:** same-parent differences often decompose into the two original trades.  
**Odds:** new profile \(50\%\); smaller trade \(10\%\).

### 2. Exact asymmetry test, then symmetry-breaking switches
Use the colored bipartite incidence graph: 200 line-vertices of degree 8, 400 point-vertices of degree 4, 1600 incidence edges. Compute canonical forms and automorphism groups for one representative of each of the 76 profiles, then for promising remaining covers. If nontrivial, apply an applicable switch from Idea 1 that is not invariant under an automorphism generator; recompute and iterate.

**Cost:** representatives plausibly minutes to a few hours.  
**Positive outcome certifies:** trivial bipartite Aut implies no geometric symmetry, because every geometric automorphism induces a bipartite automorphism.  
**Pitfalls:** nontrivial bipartite Aut may be non-geometric, so realizability in \(\mathrm{Sp}(4,7)\) must be checked before calling a cover symmetric. The 200-vertex line graph loses concurrency information. The sampled covers are also biased descendants of known covers.  
**Odds:** provably asymmetric cover within a few hours, \(45\%\).

### 3. Nearest split by defect minimization
For representative \(C\), binary variables \(x_\ell\), \(\ell\in C\), with \(\sum x_\ell=100\) and, at every point \(p\),
\[
\sum_{\ell\ni p,\ell\in C}x_\ell=2+e_p,\qquad e_p\in\{-1,0,1\}.
\]
Minimize first the number of defective points, then \(\sum_p|e_p|\), using CP-SAT/MaxSAT. If defects are small, allow limited Hamming-distance repairs using outside lines incident with defect points, restoring exact degree 2 everywhere.

**Why not a repeat:** zero defects are already excluded; this measures the nearest split and localizes repair.  
**Cost:** seconds–minutes per representative hopefully; cap the 76-representative run at roughly two hours.  
**Positive outcome certifies:** a sharp split-distance bound, or—after successful repair and catalog comparison—a genuinely new 2-cover.  
**Pitfall:** timed-out optimization may yield only weak bounds, and near-splits may not repair locally.  
**Odds:** genuinely new 2-cover \(12\%\); sharp near-split result \(30\%\).

### 4. Fixed-\(Y_0\) maximum-overlap extension
Fix the known 2-cover \(Y_0\). Choose binary variables for the other 300 lines so every point receives exactly two more lines; equivalently, find a disjoint 2-cover \(Z\). For representatives of \(C\) with overlaps \(28\), around \(50\), and \(72\) with \(Y_0\), maximize \(|Z\cap C|\) by CP-SAT.

**Cost:** minutes to hours per representative; impose strict time caps.  
**Positive outcome certifies:** an anchored disjoint 2-cover; canonical \(\mathrm{Sp}(4,7)\)-comparison against the 1,428-mask catalog determines novelty. Bounds also certify distance from new covers to \(Y_0\)-extensions.  
**Pitfall:** solutions may be known Sp transports, and high overlap \(72\) does not guarantee extendability.  
**Odds:** genuinely new anchored orbit \(20\%\).
