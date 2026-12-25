## 1. Verdict

Three directions deserve compute: **(i)** a distance-capped/distance-minimising search for a $Y_0$-extension in the Hamming neighbourhood of the best-overlap catalogue $m=4$ covers; **(ii)** randomised, catalogue-weighted sampling of ordinary $m=2$ covers followed by nauty canonicalisation, searching for a new Aut-orbit; and **(iii)** a load-preserving small-trade walk in $m=4$ space uphill in overlap with $Y_0$. LP-vertex/kernel rounding for a disjoint $Z$ is a cheap fourth pilot. Dead on arrival: $p5_{02}$-only linear combinations (invariance, §3), pairwise/triple $(1,1,-1)$ combinations (equivalent to the closed pair scan), every subgroup-invariant ansatz for disjoint $Z$, vanilla LP/SDP from the uniform fractional point, and unguided random asymmetric $m=4$ covers followed by a split test.

## 2. Ranked ideas

### Idea 1 — Nearest-catalogue $Y_0$-extension (target b)

**Exact first experiment.** Take the $p5_{02}$ covers attaining overlap $t=|S\cap Y_0|=71$ (then $70,69,\dots$). Variables: $x_\ell\in\{0,1\}$, $\ell\notin Y_0$ (300 free vars; $x=1$ on $Y_0$), constraints $Ax=4\mathbf 1$ (400 rows, 8 nonzeros each, 3200 nonzeros). This is exactly $S=Y_0\cup Z$, $AZ=2\mathbf 1$. Decision version: Hamming distance $d(x,S^*)\le D$, $D=80$ pilot, minimising nothing (feasibility stops at first hit); give CP-SAT the infeasible hint $x=S^*\cup Y_0$. Cheap pre-diagnostic for the minimal case $D=58$: with $R=S^*\setminus Y_0$ (129 lines) and $b=A_{Y_0\setminus S^*}\mathbf 1$, a single trade needs $A_R\mathbf 1_R=b$; compute $\operatorname{rank}_{\mathbb F_p}(A_R)$ vs $\operatorname{rank}_{\mathbb F_p}([A_R\mid b])$ for $p=1000003,999983$ (exact Gaussian elimination, seconds). Mod-$p$ inconsistency certifies no $\mathbb Q$-trade, hence no $D=58$ solution for that $S^*$; this is expected generically (129 columns in a 225-dim column space). Certification of a hit: recompute $Ax$ in integers, check $Y_0\subseteq S$, $|S|=200$, then nauty stabiliser of $Z$ on the coloured incidence graph (points / selected lines / unselected lines coloured separately).

**Why new.** Split tests ask whether a catalogue $S$ contains a half; this asks for an endpoint $S\supseteq Y_0$ near a catalogue cover. Any such endpoint is at distance $\ge 2(100-71)=58$ from every catalogue cover, so the failed Hamming-$\le40$ search around an overlap-2 $Z$-seed (centre not even an $m=4$ cover) never touched this neighbourhood, and no symmetry is imposed on the endpoint.

**Cost.** Pilot: diagnostics minutes; one $D=80$ CP-SAT run, 8 workers, $<2$ GB, 90 min cap. Scale-up: $D=70,80,90,100$ across the $t\ge65$ covers, embarrassingly parallel, $\sim$100 CPU-hours.

**Weakness.** CP-SAT may return UNKNOWN: neither a point nor a $D=80$ infeasibility proof. The nearest true extension, if any, may sit at distance $>100$ from all 872 covers.

**Odds.** $\approx$10% within 24 CPU-hours of *either* finding $Z$ ($\sim$6%) *or* proving $D\le80$ infeasible for the top covers ($\sim$4%).

**Kill criterion.** A proved lower bound $\min d(x,S^*)\ge101$ for all $t\ge65$ covers kills catalogue-neighbourhood search (not the $Y_0$-extension problem itself).

### Idea 2 — Catalogue-weighted randomised $m=2$ sampling + orbit census (target a)

