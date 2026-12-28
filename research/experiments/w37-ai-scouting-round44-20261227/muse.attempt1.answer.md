Exact (given): open idx3,5,14,15,32; weight 180/3948; 99/104 closed; T≥37,296. Derived exactly: |Stab_H(S)|=12,6,4,4,2 respectively.

Unverified model claims: all tractability/odds below are hypotheses; no new computed results claimed.

1. **Ball-projection UNSAT.** Object: for mask5 etc., interior = points within incidence-distance d of chosen pair-lines; subsystem = all residual lines meeting interior, with residual demands. First computation: exact DP/backtracking on this projection for d=1,2,3 per orbit. Certificate: if infeasible, a small exhaustive subsystem proof—sound because every completion restricts to it—human-auditable. Pitfall/odds: subsystem may grow fast, but distant lines cannot rescue interior points. Odds ~15% cheaply decisive.

2. **Pseudo-Boolean VeriPB proof.** Object: OPB x_l∈{0,1}, Σx=96, pair-unit fixings, ∀p Σ_{l∋p}x_l≥demand_p. First computation: export idx3, then idx32; run RoundingSat→VeriPB, measure proof size/time. Certificate: checkable cutting-planes proof w.r.t. tracked encoding, unlike invalid CP-SAT-internal DRAT. Pitfall/odds: proof explosion; coverage rows may be cutting-planes-weak. Odds ~10–20% for at least k4.

3. **Cube-and-conquer DRAT.** Object: partition tracked CNF+S by lookahead cubes on neutral lines frequent in CP-SAT conflicts. First computation: build 256–4096 cubes for idx32; solve eight hardest with Kissat/DRAT, extrapolate total. Certificate: disjoint union of per-cube DRAT proofs covers the parent. Pitfall/odds: cube/proof blow-up; distinct from longer single DRAT runs. Odds ~20% idx32, <10% idx3.

4. **Frontier plug-DP, all subsets at once.** Object: order 372 lines clustered by demand-1 points; DP state=(capped frontier cover-counts, chosen-count, chosen pair-mask). First computation: frontier profile only, several orderings; abort unless max frontier ≤24. Certificate: hashed DP table would certify exact per-subset counts and T. Pitfall/odds: 3^frontier explosion (cf. SharpSAT-TD failure). Odds ≤10%, but profile test is cheap and decisive.
