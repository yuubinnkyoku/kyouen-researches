1. **a24 sum-switch catalogue — trade classification beyond 24.**
Exact object: known partial-spread trades (R,A), 24 disjoint lines per side, common 192-point support, signed d.
First computation: Aut_geom images d_i; canonicalize Stab(R0) pair overlaps; compute d_i±d_j, cancel zero lines, split incidence-connected components, record sizes 24–64.
Certificate: explicit trades; 400-point load equality is independently checkable.
Pitfalls: decomposable unions, trivial cancellation, orbit canonicalization cost.
Odds: 60% new size >24; 20% new indecomposable; <1% <24, which would contradict the capstone.

2. **Closest-cover component flips — asymmetric/new covers.**
Exact object: known B-fixed covers s,t; components (R_i⊂s, A_i⊂t∖s) of d=t−s.
First computation: fix s, rank the other 10079 covers by Hamming distance; decompose the nearest 500 differences, flip each component, test loads, B-fixedness, and list membership.
Certificate: a flipped cover with Bs′≠s′ is automatically non-known; its loads verify directly.
Pitfalls: indecomposable or B-invariant components; spwalk sampled walks, not this nearest-component census.
Odds: 25% usable non-invariant component; 15% new cover.

3. **E₋ stabilizer screening.**
Exact object: non-known s gives e=s−Bs≠0 in 84-dimensional E₋, so nontrivial Stab(s)=H forces (E₋)^H≠0.
First computation: maximal-subgroup representatives of Aut_geom; compute rational E₋ projector ranks and line orbits; solve orbit-restricted binary Ns=2 for survivors.
Certificate: exact ranks eliminate stabilizer classes without trusting search.
Pitfalls: incomplete subgroup representatives; trivial-stabilizer covers escape.
Odds: 70% useful restriction; 10% new cover.

4. **Proof-logged a23 partial-spread crosser.**
Exact object: 16807 crosser tuples under Stab(frame)≤Aut_geom.
First computation: compute orbits/representatives; SAT-encode representatives, emit DRAT/LRAT proofs, check independently, and log proof sizes.
Certificate: per-orbit checkable UNSAT replaces trusted 16.19B-node backtracking.
Pitfalls: specialized 582s backtrack may be far smaller than SAT proofs; logs may reach GB scale.
Odds: 25% complete subcase; 60% substantial auditable partial coverage.