**Exact first experiment.** Encode $Ah=2\mathbf 1$: 400 binary vars, 400 rows of 8 vars (or `AddAllowedAssignments` with the $\binom82=28$ tuples per point). For each trial, draw $\varepsilon_i=\pm1$ for 50 randomly chosen catalogue covers from *mixed* symmetry classes, set $w_\ell=\sum_i\varepsilon_i S_i(\ell)$, maximise $w\cdot h$ with CP-SAT at 1 worker, 20 s cap, incumbent accepted without optimality proof. Add Hamming $\ge30$ from all previous samples. Canonicalise each incumbent with nauty/bliss on the 800-vertex incidence graph (3200 edges; colour classes points 400 / selected 100 / unselected 300), recording canonical hash, $|\operatorname{Stab}|$, orbit size $276595200/|\operatorname{Stab}|$. Compute $Y_0$'s hash under identical settings as baseline.

**Why new.** Previous $m=2$ work was symmetry-restricted (pseudo-involution classes) or a single SAT find. Randomised catalogue-derived objectives sample asymmetric vertices of the $m=2$ polytope and census their orbits; no catalogue pair operation, split test, or invariant ansatz is involved.

**Cost.** Pilot: 200 trials $\approx$ 4000 s serial, $\sim$15 min on 8 processes; canonicalisation seconds each; RAM $<1$ GB. Scale-up: 5000 trials $\approx$ 30 CPU-hours.

