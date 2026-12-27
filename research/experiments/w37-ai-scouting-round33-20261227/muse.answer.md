1. **Intersection-graph partition of the 49,069 covers (c)**
Object: G_C, C's 100 lines as vertices, edges for intersection—8-regular, 400 edges.
First computation: eigenvalues/trace moments, triangle and 4-cycle counts for all; nauty canonical forms per invariant class.
Certificate/decision: partition table plus representative canonical certificates; a split proves ≥2 orbit types and isolates a minority target, no split gives an exact invariant any new orbit must break.
Pitfall: spectral collisions—canonicalize representatives, never infer isomorphism from spectrum. Odds: ~30% a split.

2. **Stabilizer audit of exceptional covers (a)**
Object: Stab_{Sp4(7)}(C) for Y0, the 3 third completions, and ≤16 sampled/minority representatives.
First computation: GAP/Sage Schreier–Sims set-stabilizer in the 400-line permutation action; record order and line-orbits.
Certificate/decision: generators/order per C; smaller or non-conjugate stabilizer certifies an asymmetric candidate, uniform large stabilizers prove the walked set is special.
Pitfall: 400-point group cost—cap at ~20 covers, prescreen with G_C automorphisms. Odds: ~25% exceptional.

3. **R–A incidence classification of all a42/a49 trades (b)**
Object: 514,500+176,400 trades; bipartite intersection graph between R and A, plus perp-closure of D (8 or 1 lines).
First computation: per trade, component-size multiset and |perp(D)| via point-index; canonical-hash only class representatives; diff against K3553 S0 classes.
Certificate/decision: hash-census table; classes absent from S0 list are the only ones receiving Y0-anchored completion tests—none novel proves S0 incidence types exhaustive.
Pitfall: 690,900 canonicalizations too costly—invariant vectors first. Odds: ~20% novel class.

4. **DRAT-core mining for a17 cubes (d)**
Object: UNSAT cores of K3552's six closed a18–a23 targets.
First computation: parse DRAT, extract cores, common lines/points, minimum hitting set; fix those lines to partition a17 into cubes.
Certificate/decision: cube list with per-cube DRAT; closes a17 or leaves explicit residual cubes.
Pitfall: cores are load-specific and may not lift a18→a17. Odds: ~15% close, ~40% useful partition.