**Weakness.** If one orbit (e.g. $Y_0$'s, potentially of size $2.8\times10^8$) dominates the cover count, random samples will mostly land in it.

**Odds.** $\approx$12% of a demonstrably new orbit (hash $\ne Y_0$'s; full novelty also needs hashes of the 1,428 pseudo-involution covers if stored) within 24 CPU-hours; $\sim$85% of completing the 200-sample census, which is itself diagnostic.

**Kill criterion.** 200 samples all with $Y_0$'s canonical hash (or all in known classes with nontrivial stabiliser): sampling is orbit-dominated, kill.

### Idea 3 — Small-trade walk uphill to $Y_0$ (targets b, then a)

**Exact first experiment.** A trade is $v=t^+-t^-\in\{-1,0,1\}^{400}$, $Av=0$, $t^+\cap t^-=\varnothing$. Pool generation (independent of $S$): binary $t^+,t^-$ (800 vars), $At^+-At^-=0$ (400 rows), $t^+_\ell+t^-_\ell\le1$, $\sum|t|\le K$, random objective $\sum r_\ell(t^+_\ell-t^-_\ell)$; try $K=16,20,24,32$, 60 s HiGHS cap per trial, target pool of 200 distinct trades. Walk: state $S$ = a $t=71$ cover (400-bit Python int); trade applicable if $t^+\subseteq S^c$, $t^-\subseteq S$; gain in $Y_0$-overlap $g=|t^+\cap Y_0|-|t^-\cap Y_0|$. Greedily take $g>0$, else sideways $g=0$ moves with visited-hash tabu and occasional $g=-1$ annealing steps. Every intermediate state is a valid $m=4$ cover (verify $Av=0$ in integers when generating). Stop at overlap 100.

**Why new.** Moves are exact kernel trades and the path length is unlimited, so cumulative distance can far exceed any static $D$-cap (Idea 1) and is not a Hamming ball around a $Z$-seed. Intermediate covers are asymmetric, evading the forced-trivial-stabiliser obstruction that kills invariant endpoints.

**Cost.** Pool: $\le$30 min pilot if $K\le24$ trades exist. Walk: pure Python, minutes per $10^4$ steps. Scale-up (regenerating $S$-biased trades by MILP at each step): $\sim$100 CPU-hours per 100 steps — only if the pool version shows progress.

**Weakness.** Minimal $\{−1,0,1\}$-trades may have support $\ge32$ (e.g. differences of spreads, support $\sim100$), leaving almost no applicable pool trades; overlap has plateaus/local maxima.

**Odds.** $\approx$4% to reach full containment in 24 CPU-hours.

**Kill criterion.** MILP proves max gain $\le0$ for all trades of support $\le32$ at several distinct local maxima, or every $K\le24$ pool MILP proves infeasible: the small-trade graph is disconnected at useful scale.

### Idea 4 — LP-vertex faces + kernel rounding for disjoint $Z$ (target b)

**Exact first experiment.** Variables $z$ on the 300 complement lines, $Az=2\mathbf 1$, $0\le z\le1$. For 200 random weights $w$ (Gaussian, or catalogue-frequency centred), solve $\max w\cdot z$ by HiGHS simplex (300 vars, 2400 nonzeros, $<1$ s each); record counts at 0/1/fractional. A vertex has $\ge300-r$ nonbasic vars at bounds ($r=\operatorname{rank}A_{\text{compl}}$, compute mod $p$). Fix integral vars; on the fractional core $F$ run kernel rounding: repeatedly take a null vector of $A_F$ (SVD, $400\times|F|$), sparsify via L1 minimisation over the kernel basis (SciPy linprog), step to the boundary, fix hitting vars. Then complete the best (smallest-core) faces with CP-SAT table constraints ($\binom62=15$ tuples/point). Float rounding is only a guide; CP-SAT certifies exactness.

**Why new.** LP-optimal faces are load-exact fractional partial assignments — typically $\ge75$ vars pre-fixed at bounds — a global object unlike a Hamming ball around a binary seed. The Hamming-$\le40$ search never had a majority of variables fixed by an exact load-preserving face.

**Cost.** Pilot: LPs $\sim$5 min; rounding minutes; completions dominate, cap 30 min per face. Scale-up: only the smallest-core faces, $\sim$24 CPU-hours for $\sim$50 completions.

**Weakness.** Fractional cores may stay $>170$ vars, and a given face may contain no binary point even if $Z$ exists elsewhere; many faces may need trying.

**Odds.** $\approx$3% within 24 CPU-hours.

**Kill criterion.** Over 50 random-weight LPs the minimum fractional count exceeds 170 and kernel rounding fixes $<20$ further vars before hitting an independent core: faces are too fractional, kill.

### Idea 5 — Sparse signed combination of mixed-class covers (target a)

**Exact first experiment.** Use complement representatives from *mixed* classes (never $p5_{02}$ alone, §3): a seeded stratified sample $M=2000$ covers. CP-SAT: $c_i\in\{-1,0,1\}$, $y_\ell\in\{0,1\}$ (2400 vars), $\sum_i c_iS_i(\ell)=2y_\ell$ for all 400 lines ($\sim6\times10^5$ nonzeros), exactly $(K{+}1)/2$ plus-coefficients and $(K{-}1)/2$ minus-coefficients for $K=5$, then $7,9$. Diagnostic first: rank mod $p=1000003$ of $\{S_i-S_0\}$ on the sample (expected 175, §3).

**Why new.** $K\ge5$ is not a pair operation and not covered by the 376M-pair constant-load scan. Note $K=3$ with $(1,1,-1)/2$ *is* covered: entrywise it forces $S_3=S_1\triangle S_2$ and $y=S_1\cap S_2$, a constant-load-$2$ pair intersection, already excluded. Hence $K=5$ is the first genuinely open case.

**Cost.** Pilot $K=5$, $M=2000$: 8 workers, 2–4 GB, 30 min cap. Scale-up to all 13,713 representatives at $K=7$: days, low success expectation.

**Weakness.** Counting is hostile: for random covers, per line $\Pr[\sum c_iS_i(\ell)\in\{0,2\}]\approx0.3$–$0.5$, so a 5-term hit needs massive algebraic correlation among catalogue covers; CP-SAT also faces huge combination symmetry.

**Odds.** $\approx$1–2% within 24 CPU-hours.

**Kill criterion.** CP-SAT *proves* $K=5$ infeasible on the stated $M=2000$ subset (closes that subset), plus no incumbent at $K=7$ in the pilot budget: deprioritise the branch.

## 3. Algebraic sanity check

Let $B=AA^{\mathsf T}$. Then $B_{pp}=8$ and $B_{pq}=1$ if $p\ne q$ are collinear, else $0$, so $B=8I+\mathrm{Adj}$ for the point graph of $\mathrm{GQ}(7,7)$. **Theorem** (standard SRG spectrum of a generalised quadrangle): $\mathrm{Adj}$ has eigenvalues $56,6,-8$. Finite instantiation, all exact integer arithmetic on the $400\times400$ matrix from the data: (i) verify $(\mathrm{Adj}-56I)(\mathrm{Adj}-6I)(\mathrm{Adj}+8I)=0$; (ii) multiplicities from $\operatorname{tr}\mathrm{Adj}=0$, $\operatorname{tr}\mathrm{Adj}^2=400\cdot56$ and $f+g=399$, giving $f=224$, $g=175$; equivalently $\operatorname{rank}_{\mathbb F_p}B=225$ for a checked prime. Since $\operatorname{rank}AA^{\mathsf T}=\operatorname{rank}A$ over $\mathbb R$, $\operatorname{rank}_{\mathbb Q}A=225$ (expected; verify by (i)–(ii) plus one modular rank computation) and $\dim_{\mathbb Q}\ker A=175$. $\ker_{\mathbb Z}A=\ker_{\mathbb Q}A\cap\mathbb Z^{400}$ is saturated of rank 175. **Not justified by this:** existence of $\{-1,0,1\}$-trades of any given support (a minimum-support question, Idea 3's first MILP), or that catalogue differences generate $\ker_{\mathbb Z}A$ — they generate a sublattice whose index requires HNF covolume comparison of the two rank-175 lattices (finite but not yet computed; flag as open). Cheap rank test for the mixed catalogue: rank mod $p$ of the difference matrix is $\le$ rational rank $\le175$, so a mod-$p$ rank of 175 certifies full affine span. For the $p5_{02}$ catalogue the span lies in the $p5_{02}$-fixed subspace (dimension = number of line orbits, compute from the permutation; 80 if no line is fixed). Consequently $p5_{02}$-only combinations are **provably vacuous** for (a): any combination is $p5_{02}$-invariant, and by frontier fact 3 no $m=2$ cover is fixed by an order-5 element; for $m=4$ such combinations cannot leave the exhaustively enumerated 872. The uniform points $z\equiv1/4$ ($m=2$), $z\equiv1/3$ on the complement (disjoint $Z$), $h\equiv1/2$ on $S$ (split) are all LP-feasible, so unconditional LP/SDP/spectral claims are heuristics, not evidence.

## 4. Rejected slogans

- Pairwise unions/intersections/symmetric differences and constant-load pair search — closed by the 376M-pair scan; no $r=1,2,3$ exists in the closed catalogue.
- Triple $(S_1{+}S_2{-}S_3)/2$ — equivalent to a pair intersection being an $m=2$ cover (§2, Idea 5), hence already closed.
- $p5_{02}$-only algebraic combinations — invariant $m=2$ impossible, invariant $m=4$ confined to the enumerated 872 (§3).
- Any subgroup-invariant orbit quotient for disjoint $Z$ (involutions, mixed FMX96-style subgroups) — every prime-order component is already refuted; a disjoint $Z$ has trivial stabiliser.
- Vanilla LP/SDP rounding from the uniform fractional point — trivially feasible, carries no integrality information (§3).
- Bit-flip simulated annealing / Hamming-$\le40$ neighbourhoods around a $Z$-seed — already searched and failed; unstructured flips also break loads, unlike kernel trades.
- Re-splitting catalogue covers with a different solver — 27,426 covers already UNSAT in both HiGHS and CaDiCaL.
- "Apply a known hemisystem theorem" — existence without coordinates, and point-side vs line-side, yields no checkable object.
- Unguided random asymmetric $m=4$ covers + split test — splittable covers are a vanishing fraction (counting heuristic, flagged as such in §3's spirit), so this is a lottery, not a computation.

## 5. Final recommendation (2 CPU-hours)

Run **Idea 1, $D=80$ decision pilot**, top cover(s) only. Protocol: (1) 10 min — identify deterministic list of covers with overlap 71 (then 70), run the mod-$p$ $D=58$ span test for the first three. (2) 110 min — CP-SAT, 8 workers, $x\in\{0,1\}^{300}$ off $Y_0$, $Ax=4\mathbf1$, $d(x,S^*)\le80$, hint $S^*\cup Y_0$; if it terminates early, proceed to the next cover in the list. Record one JSON file, `extension_pilot.json`, with fields: `geometry_sha256`, `cover_id`, `profile_id`, `overlap_t`, `rank_modp_A_R` (both primes), `span_test_consistent`, `solver`, `solver_version`, `workers`, `time_limit_s`, `D_cap`, `status`, `best_distance_lb`, `incumbent_distance`, `x_sha256` (and full `x` list iff feasible), `loads_max_abs_err` (recomputed in integers), `Y0_subset_ok`, `Z_stabilizer_order` and `Z_canonical_hash` (iff feasible), `log_path`. A feasible record with `loads_max_abs_err=0` and `Y0_subset_ok=true` is a complete certificate for (b); an INFEASIBLE status at $D=80$ is a complete certificate closing that neighbourhood.